"""Controller classes for Pentair Intellicenter."""

import asyncio
from asyncio import Future
import contextlib
from hashlib import blake2b
import logging
import re
import time
from typing import Optional

from .attributes import (
    BODY_TYPE,
    CHEM_TYPE,
    LSTTMP_ATTR,
    MODE_ATTR,
    OBJTYP_ATTR,
    PARENT_ATTR,
    PHVAL_ATTR,
    PROBE_ATTR,
    PROPNAME_ATTR,
    QUALTY_ATTR,
    SALT_ATTR,
    SENSE_TYPE,
    SNAME_ATTR,
    SOURCE_ATTR,
    STATUS_TYPE,
    SUBTYP_ATTR,
    SYSTEM_TYPE,
    TIME_ATTR,
    VER_ATTR,
)
from .model import PoolModel
from .protocol import ICProtocol

_LOGGER = logging.getLogger(__name__)


class CommandError(Exception):
    """Represents an error in response to a Pentair request."""

    def __init__(self, errorCode):
        """Initialize from a Pentair errorCode."""
        self._errorCode = errorCode

    @property
    def errorCode(self):
        """Return the error code."""
        return self._errorCode


# -------------------------------------------------------------------------------------


class SystemInfo:
    """Represents minimal information about a Pentair system."""

    ATTRIBUTES_LIST = [PROPNAME_ATTR, VER_ATTR, MODE_ATTR, SNAME_ATTR]

    def __init__(self, objnam: str, params: dict):
        """Initialize from a dictionary."""
        self._objnam = objnam
        self._propName = params[PROPNAME_ATTR]
        self._sw_version = params[VER_ATTR]
        self._mode = params[MODE_ATTR]
        # here we compute what is expected to be a unique_id
        # from the internal name of the system object
        h = blake2b(digest_size=8)
        h.update(params[SNAME_ATTR].encode())
        self._unique_id = h.hexdigest()

    @property
    def propName(self):
        """Return the name of the 'property' where the system is."""
        return self._propName

    @property
    def swVersion(self):
        """Return the software version of the system."""
        return self._sw_version

    @property
    def firmwareMajor(self) -> Optional[int]:
        """Return the major version of the firmware ("IC: 3.014 , ..." -> 3)."""
        match = re.match(r"\s*IC:\s*(\d+)\.", self._sw_version or "")
        return int(match.group(1)) if match else None

    @property
    def usesMetric(self):
        """Return True if the system uses metric for temperature units."""
        return self._mode == "METRIC"

    @property
    def uniqueID(self):
        """Return a unique id for that system."""
        return self._unique_id

    def update(self, updates):
        """Update the object from a set of key/value pairs."""
        _LOGGER.debug(f"updating system info with {updates}")
        self._propName = updates.get(PROPNAME_ATTR, self._propName)
        self._sw_version = updates.get(VER_ATTR, self._sw_version)
        self._mode = updates.get(MODE_ATTR, self._mode)


# -------------------------------------------------------------------------------------


# attributes which identify an object rather than describe it:
# they must survive pruning even when the system reports them as undefined
PRESERVED_ATTRIBUTES = {OBJTYP_ATTR}


def prune(obj):
    """Cleanup a full object tree from undefined parameters."""

    # undefined meaning key == value which is what Pentair returns
    if type(obj) is list:
        return [prune(item) for item in obj]
    elif type(obj) is dict:
        result = {}
        for (key, value) in obj.items():
            if key != value or key in PRESERVED_ATTRIBUTES:
                result[key] = prune(value)
        return result
    return obj


