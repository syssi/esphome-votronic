import logging

import esphome.codegen as cg
from esphome.components import ble_client
import esphome.config_validation as cv
from esphome.const import CONF_ID, CONF_THROTTLE

_LOGGER = logging.getLogger(__name__)

AUTO_LOAD = ["binary_sensor", "sensor", "text_sensor"]
CODEOWNERS = ["@syssi"]
DOMAIN = "votronic_ble"
DEPENDENCIES = ["ble_client"]
MULTI_CONF = True


def deprecated_renames(renames: dict[str, str]):
    def validator(config):
        config = config.copy()
        for old, new in renames.items():
            if old in config:
                _LOGGER.warning(
                    "'%s' is deprecated, use '%s' instead. Will be removed in a future release.",
                    old,
                    new,
                )
                config[new] = config.pop(old)
        return config

    return validator


CONF_VOTRONIC_BLE_ID = "votronic_ble_id"

votronic_ble_ns = cg.esphome_ns.namespace("votronic_ble")
VotronicBle = votronic_ble_ns.class_(
    "VotronicBle", ble_client.BLEClientNode, cg.PollingComponent
)

CONFIG_SCHEMA = cv.All(
    cv.require_esphome_version(2026, 1, 0),
    cv.Schema(
        {
            cv.GenerateID(): cv.declare_id(VotronicBle),
            cv.Optional(
                CONF_THROTTLE, default="2s"
            ): cv.positive_time_period_milliseconds,
        }
    )
    .extend(ble_client.BLE_CLIENT_SCHEMA)
    .extend(cv.polling_component_schema("2s")),
)

# Centralized schema for subcomponents
VOTRONIC_BLE_SCHEMA = cv.Schema(
    {
        cv.GenerateID(CONF_VOTRONIC_BLE_ID): cv.use_id(VotronicBle),
    }
)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await ble_client.register_ble_node(var, config)

    cg.add_define("USE_ESP32_BLE_DEVICE")
    cg.add(var.set_throttle(config[CONF_THROTTLE]))
