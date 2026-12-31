import esphome.codegen as cg
from esphome.components import sensor
import esphome.config_validation as cv
from esphome.const import (
    DEVICE_CLASS_CURRENT,
    DEVICE_CLASS_EMPTY,
    DEVICE_CLASS_POWER,
    DEVICE_CLASS_TEMPERATURE,
    DEVICE_CLASS_VOLTAGE,
    ENTITY_CATEGORY_DIAGNOSTIC,
    ICON_EMPTY,
    STATE_CLASS_MEASUREMENT,
    UNIT_AMPERE,
    UNIT_CELSIUS,
    UNIT_EMPTY,
    UNIT_PERCENT,
    UNIT_VOLT,
    UNIT_WATT,
)

from . import CONF_VOTRONIC_ID, VOTRONIC_COMPONENT_SCHEMA, deprecated_renames

DEPENDENCIES = ["votronic"]

CODEOWNERS = ["@syssi"]

CONF_BATTERY_COMPUTER_BATTERY_VOLTAGE = "battery_computer_battery_voltage"
CONF_BATTERY_COMPUTER_SECONDARY_BATTERY_VOLTAGE = (
    "battery_computer_secondary_battery_voltage"
)
CONF_BATTERY_COMPUTER_BATTERY_CAPACITY_REMAINING = (
    "battery_computer_battery_capacity_remaining"
)
CONF_BATTERY_COMPUTER_BATTERY_CHARGE = "battery_computer_battery_charge"
CONF_BATTERY_COMPUTER_CURRENT = "battery_computer_current"
CONF_BATTERY_COMPUTER_POWER = "battery_computer_power"
CONF_BATTERY_COMPUTER_BATTERY_NOMINAL_CAPACITY = (
    "battery_computer_battery_nominal_capacity"
)
CONF_BATTERY_COMPUTER_BATTERY_STATUS_BITMASK = "battery_computer_battery_status_bitmask"

CONF_PV_BATTERY_VOLTAGE = "pv_battery_voltage"
CONF_PV_VOLTAGE = "pv_voltage"
CONF_PV_CHARGING_CURRENT = "pv_charging_current"
CONF_PV_BATTERY_STATUS_BITMASK = "pv_battery_status_bitmask"
CONF_PV_CONTROLLER_STATUS_BITMASK = "pv_controller_status_bitmask"
CONF_PV_CHARGING_POWER = "pv_charging_power"
CONF_PV_MODE_SETTING_ID = "pv_mode_setting_id"
CONF_PV_CONTROLLER_TEMPERATURE = "pv_controller_temperature"

CONF_CHARGER_BATTERY_VOLTAGE = "charger_battery_voltage"
CONF_CHARGER_SECONDARY_BATTERY_VOLTAGE = "charger_secondary_battery_voltage"
CONF_CHARGER_CURRENT = "charger_current"
CONF_CHARGER_POWER = "charger_power"
CONF_CHARGER_LOAD = "charger_load"
CONF_CHARGER_BATTERY_STATUS_BITMASK = "charger_battery_status_bitmask"
CONF_CHARGER_CONTROLLER_STATUS_BITMASK = "charger_controller_status_bitmask"
CONF_CHARGER_MODE_SETTING_ID = "charger_mode_setting_id"
CONF_CHARGER_CONTROLLER_TEMPERATURE = "charger_controller_temperature"

CONF_CHARGING_CONVERTER_BATTERY_VOLTAGE = "charging_converter_battery_voltage"
CONF_CHARGING_CONVERTER_SECONDARY_BATTERY_VOLTAGE = (
    "charging_converter_secondary_battery_voltage"
)
CONF_CHARGING_CONVERTER_CURRENT = "charging_converter_current"
CONF_CHARGING_CONVERTER_POWER = "charging_converter_power"
CONF_CHARGING_CONVERTER_LOAD = "charging_converter_load"
CONF_CHARGING_CONVERTER_BATTERY_TEMPERATURE = "charging_converter_battery_temperature"
CONF_CHARGING_CONVERTER_MODE_SETTING_ID = "charging_converter_mode_setting_id"
CONF_CHARGING_CONVERTER_BATTERY_STATUS_BITMASK = (
    "charging_converter_battery_status_bitmask"
)
CONF_CHARGING_CONVERTER_CONTROLLER_STATUS_BITMASK = (
    "charging_converter_controller_status_bitmask"
)

ICON_BATTERY_CAPACITY_REMAINING = "mdi:battery-50"
ICON_BATTERY_CHARGE = "mdi:battery-50"
ICON_CURRENT_DC = "mdi:current-dc"
ICON_BATTERY_NOMINAL_CAPACITY = "mdi:battery"

ICON_STATUS_BITMASK = "mdi:alert-circle-outline"
ICON_MODE_SETTING_ID = "mdi:car-battery"

UNIT_AMPERE_HOURS = "Ah"

