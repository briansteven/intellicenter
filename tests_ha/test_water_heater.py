"""Tests for the water heaters' target temperature."""

import copy

import pytest

from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ServiceValidationError

from fake_panel import DEFAULT_OBJECTS


async def set_temperature(hass, temperature):
    """Set the spa's target temperature, in Home Assistant's unit."""
    await hass.services.async_call(
        "water_heater",
        "set_temperature",
        {"entity_id": "water_heater.spa_heater", "temperature": temperature},
        blocking=True,
    )


def metric_panel():
    """An IntelliCenter set to Celsius."""
    objects = copy.deepcopy(DEFAULT_OBJECTS)
    objects["_5451"]["MODE"] = "METRIC"
    objects["B1202"]["LOTMP"] = "37"
    return objects


@pytest.mark.parametrize(
    ("temperature", "sent"),
    [
        (100.4, "100"),
        (100.5, "101"),
        (101.5, "102"),
        (100.94, "101"),
        # the limits themselves, and what rounds to them
        (40, "40"),
        (39.5, "40"),
        (104, "104"),
        (104.4, "104"),
    ],
)
async def test_rounded_to_the_nearest_degree(
    hass: HomeAssistant, integration, panel, temperature, sent
) -> None:
    """The panel takes whole degrees: the nearest one is sent, halves go up."""
    await set_temperature(hass, temperature)
    assert panel.changes("B1202") == [{"LOTMP": sent}]


async def test_shown_celsius_value_sets_the_same_degree(
    hass: HomeAssistant, integration, panel
) -> None:
    """Setting a Fahrenheit panel's 101 °F as shown in Celsius sends 101."""
    await hass.config.async_update(unit_system="metric")
    await set_temperature(hass, 38.3)
    assert panel.changes("B1202") == [{"LOTMP": "101"}]


@pytest.mark.parametrize(("temperature", "whole"), [(39.4, "39"), (104.5, "105")])
async def test_out_of_range_is_refused(
    hass: HomeAssistant, integration, panel, temperature, whole
) -> None:
    """A temperature outside the limits raises an error and sends nothing."""
    with pytest.raises(ServiceValidationError) as err:
        await set_temperature(hass, temperature)
    assert err.value.translation_key == "temperature_out_of_range"
    assert err.value.translation_placeholders == {
        "name": "Spa",
        "temperature": whole,
        "min": "40",
        "max": "104",
        "unit": "°F",
    }
    assert panel.changes("B1202") == []


@pytest.mark.parametrize("panel_objects", [metric_panel()])
async def test_celsius_panel(hass: HomeAssistant, integration, panel) -> None:
    """The limits and the rounding are in the panel's unit."""
    await hass.config.async_update(unit_system="metric")
    await set_temperature(hass, 38.5)
    assert panel.changes("B1202") == [{"LOTMP": "39"}]

    with pytest.raises(ServiceValidationError) as err:
        await set_temperature(hass, 41)
    assert err.value.translation_placeholders["max"] == "40"
    assert err.value.translation_placeholders["unit"] == "°C"
    assert panel.changes("B1202") == [{"LOTMP": "39"}]
