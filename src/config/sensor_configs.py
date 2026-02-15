"""
Structured config dataclasses for custom sensors.

Each dataclass extends ``LabSensorConfig`` and provides typed,
Hydra-compatible configuration for the corresponding sensor class.
The ``type`` field must match the name under which the sensor is
registered in ``habitat.registry``.
"""

from dataclasses import dataclass, field

from habitat.config.default_structured_configs import LabSensorConfig

try:
    from omegaconf import MISSING
except ImportError:
    MISSING = "???"


@dataclass
class AgentPositionSensorConfig(LabSensorConfig):
    """Config for :class:`~src.sensors.agent_position_sensor.AgentPositionSensor`.

    Attributes:
        type: Registry name. Must be ``"agent_position_sensor"``.
    """

    type: str = "agent_position_sensor"


@dataclass
class ProximitySensorConfig(LabSensorConfig):
    """Config for :class:`~src.sensors.proximity_sensor.ProximitySensor`.

    Attributes:
        type: Registry name. Must be ``"proximity_sensor"``.
        max_range: Maximum reportable distance. Distances above this
            value are clamped.
    """

    type: str = "proximity_sensor"
    max_range: float = 50.0
