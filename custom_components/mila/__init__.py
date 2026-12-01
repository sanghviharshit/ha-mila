"""Support for Milacares Air Purifier."""
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceEntry
from .const import DATAKEY_APPLIANCE, DATAKEY_LOCATION, DOMAIN
from .update_coordinator import MilaUpdateCoordinator

_LOGGER = logging.getLogger(__name__)

async def async_setup(hass: HomeAssistant, config: dict):
    return True

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Set up the ge_home component."""
    hass.data.setdefault(DOMAIN, {})

    """Set up ge_home from a config entry."""
    coordinator = MilaUpdateCoordinator(hass, entry)
    hass.data[DOMAIN][entry.entry_id] = coordinator

    try:
        if not await coordinator.async_setup():
            # Setup returned False, close session to prevent leak
            await coordinator.async_close_session()
            return False
    except Exception as ex:
        # Setup failed with exception, close session to prevent leak
        _LOGGER.error(f"Mila setup failed: {ex}")
        await coordinator.async_close_session()
        raise

    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry):
    """Unload a config entry."""
    coordinator: MilaUpdateCoordinator = hass.data[DOMAIN][entry.entry_id]
    ok = await coordinator.async_reset()
    if ok:
        hass.data[DOMAIN].pop(entry.entry_id)

    return ok

async def async_remove_config_entry_device(
    hass: HomeAssistant, entry: ConfigEntry, device_entry: DeviceEntry
) -> bool:
    """Allow removing a device only if Mila no longer reports it.

    Stale purifiers (e.g. replaced or removed from the Mila account) can be
    deleted from the UI; active ones are kept so they don't immediately reappear.
    """
    coordinator: MilaUpdateCoordinator | None = hass.data.get(DOMAIN, {}).get(entry.entry_id)
    if coordinator is None or coordinator.data is None:
        # No current data to compare against, so allow removal
        return True

    active_ids = set(coordinator.data.get(DATAKEY_APPLIANCE, {}).keys())
    active_ids |= set(coordinator.data.get(DATAKEY_LOCATION, {}).keys())

    if any(
        domain == DOMAIN and identifier in active_ids
        for domain, identifier in device_entry.identifiers
    ):
        raise HomeAssistantError(
            "This device is still active in your Mila account. "
            "Remove it in the Mila app first, then delete it here."
        )

    return True

async def async_update_options(hass: HomeAssistant, config_entry: ConfigEntry):
    """Update options."""
    await hass.config_entries.async_reload(config_entry.entry_id)