class BaseController:
    """A basic controller connecting to a Pentair system."""

    def __init__(
        self,
        host,
        port=6681,
        loop=None,
        keepAliveInterval=60,
        keepAliveTimeout=30,
    ):
        """Initialize the controller.

        keepAliveInterval: seconds between checks that the system still answers
        (0 or None disables the check)
        keepAliveTimeout: seconds to wait for that answer before dropping the
        connection
        """
        self._host = host
        self._port = port
        self._loop = loop

        self._transport = None
        self._protocol = None
        # known once the system has answered the first request (see start)
        self._systemInfo = None

        self._diconnectedCallback = None

        self._requests = {}

        self._keepAliveInterval = keepAliveInterval
        self._keepAliveTimeout = keepAliveTimeout
        self._keepAliveTask = None

    @property
    def host(self) -> str:
        """Return the host the controller is connected to."""
        return self._host

    @property
    def connected(self) -> bool:
        """Return True while there is a connection to the system."""
        return self._transport is not None

    @property
    def keepAliveInterval(self) -> Optional[float]:
        """Return the seconds between checks that the system still answers."""
        return self._keepAliveInterval

    @property
    def keepAliveTimeout(self) -> Optional[float]:
        """Return how long a keep-alive request may stay unanswered."""
        return self._keepAliveTimeout

    @property
    def lastResponse(self) -> Optional[float]:
        """Return when (time.monotonic()) the system last answered a request."""
        return self._protocol.lastResponse if self._protocol else None

    def connection_made(self, protocol, transport):
        """Handle the callback from the protocol."""
        _LOGGER.debug(f"Connection established to {self._host}")

    def connection_lost(self, exc):
        """Handle the callback from the protocol."""
        self.stop()  # should that be a cleanup instead?
        if self._diconnectedCallback:
            self._diconnectedCallback(self, exc)

    async def start(self) -> None:
        """Connect to the Pentair system and load what the controller needs."""
        await self._connect()
        await self._load()
        # only now: one request is on the wire at a time, so a keep-alive sent
        # during the start would wait behind the start's requests and could
        # time out although the system answers them (ConnectionHandler watches
        # over the start itself)
        if self._keepAliveInterval and not self._keepAliveTask:
            self._keepAliveTask = asyncio.create_task(self._keepAlive())

    async def _connect(self) -> None:
        """Connect to the Pentair system and retrieves some system information."""
        self._transport, self._protocol = await self._loop.create_connection(
            lambda: ICProtocol(self), self._host, self._port
        )

        # we start by requesting a few attributes from the SYSTEM object
        # and therefore validate that the system connected is indeed a IntelliCenter
        msg = await self.sendCmd("GetParamList", self._systemInfoRequest())

        info = msg["objectList"][0]
        self._systemInfo = SystemInfo(info["objnam"], info["params"])

    async def _load(self) -> None:
        """Load what the controller needs once connected (see start)."""

    @staticmethod
    def _systemInfoRequest() -> dict:
        """Return the parameters of a request for the SYSTEM object."""
        return {
            "condition": f"{OBJTYP_ATTR}={SYSTEM_TYPE}",
            "objectList": [{"objnam": "INCR", "keys": SystemInfo.ATTRIBUTES_LIST}],
        }

    async def _keepAlive(self):
        """Periodically check that the system still answers requests.

        IntelliCenter pushes changes to us, so a quiet connection is normal.
        But when IntelliCenter loses power or reboots it never closes our
        socket: the connection just goes silent and, without this check, it
        stays 'connected' forever while every entity keeps showing stale values.
        (The original 'ping' heartbeat was removed because firmware 1.064 no
        longer answers 'ping', so this uses a regular, tiny request instead.)
        """
        while self._protocol:
            await asyncio.sleep(self._keepAliveInterval)
            if not self._protocol:
                return
            sentAt = time.monotonic()
            request = self.sendCmd("GetParamList", self._systemInfoRequest())
            try:
                await asyncio.wait_for(request, self._keepAliveTimeout)
            except asyncio.TimeoutError:
                self._forget(request)
                lastResponse = self.lastResponse
                if lastResponse is not None and lastResponse >= sentAt:
                    # the system did answer, just not with this request's
                    # messageID (it does that with some error replies, see
                    # ICProtocol.processMessage): it is alive
                    _LOGGER.debug("keep-alive: answer didn't match the request")
                    continue
                _LOGGER.warning(
                    f"no answer from {self._host} in {self._keepAliveTimeout}s,"
                    " dropping the connection"
                )
                if self._transport:
                    # abort (not close): there is no point flushing anything to a
                    # dead peer, and abort triggers connection_lost right away
                    self._transport.abort()
                return
            except CommandError:
                # an error response still proves the system is alive
                pass

    def stop(self):
        """Stop all activities from this controller and disconnect."""
        if self._keepAliveTask:
            self._keepAliveTask.cancel()
            self._keepAliveTask = None
        if self._transport:
            # fail (rather than cancel) whatever is still waiting for an answer:
            # a cancellation would look like the *caller* being cancelled and,
            # during a (re)connection, would end the reconnection loop for good
            for request in self._requests.values():
                if request is not None and not request.done():
                    request.set_exception(
                        ConnectionError(f"connection to {self._host} closed")
                    )
                    # nobody may be left to retrieve it (a cancelled keep-alive)
                    request.exception()
            self._requests.clear()
            # make sure late events from this (now abandoned) connection
            # cannot interfere with a future connection
            self._protocol.detach()
            self._transport.close()
            self._transport = None
            self._protocol = None

    def _forget(self, request: Future) -> None:
        """Stop tracking a request whose answer we no longer wait for."""
        for msg_id, pending in list(self._requests.items()):
            if pending is request:
                del self._requests[msg_id]

    def sendCmd(self, cmd, extra=None, waitForResponse=True) -> Optional[Future]:
        """
        Send a command with optional extra parameters to the system.

        if waitForResponse is True, a Future is created and returned
        so either call resp = await controller.sendCmd(cmd,extra)
        or controller.sendCmd(cmd,extra,waitForResponse=False)
        """

        _LOGGER.debug(f"CONTROLLER: sendCmd: {cmd} {extra} {waitForResponse}")
        future = None
        if waitForResponse:
            loop = self._loop or asyncio.get_running_loop()
            future = loop.create_future()

        if self._protocol:
            msg_id = self._protocol.sendCmd(cmd, extra)
            self._requests[msg_id] = future
        elif future:
            future.set_exception(ConnectionError("controller disconnected"))

        return future

    def requestChanges(
        self, objnam: str, changes: dict, waitForResponse=True
    ) -> Future:
        """Submit a change for a given object."""
        return self.sendCmd(
            "SETPARAMLIST",
            {"objectList": [{"objnam": objnam, "params": changes}]},
            waitForResponse=waitForResponse,
        )

    async def requestChangesAndWait(
        self, objnam: str, changes: dict, timeout: float
    ) -> dict:
        """Submit a change for a given object and wait for the system's answer.

        Raises CommandError if the system refuses the change, TimeoutError if
        it doesn't answer within timeout seconds, and ConnectionError if there
        is no connection (or it is lost meanwhile).
        """
        if not self._protocol:
            raise ConnectionError(f"not connected to {self._host}")
        request = self.requestChanges(objnam, changes)
        try:
            async with asyncio.timeout(timeout):
                return await request
        finally:
            # (a timeout cancels the request: stop tracking it)
            self._forget(request)

    async def getAllObjects(self, attributeList: list):
        """Return the values of given attributes for all objects in the system."""

        result = await self.sendCmd(
            "GetParamList",
            {
                "condition": "",
                "objectList": [{"objnam": "INCR", "keys": attributeList}],
            },
        )

        # since we might have asked for more attributes than any given object
        # might define, we prune the resulting tree from these 'undefined' values
        return prune(result["objectList"])

    async def getQuery(self, queryName: str, arguments: str = ""):
        """Return the result of a Query."""
        result = await self.sendCmd(
            "GetQuery", {"queryName": queryName, "arguments": arguments}
        )
        return result["answer"]

    def getCircuitNames(self):
        """Return the list of circuit names."""
        return self.getQuery("GetCircuitNames")

    async def getCircuitTypes(self):
        """Return a dictionary: key: circuit's SUBTYP , value: 'friendly' readable string."""

        return {
            v["systemValue"]: v["readableValue"]
            for v in await self.getQuery("GetCircuitTypes")
        }

    def getHardwareDefinition(self):
        """Return the full hardware definition of the system."""
        return prune(self.getQuery("GetHardwareDefinition"))

    def getConfiguration(self):
        """Return the current 'configuration' of the system."""
        return self.getQuery("GetConfiguration")

    def receivedMessage(
        self,
        msg_id: str,
        command: str,
        response: str,
        msg: dict,
        answering: Optional[str] = None,
    ):
        """Handle the callback for a incoming message.

        msd_id is the id of the incoming message
        response is the success (200) or error code or None (if this was a notification)
        msg is the while message as a dictionary (parsing of the JSON object)
        answering is the id of the request on the wire when a response arrived
        """

        future = self._requests.pop(msg_id, 0)

        if (
            future == 0
            and response not in (None, "200")
            and answering is not None
            and answering in self._requests
        ):
            # the system answers an error with a messageID of its own; only one
            # request is on the wire at a time, so the error is that request's
            _LOGGER.debug(f"error {response} ({msg_id}) answers request {answering}")
            future = self._requests.pop(answering)

        # here future can be either:
        #  - 0 if there was no corresponding request matching this response
        #      like in the case of a notification
        #  - a future is the sender of the request wanted to get the results
        #  - None is the sender declined to wait for the response (in sendCmd)

        _LOGGER.debug(
            f"CONTROLLER: receivedMessage: {msg_id} {command} {response} {future}"
        )

        if not future == 0:
            if future and future.done():
                # the sender stopped waiting (for instance a keep-alive timeout)
                _LOGGER.debug(f"ignoring late response for msg_id {msg_id}")
            elif future:
                if response == "200":
                    future.set_result(msg)
                else:
                    future.set_exception(CommandError(response))
            elif response not in (None, "200"):
                # nobody waits for the answer: at least say so
                _LOGGER.warning(f"the system refused a request ({response}): {msg}")
            else:
                _LOGGER.debug(f"ignoring response for msg_id {msg_id}")
        elif response is None or response == "200":
            self.processMessage(command, msg)
        else:
            _LOGGER.warning(f"CONTROLLER: error {response} : {msg}")

    def processMessage(self, command: str, msg):
        """Process a notification message."""
        pass

    @property
    def systemInfo(self):
        """Return the (cached) system information."""
        return self._systemInfo


