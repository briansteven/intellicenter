# Fork watch, 2026-12-28

Changes since the previous run (2026-12-21T13:20:18Z).

## Tests against the latest Home Assistant

- Home Assistant 2026.10.4: **success**

## Forks with new commits

### [NTillmann/intellicenter](https://github.com/NTillmann/intellicenter) (fork of jlvaillant/intellicenter)

- `main` (updated), 3 commit(s) of its own:
  - 2026-12-26 [`fa111f4`](https://github.com/NTillmann/intellicenter/commit/fa111f4) Cap unreachable reconnect backoff and retry reachable failures hourly (NTillmann)
  - 2026-12-27 [`cc36c4f`](https://github.com/NTillmann/intellicenter/commit/cc36c4f) Keep retyped objects subscribed after reconnect; fix a flaky test (NTillmann)
  - 2026-12-27 [`cb6e0b0`](https://github.com/NTillmann/intellicenter/commit/cb6e0b0) Retry reachable startup failures quickly for ten minutes, then hourly (NTillmann)

### [joyfulhouse/intellicenter](https://github.com/joyfulhouse/intellicenter) (fork of dwradcliffe/intellicenter)

- `main` (updated), 30 commit(s) of its own:
  - 2026-12-22 [`173f60c`](https://github.com/joyfulhouse/intellicenter/commit/173f60c) Merge main into fix/diagnostics-redaction (btli)
  - 2026-12-22 [`3e74016`](https://github.com/joyfulhouse/intellicenter/commit/3e74016) Redact the owner's name and state unless the type is known equipment (btli)
  - 2026-12-22 [`ac31e87`](https://github.com/joyfulhouse/intellicenter/commit/ac31e87) Redact NAME and STATE in panel data whatever the object type (btli)
  - 2026-12-22 [`4a060d7`](https://github.com/joyfulhouse/intellicenter/commit/4a060d7) Mask NAME and STATE by default across the diagnostics file (btli)
  - 2026-12-22 [`a4fc7d3`](https://github.com/joyfulhouse/intellicenter/commit/a4fc7d3) Merge pull request #237 from joyfulhouse/fix/diagnostics-redaction (btli)
  - 2026-12-23 [`e004083`](https://github.com/joyfulhouse/intellicenter/commit/e004083) Redact the system identifier in diagnostics; record #218 schedule capture (Bryan Li)
  - 2026-12-24 [`eb21445`](https://github.com/joyfulhouse/intellicenter/commit/eb21445) Round converted temperature setpoints to the nearest degree (Bryan Li)
  - 2026-12-24 [`ba0f74b`](https://github.com/joyfulhouse/intellicenter/commit/ba0f74b) Release 3.14.0 with pyintellicenter 0.5.0 (Bryan Li)
  - 2026-12-24 [`cf889d6`](https://github.com/joyfulhouse/intellicenter/commit/cf889d6) Correct the schedule capture and setpoint rounding notes (Bryan Li)
  - 2026-12-24 [`fff3b58`](https://github.com/joyfulhouse/intellicenter/commit/fff3b58) Merge pull request #238 from joyfulhouse/release/3.14.0 (btli)
  - 2026-12-24 [`cfa8ef6`](https://github.com/joyfulhouse/intellicenter/commit/cfa8ef6) Show the panel's object list in diagnostics (#218) (Bryan Li)
  - 2026-12-24 [`c26908c`](https://github.com/joyfulhouse/intellicenter/commit/c26908c) Record that HTSRC names an idle heater on firmware 3.014 (#183) (Bryan Li)
  - 2026-12-24 [`260dc43`](https://github.com/joyfulhouse/intellicenter/commit/260dc43) Refuse water heater setpoints outside the advertised range (Bryan Li)
  - 2026-12-24 [`aa6d41e`](https://github.com/joyfulhouse/intellicenter/commit/aa6d41e) Reload once when the panel address is reconfigured (#214) (Bryan Li)
  - 2026-12-24 [`9f28d50`](https://github.com/joyfulhouse/intellicenter/commit/9f28d50) Merge pull request #239 from joyfulhouse/fix/218-untyped-objects (btli)
  - 2026-12-24 [`0aa20da`](https://github.com/joyfulhouse/intellicenter/commit/0aa20da) Merge main into docs/183-htsrc-idle (Bryan Li)
  - 2026-12-24 [`51e1f2c`](https://github.com/joyfulhouse/intellicenter/commit/51e1f2c) Merge main into fix/214-single-reload (Bryan Li)
  - 2026-12-24 [`245fe59`](https://github.com/joyfulhouse/intellicenter/commit/245fe59) Merge main into fix/water-heater-range (Bryan Li)
  - 2026-12-24 [`3b291c3`](https://github.com/joyfulhouse/intellicenter/commit/3b291c3) Place the owner capture before the capture matrix and link it (#183) (Bryan Li)
  - 2026-12-24 [`0baa054`](https://github.com/joyfulhouse/intellicenter/commit/0baa054) Describe the existing heater evidence accurately (#183) (Bryan Li)
  - 2026-12-24 [`1ddacf1`](https://github.com/joyfulhouse/intellicenter/commit/1ddacf1) Merge pull request #240 from joyfulhouse/docs/183-htsrc-idle (btli)
  - 2026-12-24 [`72b0ca8`](https://github.com/joyfulhouse/intellicenter/commit/72b0ca8) Merge main into fix/214-single-reload (Bryan Li)
  - 2026-12-24 [`15db19a`](https://github.com/joyfulhouse/intellicenter/commit/15db19a) Cover rediscovery and setup retry in the single reload tests (#214) (Bryan Li)
  - 2026-12-24 [`72a1264`](https://github.com/joyfulhouse/intellicenter/commit/72a1264) Merge pull request #241 from joyfulhouse/fix/214-single-reload (btli)
  - 2026-12-24 [`4677797`](https://github.com/joyfulhouse/intellicenter/commit/4677797) Merge main into fix/water-heater-range and correct two changelog entries (Bryan Li)
  - 2026-12-24 [`6c1410c`](https://github.com/joyfulhouse/intellicenter/commit/6c1410c) Merge pull request #242 from joyfulhouse/fix/water-heater-range (btli)
  - 2026-12-24 [`d5afbbb`](https://github.com/joyfulhouse/intellicenter/commit/d5afbbb) Release 3.15.0 (Bryan Li)
  - 2026-12-24 [`69e6367`](https://github.com/joyfulhouse/intellicenter/commit/69e6367) Require pyintellicenter 0.5.1 (Bryan Li)
  - 2026-12-24 [`6c18103`](https://github.com/joyfulhouse/intellicenter/commit/6c18103) Describe the orjson change accurately (Bryan Li)
  - 2026-12-24 [`e6c340b`](https://github.com/joyfulhouse/intellicenter/commit/e6c340b) Merge pull request #243 from joyfulhouse/release/3.15.0 (btli)

## Our pull requests upstream

No activity.

## Other pull requests (new or updated)

- [joyfulhouse/intellicenter#243](https://github.com/joyfulhouse/intellicenter/pull/243) Release 3.15.0 by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#242](https://github.com/joyfulhouse/intellicenter/pull/242) Refuse water heater setpoints outside the displayed range by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#241](https://github.com/joyfulhouse/intellicenter/pull/241) Reload once when the panel address is reconfigured by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#240](https://github.com/joyfulhouse/intellicenter/pull/240) Record that HTSRC names an idle heater on firmware 3.014 (#183) by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#239](https://github.com/joyfulhouse/intellicenter/pull/239) Show the panel's object list in diagnostics (#218) by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#238](https://github.com/joyfulhouse/intellicenter/pull/238) Release 3.14.0 by btli (merged, updated 2026-12-24)
- [joyfulhouse/intellicenter#237](https://github.com/joyfulhouse/intellicenter/pull/237) Redact owner contact and location fields in diagnostics by btli (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#230](https://github.com/joyfulhouse/intellicenter/pull/230) chore(deps): bump pip from 25.3 to 26.2 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#236](https://github.com/joyfulhouse/intellicenter/pull/236) chore(deps): bump pygments from 2.19.2 to 2.20.0 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#235](https://github.com/joyfulhouse/intellicenter/pull/235) chore(deps): bump idna from 3.11 to 3.15 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#234](https://github.com/joyfulhouse/intellicenter/pull/234) chore(deps): bump multidict from 6.7.0 to 6.9.1 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#233](https://github.com/joyfulhouse/intellicenter/pull/233) chore(deps): bump anyio from 4.11.0 to 4.14.2 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#232](https://github.com/joyfulhouse/intellicenter/pull/232) chore(deps): bump urllib3 from 2.5.0 to 2.8.0 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#226](https://github.com/joyfulhouse/intellicenter/pull/226) chore(release): prepare IntelliCenter 3.14.0b1 by btli (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#231](https://github.com/joyfulhouse/intellicenter/pull/231) chore(deps): bump certifi from 2025.11.12 to 2026.10.18 by dependabot[bot] (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#229](https://github.com/joyfulhouse/intellicenter/pull/229) ci: add Dependabot config by btli (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#228](https://github.com/joyfulhouse/intellicenter/pull/228) Explain refused writes and unknown heater activity (#183, #185, #186) by btli (merged, updated 2026-12-22)
- [joyfulhouse/intellicenter#227](https://github.com/joyfulhouse/intellicenter/pull/227) Add opt-in evidence capture to diagnostics (#218, #214, #187, #186, #185, #183) by btli (merged, updated 2026-12-22)

## New issues

None.

## New releases

- [joyfulhouse/intellicenter v3.15.0](https://github.com/joyfulhouse/intellicenter/releases/tag/v3.15.0) IntelliCenter 3.15.0
- [joyfulhouse/intellicenter v3.14.0](https://github.com/joyfulhouse/intellicenter/releases/tag/v3.14.0) IntelliCenter 3.14.0
- [joyfulhouse/intellicenter v3.14.0b1](https://github.com/joyfulhouse/intellicenter/releases/tag/v3.14.0b1) v3.14.0b1 - Evidence capture and clearer refusals (beta)
