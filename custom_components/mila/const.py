"""Constants used by the Mila integration."""

# Use modern concentration units when available, with a fallback for older HA.
try:
    from homeassistant.const import UnitOfDensity, UnitOfRatio

    UNIT_PPM = UnitOfRatio.PARTS_PER_MILLION
    UNIT_UG_M3 = UnitOfDensity.MICROGRAMS_PER_CUBIC_METER
except ImportError:
    from homeassistant.const import (
        CONCENTRATION_PARTS_PER_MILLION as UNIT_PPM,
        CONCENTRATION_MICROGRAMS_PER_CUBIC_METER as UNIT_UG_M3,
    )

DOMAIN = "mila"

ATTRIBUTION = "Data provided by Mila"

MANUFACTURER = "Milacares"

CONF_TOKEN = "token"
CONF_TIMEOUT = "timeout"

DATAKEY_ACCOUNT = "account"
DATAKEY_APPLIANCE = "appliance"
DATAKEY_LOCATION = "location"

VALUES_SCAN_INTERVAL = [30, 60, 120, 300, 600]
VALUES_TIMEOUT = [10, 15, 30, 45, 60]

DEFAULT_SCAN_INTERVAL = VALUES_SCAN_INTERVAL[2]
DEFAULT_TIMEOUT = VALUES_TIMEOUT[2]