# -------------------------------------------------------------------------------------


def intelliChemReported(obj) -> bool:
    """Return False while an IntelliChem shows placeholders (pH 0.00).

    Until the IntelliChem has reported (after the IntelliCenter restarts, about
    15 minutes after the pump starts), the IntelliCenter shows pH 0.00, ORP 0
    and saturation index 1.27. A pH of 0 can't be a real reading.
    """
    value = obj[PHVAL_ATTR]
    if value is None:
        return True  # no pH to judge by
    try:
        return float(value) > 0
    except (TypeError, ValueError):
        return False


# the saturation index (QUALTY) the IntelliCenter shows until the IntelliChem has
# reported (seen on IC 1.064 and IC 3.014)
PLACEHOLDER_QUALITY = "1.27"

# IC 3.x doesn't push the saturation index (QUALTY) the IntelliChem computes:
# it is read again this many seconds after the IntelliChem's other values change
QUALITY_REFRESH_DELAY = 10

# readings read again every READINGS_REFRESH_INTERVAL seconds (when tracked), by
# object type: some IntelliCenters stop pushing a value subscribed under two
# names (a sensor's SOURCE and PROBE are the same reading) for all but the
# first, so the other can freeze while the connection is fine (seen as air and
# water temperatures stuck for days after a reconnect, joyfulhouse/intellicenter
# issue 212; why salt froze there too isn't known)
READINGS = {
    SENSE_TYPE: [SOURCE_ATTR, PROBE_ATTR],
    BODY_TYPE: [LSTTMP_ATTR],
    CHEM_TYPE: [SALT_ATTR],
}
READINGS_REFRESH_INTERVAL = 60