SENSOR_DEFS = {
    CONF_BATTERY_COMPUTER_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_SECONDARY_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_BATTERY_CAPACITY_REMAINING: {
        "unit_of_measurement": UNIT_AMPERE_HOURS,
        "icon": ICON_BATTERY_CAPACITY_REMAINING,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_BATTERY_CHARGE: {
        "unit_of_measurement": UNIT_PERCENT,
        "icon": ICON_BATTERY_CHARGE,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_CURRENT: {
        "unit_of_measurement": UNIT_AMPERE,
        "icon": ICON_CURRENT_DC,
        "accuracy_decimals": 3,
        "device_class": DEVICE_CLASS_CURRENT,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_POWER: {
        "unit_of_measurement": UNIT_WATT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_POWER,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_BATTERY_NOMINAL_CAPACITY: {
        "unit_of_measurement": UNIT_AMPERE_HOURS,
        "icon": ICON_BATTERY_NOMINAL_CAPACITY,
        "accuracy_decimals": 1,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_BATTERY_COMPUTER_BATTERY_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGER_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGER_SECONDARY_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGER_CURRENT: {
        "unit_of_measurement": UNIT_AMPERE,
        "icon": ICON_CURRENT_DC,
        "accuracy_decimals": 3,
        "device_class": DEVICE_CLASS_CURRENT,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGER_POWER: {
        "unit_of_measurement": UNIT_WATT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_POWER,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGER_LOAD: {
        "unit_of_measurement": UNIT_PERCENT,
        "icon": ICON_BATTERY_CHARGE,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGER_BATTERY_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGER_CONTROLLER_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGER_MODE_SETTING_ID: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_MODE_SETTING_ID,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_PV_CONTROLLER_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGER_CONTROLLER_TEMPERATURE: {
        "unit_of_measurement": UNIT_CELSIUS,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_TEMPERATURE,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGING_CONVERTER_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGING_CONVERTER_SECONDARY_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGING_CONVERTER_LOAD: {
        "unit_of_measurement": UNIT_PERCENT,
        "icon": ICON_BATTERY_CHARGE,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGING_CONVERTER_CURRENT: {
        "unit_of_measurement": UNIT_AMPERE,
        "icon": ICON_CURRENT_DC,
        "accuracy_decimals": 3,
        "device_class": DEVICE_CLASS_CURRENT,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGING_CONVERTER_POWER: {
        "unit_of_measurement": UNIT_WATT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_POWER,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_CHARGING_CONVERTER_BATTERY_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGING_CONVERTER_CONTROLLER_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGING_CONVERTER_MODE_SETTING_ID: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_MODE_SETTING_ID,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_CHARGING_CONVERTER_BATTERY_TEMPERATURE: {
        "unit_of_measurement": UNIT_CELSIUS,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_TEMPERATURE,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_PV_BATTERY_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_PV_VOLTAGE: {
        "unit_of_measurement": UNIT_VOLT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 2,
        "device_class": DEVICE_CLASS_VOLTAGE,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_PV_CHARGING_CURRENT: {
        "unit_of_measurement": UNIT_AMPERE,
        "icon": ICON_CURRENT_DC,
        "accuracy_decimals": 1,
        "device_class": DEVICE_CLASS_CURRENT,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_PV_CHARGING_POWER: {
        "unit_of_measurement": UNIT_WATT,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 1,
        "device_class": DEVICE_CLASS_POWER,
        "state_class": STATE_CLASS_MEASUREMENT,
    },
    CONF_PV_BATTERY_STATUS_BITMASK: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_STATUS_BITMASK,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_PV_MODE_SETTING_ID: {
        "unit_of_measurement": UNIT_EMPTY,
        "icon": ICON_MODE_SETTING_ID,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_EMPTY,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
    CONF_PV_CONTROLLER_TEMPERATURE: {
        "unit_of_measurement": UNIT_CELSIUS,
        "icon": ICON_EMPTY,
        "accuracy_decimals": 0,
        "device_class": DEVICE_CLASS_TEMPERATURE,
        "state_class": STATE_CLASS_MEASUREMENT,
        "entity_category": ENTITY_CATEGORY_DIAGNOSTIC,
    },
}

_RENAMED_SENSORS = {
    "state_of_charge": CONF_BATTERY_COMPUTER_BATTERY_CHARGE,
    "current": CONF_BATTERY_COMPUTER_CURRENT,
    "power": CONF_BATTERY_COMPUTER_POWER,
    "battery_capacity_remaining": CONF_BATTERY_COMPUTER_BATTERY_CAPACITY_REMAINING,
    "battery_nominal_capacity": CONF_BATTERY_COMPUTER_BATTERY_NOMINAL_CAPACITY,
    "battery_status_bitmask": CONF_BATTERY_COMPUTER_BATTERY_STATUS_BITMASK,
    "charging_converter_controller_temperature": (
        CONF_CHARGING_CONVERTER_BATTERY_TEMPERATURE
    ),
    "pv_current": CONF_PV_CHARGING_CURRENT,
    "pv_power": CONF_PV_CHARGING_POWER,
}

CONFIG_SCHEMA = cv.All(
    deprecated_renames(_RENAMED_SENSORS),
    VOTRONIC_COMPONENT_SCHEMA.extend(
        {
            cv.Optional(key): sensor.sensor_schema(**kwargs)
            for key, kwargs in SENSOR_DEFS.items()
        }
    ).extend(
        {
            cv.Optional("battery_voltage"): cv.invalid(
                "sensor.battery_voltage was ambiguous (shared between the PV, "
                f"charger and battery computer frames); use one of "
                f"'{CONF_PV_BATTERY_VOLTAGE}', '{CONF_CHARGER_BATTERY_VOLTAGE}' or "
                f"'{CONF_BATTERY_COMPUTER_BATTERY_VOLTAGE}' instead."
            ),
            cv.Optional("secondary_battery_voltage"): cv.invalid(
                "sensor.secondary_battery_voltage was ambiguous (shared between "
                f"the charger and battery computer frames); use one of "
                f"'{CONF_CHARGER_SECONDARY_BATTERY_VOLTAGE}' or "
                f"'{CONF_BATTERY_COMPUTER_SECONDARY_BATTERY_VOLTAGE}' instead."
            ),
        }
    ),
)


async def to_code(config):
    hub = await cg.get_variable(config[CONF_VOTRONIC_ID])
    for key in SENSOR_DEFS:
        if key in config:
            conf = config[key]
            sens = await sensor.new_sensor(conf)
            cg.add(getattr(hub, f"set_{key}_sensor")(sens))
