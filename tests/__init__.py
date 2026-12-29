"""Tests for the ScorpionTrack custom integration."""

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr

from .harness import MockConfigEntry


async def setup_integration(hass: HomeAssistant, config_entry: MockConfigEntry) -> None:
    """Set up a ScorpionTrack config entry."""
    config_entry.add_to_hass(hass)
    await hass.config_entries.async_setup(config_entry.entry_id)
    await hass.async_block_till_done()


def find_device(
    device_registry: dr.DeviceRegistry, entry_id: str, identifier: tuple[str, str]
) -> dr.DeviceEntry | None:
    """Find a device within its config entry."""
    return next(
        (
            device
            for device in dr.async_entries_for_config_entry(device_registry, entry_id)
            if identifier in device.identifiers
        ),
        None,
    )