# what is kept of an alert (an object of type STATUS): its message (SNAME), the
# object it is about (PARENT) and when it was raised (TIME, seconds since 1970)
ALERT_KEYS = [OBJTYP_ATTR, SNAME_ATTR, PARENT_ATTR, TIME_ATTR, MODE_ATTR]


class ModelController(BaseController):
    """A controller creating and updating a PoolModel.

    It also keeps the IntelliCenter's active alerts ("IntelliChlor 1:
    Communication Lost"...): objects of type STATUS, read when connecting and
    then pushed by the IntelliCenter as they are raised and cleared (IC 3.x).
    """

    def __init__(
        self,
        host,
        model,
        port=6681,
        loop=None,
        keepAliveInterval=60,
        keepAliveTimeout=30,
        readingsRefreshInterval=READINGS_REFRESH_INTERVAL,
    ):
        """Initialize the controller.

        readingsRefreshInterval: seconds between reads of the READINGS, in case
        the system stopped pushing them (0 or None: never)
        """
        super().__init__(host, port, loop, keepAliveInterval, keepAliveTimeout)
        self._model: PoolModel = model

        self._readingsRefreshInterval = readingsRefreshInterval
        self._readingsTask: Optional[asyncio.Task] = None

        self._updatedCallback = None

        # objnam: attributes (ALERT_KEYS) of the active alerts
        self._alerts: dict[str, dict[str, str]] = {}
        self._alertsCallback = None
        # while the alerts are being read: the alerts pushed meanwhile, in order
        # (objnam, attributes, or None when deleted)
        self._alertPushes: Optional[list] = None

        # objnam: task reading an IntelliChem's saturation index again
        self._qualityRefreshes: dict[str, asyncio.Task] = {}
        # per IntelliChem (objnam), see qualityCurrent: whether its saturation
        # index is a real value, the last real one, the placeholder to wait past
        # (None: none) and whether its pH was real when last seen
        self._qualityCurrent: dict[str, bool] = {}
        self._qualityReal: dict[str, Optional[str]] = {}
        self._qualityPlaceholder: dict[str, Optional[str]] = {}
        self._qualityReported: dict[str, bool] = {}

    @property
    def model(self) -> PoolModel:
        """Return the model this controller manages."""
        return self._model

    @property
    def alerts(self) -> dict[str, dict[str, str]]:
        """Return the active alerts: objnam -> SNAME (the message), PARENT, TIME..."""
        return dict(self._alerts)

    @property
    def _firmwareMajor(self) -> Optional[int]:
        return self._systemInfo.firmwareMajor if self._systemInfo else None

    @property
    def supportsAlerts(self) -> bool:
        """Return True if the system reports its alerts as they come and go.

        IC 3.x pushes them; older firmware (IC 1.064) doesn't.
        """
        major = self._firmwareMajor
        return major is not None and major >= 3

    @property
    def pushesQuality(self) -> bool:
        """Return True if the system pushes the saturation index as it changes.

        IC 1.064 does; IC 3.x doesn't (it is read again instead).
        """
        major = self._firmwareMajor
        return major is None or major < 3

    def qualityCurrent(self, objnam: str) -> bool:
        """Return True if an IntelliChem's saturation index is a real value.

        While the pH is the placeholder (0.00) it isn't. When the pH turns real,
        the saturation index can still be the placeholder (firmware 3.x sends
        the pH without it): it is real once it differs from the value it had
        while the pH was 0, unless that was the last real value (the pH dropped
        out, the saturation index stayed). With no history (just connected),
        the placeholder to wait past is the usual one, 1.27.
        """
        return self._qualityCurrent.get(objnam, False)

    def _followQuality(self, received: list, updates: dict[str, dict]) -> None:
        """Follow qualityCurrent from what was received (applied already).

        A change of it is reported as an update of QUALTY, so that what shows
        the saturation index is refreshed.
        """
        for item in received:
            obj = self._model[item.get("objnam")]
            if obj is None or obj.objtype != CHEM_TYPE or obj.subtype != "ICHEM":
                continue
            objnam = obj.objnam
            value = obj[QUALTY_ATTR]
            current = self._qualityCurrent.get(objnam, False)
            if not intelliChemReported(obj):
                if self._qualityReported.get(objnam, True):
                    # the pH just went (or is) 0: what is held now is the
                    # placeholder, unless it's the last real value
                    real = self._qualityReal.get(objnam)
                    self._qualityPlaceholder[objnam] = (
                        None if real is not None and value == real else value
                    )
                self._qualityReported[objnam] = False
                new = False
            else:
                self._qualityReported[objnam] = True
                placeholder = self._qualityPlaceholder.get(objnam, PLACEHOLDER_QUALITY)
                new = value is not None and value != placeholder
                if new:
                    self._qualityReal[objnam] = value
                    self._qualityPlaceholder[objnam] = None
            if new != current:
                self._qualityCurrent[objnam] = new
                updates.setdefault(objnam, {})[QUALTY_ATTR] = value

    def _refreshQualityLater(self, updates: dict[str, dict[str, str]]) -> None:
        """Read IntelliChems' saturation index again if their values changed."""
        if self.pushesQuality:
            return
        for objnam, changes in updates.items():
            obj = self._model[objnam]
            if (
                obj is None
                or obj.objtype != CHEM_TYPE
                or obj.subtype != "ICHEM"
                or QUALTY_ATTR in changes
                or objnam in self._qualityRefreshes
            ):
                continue
            self._qualityRefreshes[objnam] = asyncio.ensure_future(
                self._refreshQuality(objnam)
            )

    async def _refreshQuality(self, objnam: str) -> None:
        try:
            # changes come a few at a time (and the IntelliChem may need a
            # moment to compute it): wait a little, then read it once
            await asyncio.sleep(QUALITY_REFRESH_DELAY)
            # a change from now on may come after the answer: it gets a read
            # of its own
            if self._qualityRefreshes.get(objnam) is asyncio.current_task():
                del self._qualityRefreshes[objnam]
            result = await self.sendCmd(
                "GetParamList",
                {
                    "condition": "",
                    "objectList": [{"objnam": objnam, "keys": [QUALTY_ATTR]}],
                },
            )
            self._applyUpdates(result.get("objectList", []))
        except asyncio.CancelledError:
            raise
        except Exception as err:  # noqa: BLE001 - next change tries again
            _LOGGER.debug(f"cannot read {objnam}'s {QUALTY_ATTR}: {err!r}")
        finally:
            if self._qualityRefreshes.get(objnam) is asyncio.current_task():
                del self._qualityRefreshes[objnam]

    async def readAndApply(self, objnam: str, keys: list) -> dict:
        """Read attributes of an object from the system and apply them like a push.

        Returns the updates (what changed in the model). Raises like sendCmd
        if the system can't be asked.
        """
        if not self._protocol:
            raise ConnectionError(f"not connected to {self._host}")
        result = await self.sendCmd(
            "GetParamList",
            {"condition": "", "objectList": [{"objnam": objnam, "keys": keys}]},
        )
        return self._applyUpdates(result.get("objectList", []))

    async def start(self) -> None:
        """Connect, load the model, then keep the readings fresh."""
        await super().start()
        if self._readingsRefreshInterval and not self._readingsTask:
            self._readingsTask = asyncio.create_task(self._refreshReadings())

    def _readingsRequest(self) -> list:
        """Return the objectList of a GetParamList for the tracked READINGS."""
        objectList = []
        for item in self._model.attributesToTrack():
            obj = self._model[item["objnam"]]
            if obj is None or (obj.objtype == CHEM_TYPE and obj.subtype != "ICHLOR"):
                continue
            keys = [key for key in READINGS.get(obj.objtype, []) if key in item["keys"]]
            if keys:
                objectList.append({"objnam": obj.objnam, "keys": keys})
        return objectList

    async def _refreshReadings(self) -> None:
        """Periodically read the READINGS again, as pushes of them can stop.

        What changed is applied like a push.
        """
        while self._protocol:
            await asyncio.sleep(self._readingsRefreshInterval)
            objectList = self._readingsRequest()
            if not self._protocol or not objectList:
                continue
            try:
                result = await self.sendCmd(
                    "GetParamList", {"condition": "", "objectList": objectList}
                )
                updates = self._applyUpdates(result.get("objectList", []))
            except asyncio.CancelledError:
                raise
            except Exception as err:  # noqa: BLE001 - the next round tries again
                _LOGGER.debug(f"cannot read the readings again: {err!r}")
                continue
            if updates:
                _LOGGER.debug(f"readings that weren't pushed: {updates}")

    def stop(self):
        """Stop all activities from this controller and disconnect."""
        if self._readingsTask:
            self._readingsTask.cancel()
            self._readingsTask = None
        for task in self._qualityRefreshes.values():
            task.cancel()
        self._qualityRefreshes.clear()
        super().stop()

    def _setAlerts(self, alerts: dict[str, dict[str, str]]) -> None:
        """Replace the active alerts, telling the callback if they changed."""
        if alerts == self._alerts:
            return
        self._alerts = alerts
        _LOGGER.debug(f"active alerts: {alerts}")
        if self._alertsCallback:
            self._alertsCallback(self, self.alerts)

    async def _loadAlerts(self) -> None:
        """Read the active alerts.

        Alerts pushed while the list is read are applied on top of it: the list
        may have been made before them.
        """
        self._alertPushes = []
        try:
            try:
                result = await self.sendCmd(
                    "GetParamList",
                    {
                        "condition": f"{OBJTYP_ATTR}={STATUS_TYPE}",
                        "objectList": [{"objnam": "INCR", "keys": ALERT_KEYS}],
                    },
                )
                alerts = {
                    item["objnam"]: item["params"]
                    for item in prune(result.get("objectList", []))
                    if item.get("params", {}).get(OBJTYP_ATTR) == STATUS_TYPE
                }
            except CommandError as err:
                # alerts are extra: a system refusing the query still works
                _LOGGER.debug(f"cannot read the alerts (error {err.errorCode})")
                alerts = {}
            for objnam, params in self._alertPushes:
                if params is None:
                    alerts.pop(objnam, None)
                else:
                    alerts[objnam] = params
        finally:
            self._alertPushes = None
        self._setAlerts(alerts)

    async def _load(self):
        """Fetch the model and start monitoring it."""
        # now we retrieve all the objects type, subtype, sname and parent
        allObjects = await self.getAllObjects(
            [OBJTYP_ATTR, SUBTYP_ATTR, SNAME_ATTR, PARENT_ATTR]
        )
        # and process that list into our model
        self.model.addObjects(allObjects)

        # _LOGGER.debug(f"objects received: {allObjects}")

        _LOGGER.info(f"model now contains {self.model.numObjects} objects")

        try:
            # now that I have my object loaded in the model
            # build a query to monitors all their relevant attributes

            attributes = self._model.attributesToTrack()

            query = []
            numAttributes = 0
            for items in attributes:
                query.append(items)
                numAttributes += len(items["keys"])
                # a query too large can choke the protocol...
                # we split them in maximum of 50 attributes (arbitrary but seems to work)
                if numAttributes >= 50:
                    res = await self.sendCmd("RequestParamList", {"objectList": query})
                    self._applyUpdates(res["objectList"])
                    query = []
                    numAttributes = 0
            # and issue the remaining elements if any
            if query:
                res = await self.sendCmd("RequestParamList", {"objectList": query})
                self._applyUpdates(res["objectList"])

            if self.supportsAlerts:
                await self._loadAlerts()
            else:
                self._setAlerts({})

            # the saturation index read now may predate the pH (see
            # qualityCurrent): read it again shortly
            self._refreshQualityLater(
                {obj.objnam: {} for obj in self._model.getByType(CHEM_TYPE, "ICHEM")}
            )

        except Exception:
            _LOGGER.debug("failed to load the model", exc_info=True)
            raise

    def receivedQueryResult(self, queryName: str, answer):
        """Handle the result of all 'getQuery' responses."""

        # none are used by default
        # see Pentair protocol documentation for details
        # GetHardwareDefinition, GetConfiguration

        pass

    def _applyUpdates(self, changesAsList):
        """Apply updates received to the model."""

        # the system reports an attribute it has no value for by echoing its name
        # ("ACT": "ACT"); drop those like the initial load does instead of storing
        # the attribute name as if it were its value
        received = prune(changesAsList)
        updates = self._model.processUpdates(received)
        self._followQuality(received, updates)

        # if an update happens on the SYSTEM object
        # also applies it to our cached SystemInfo
        systemObjnam = self._systemInfo._objnam
        if systemObjnam in updates:
            self._systemInfo.update(updates[systemObjnam])

        if updates and self._updatedCallback:
            self._updatedCallback(self, updates)

        return updates

    def receivedNotifyList(self, changes):
        """Handle the notifications from IntelliCenter when tracked objects are modified."""

        try:
            # apply the changes back to the model
            updates = self._applyUpdates(changes)
            self._refreshQualityLater(updates)

        except Exception as err:
            _LOGGER.error(f"CONTROLLER: receivedNotifyList {err}")

    def receivedWriteParamList(self, objectList):
        """Handle the changes, creations and deletions the IntelliCenter pushes.

        Each item of objectList holds "changes" (objects' new values, as after a
        change requested on an object), "created" (new objects, with all their
        attributes) or "deleted" (objnams). IC 3.x creates and deletes alerts
        (objects of type STATUS) this way as they are raised and cleared.
        """

        alerts = dict(self._alerts)
        for item in objectList:
            try:
                if "changes" in item:
                    self._refreshQualityLater(self._applyUpdates(item["changes"]))
                for created in prune(item.get("created", [])):
                    params = created.get("params", {})
                    if params.get(OBJTYP_ATTR) == STATUS_TYPE:
                        alert = {
                            key: params[key] for key in ALERT_KEYS if key in params
                        }
                        alerts[created["objnam"]] = alert
                        if self._alertPushes is not None:
                            self._alertPushes.append((created["objnam"], alert))
                    else:
                        # other equipment is picked up by the equipment checks
                        _LOGGER.debug(f"the system created {created}")
                for objnam in item.get("deleted", []):
                    if self._alertPushes is not None:
                        self._alertPushes.append((objnam, None))
                    if alerts.pop(objnam, None) is None:
                        _LOGGER.debug(f"the system deleted {objnam}")
            except Exception as err:
                _LOGGER.error(f"CONTROLLER: receivedWriteParamList {err!r} in {item}")
        self._setAlerts(alerts)

    def receivedSystemConfig(self, objectList):
        """Handle the response for a request for objects."""

        _LOGGER.debug(
            f"CONTROLLER: received SystemConfig for {len(objectList)} object(s)"
        )

        # note that here we might create new objects
        self.model.addObjects(objectList)

    def processMessage(self, command: str, msg):
        """Handle the callback for an incoming message."""

        _LOGGER.debug(f"CONTROLLER: received {command} response: {msg}")

        try:
            if command == "SendQuery":
                self.receivedQueryResult(msg["queryName"], msg["answer"])
            elif command == "NotifyList":
                self.receivedNotifyList(msg["objectList"])
            elif command == "WriteParamList":
                self.receivedWriteParamList(msg["objectList"])
            elif command == "SendParamList":
                self.receivedSystemConfig(msg["objectList"])
            else:
                _LOGGER.debug(f"no handler for {command}")
        except Exception as err:
            _LOGGER.error(f"error {err} while processing {msg}")
            # traceback.print_exc()


