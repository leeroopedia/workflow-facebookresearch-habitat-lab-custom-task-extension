"""Structured config dataclasses for custom Habitat-Lab components."""

from src.config.sensor_configs import AgentPositionSensorConfig, ProximitySensorConfig
from src.config.measure_configs import EpisodeInfoMeasureConfig, PathLengthMeasureConfig
from src.config.action_configs import StrafeActionConfig

__all__ = [
    "AgentPositionSensorConfig",
    "ProximitySensorConfig",
    "EpisodeInfoMeasureConfig",
    "PathLengthMeasureConfig",
    "StrafeActionConfig",
]