# -------------------------------------------------------------------------------------


class ConnectionHandler:
    """Helper class to recover the connect/disconnect/reconnect cycle of a controller."""

    def __init__(
        self,
        controller,
        timeBetweenReconnects=30,
        maxTimeBetweenReconnects=300,
        startTimeout=60,
    ):
        """Initialize the handler.

        timeBetweenReconnects: initial delay between reconnection attempts
        maxTimeBetweenReconnects: cap for the (exponentially growing) delay
        startTimeout: give up on a connection attempt when the system has
        answered nothing for this long (a system that is booting can accept the
        connection but not answer yet). Loading a large system takes many
        requests, so the attempt as a whole can take longer. 0 or None: no
        limit (nothing watches the start; the keep-alive starts after it).
        """
        self._controller = controller

        self._starterTask = None
        # the controller's start() in progress (see _startController)
        self._startTask = None
        self._stopped = False
        self._firstTime = True

        self._timeBetweenReconnects = timeBetweenReconnects
        self._maxTimeBetweenReconnects = maxTimeBetweenReconnects
        self._startTimeout = startTimeout

        controller._diconnectedCallback = self._diconnectedCallback

        if hasattr(controller, "_updatedCallback"):
            controller._updatedCallback = self.updated

        if hasattr(controller, "_alertsCallback"):
            controller._alertsCallback = self.alertsChanged

    @property
    def controller(self):
        """Return the controller the handler manages."""
        return self._controller

    async def start(self):
        """Start the handler loop."""
        if not self._starterTask:
            self._starterTask = asyncio.create_task(self._starter())

    def _next_delay(self, currentDelay: float) -> float:
        """Compute the delay before the next reconnection attempt.

        default is exponential backoff with a 1.5 factor, capped so that a long
        outage does not push the next attempt hours into the future
        """
        return min(currentDelay * 1.5, self._maxTimeBetweenReconnects)

    async def connect(self, timeout: float | None = None):
        """Connect now, raising if that fails; reconnect automatically afterwards.

        timeout: like startTimeout, but for this attempt only.

        If the attempt fails, the handler is stopped (nothing keeps trying in
        the background) and the error is raised: create a new handler to try
        again.
        """
        try:
            await self._startController(timeout)
            self._checkStillConnected()
        except BaseException:
            self.stop()
            raise
        self._firstTime = False

    async def _starter(self, initialDelay=0):
        """Attempt to start the controller."""
        started = False
        delay = self._timeBetweenReconnects
        failures = 0
        while not started:
            try:
                if initialDelay:
                    self.retrying(initialDelay)
                    await asyncio.sleep(initialDelay)
                    # only wait that long before the first attempt
                    initialDelay = 0
                _LOGGER.debug("trying to start controller")

                await self._startController()
                self._checkStillConnected()

                started = True
                self._starterTask = None

                if self._firstTime:
                    self._firstTime = False
                    self._notify(self.started, self._controller)
                else:
                    self._notify(self.reconnected, self._controller)
            except Exception as err:
                # an outage can last hours: say why once, not at every attempt
                failures += 1
                _LOGGER.log(
                    logging.INFO if failures == 1 else logging.DEBUG,
                    f"cannot connect to {self._controller.host} ({err!r}),"
                    " will keep trying",
                )
                # don't leave a half-open connection behind before retrying
                self._controller.stop()
                self.retrying(delay)
                await asyncio.sleep(delay)
                delay = self._next_delay(delay)

    async def _startController(self, timeout: float | None = None):
        """Start the controller, giving up if the system stops answering.

        The attempt fails when the system has answered nothing for timeout
        (default: startTimeout) seconds, however long the whole start takes.
        """
        timeout = timeout or self._startTimeout
        if not timeout:
            await self._controller.start()
            return

        task = asyncio.ensure_future(self._controller.start())
        self._startTask = task
        lastActivity = time.monotonic()
        try:
            while True:
                answered = self._controller.lastResponse
                if answered is not None and answered > lastActivity:
                    lastActivity = answered
                remaining = lastActivity + timeout - time.monotonic()
                if remaining <= 0:
                    raise asyncio.TimeoutError(
                        f"no answer from {self._controller.host} in {timeout}s"
                    )
                done, _ = await asyncio.wait({task}, timeout=remaining)
                if done:
                    task.result()
                    return
        finally:
            if self._startTask is task:
                self._startTask = None
            if not task.done():
                task.cancel()
                with contextlib.suppress(asyncio.CancelledError, Exception):
                    await task
                # an abandoned start may have connected before it saw the
                # cancellation: don't leave that connection open
                self._controller.stop()
                if asyncio.current_task().cancelling():
                    # this attempt was cancelled (stop()) while it waited for
                    # the start to end: don't lose that, or it would go on
                    raise asyncio.CancelledError

    def _checkStillConnected(self) -> None:
        """Fail a start whose connection closed as it completed.

        The system can close the connection right after answering the start's
        last request: the start then succeeds, but the disconnection was
        reported before the attempt ended. In the reconnection loop, that left
        it to the attempt (see _diconnectedCallback); for connect(), it means
        the connection it reports doesn't exist. Called in the same step that
        ends the attempt, so nothing can come in between.
        """
        if not self._controller.connected:
            raise ConnectionError(
                f"connection to {self._controller.host} lost while starting"
            )

    def stop(self):
        """Stop the handler and the associated controller."""
        _LOGGER.debug(f"terminating connection to {self._controller.host}")
        self._stopped = True
        if self._starterTask:
            self._starterTask.cancel()
            self._starterTask = None
        if self._startTask:
            # cancel the start itself too: the task waiting for it only sees
            # its cancellation later, and the start could connect meanwhile
            self._startTask.cancel()
        self._controller.stop()

    def _diconnectedCallback(self, controller, err):
        """Handle the disconnection of the underlying controller."""
        if not self._stopped:
            _LOGGER.warning(
                f"lost the connection to {self._controller.host}"
                f"{f' ({err})' if err else ''}, reconnecting"
            )
            # a connection dropped while (re)connecting is retried by the
            # attempt in progress: never run two reconnection loops at once
            if self._starterTask is None or self._starterTask.done():
                self._starterTask = asyncio.create_task(
                    self._starter(self._timeBetweenReconnects)
                )
        self._notify(self.disconnected, controller, err)

    def _notify(self, handler, *args):
        """Invoke a callback without letting it break the reconnection logic."""
        try:
            handler(*args)
        except Exception:  # pylint: disable=broad-except
            _LOGGER.exception(f"error in {handler.__name__} callback")

    def started(self, controller):
        """Handle the first time the controller is started.

        further reconnections will trigger reconnected method instead
        """
        pass

    def retrying(self, delay):
        """Handle the fact that we will retry connection in {delay} seconds."""
        _LOGGER.debug(f"will attempt to reconnect in {delay}s")

    def updated(self, controller: ModelController, updates: dict):
        """Handle the callback that our underlying system has been modified.

        only invoked if the controller has a _updatedCallback attribute
        changes is expected to contain the list of modified objects
        """
        pass

    def alertsChanged(self, controller: ModelController, alerts: dict):
        """Handle the callback that the system's active alerts have changed.

        alerts: objnam -> attributes (SNAME is the message) of every active alert
        """
        pass

    def disconnected(self, controller, exc):
        """Handle the controller being disconnected.

        exc will contain the underlying exception except if
        the hearbeat has been missed, in this case exc is None
        """
        pass

    def reconnected(self, controller):
        """Handle the controller being reconnected.

        only occurs if the controller was connected before
        """
        pass
