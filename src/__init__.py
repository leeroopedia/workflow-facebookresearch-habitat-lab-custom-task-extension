"""
Habitat-Lab Custom Task Extension

A template and reference implementation for extending Habitat-Lab with
custom sensors, measures, and actions using the registry pattern and
Hydra structured configuration system.
"""

from src.sensors.agent_position_sensor import AgentPositionSensor
from src.sensors.proximity_sensor import ProximitySensor
from src.measures.episode_info_measure import EpisodeInfoMeasure
from src.measures.path_length_measure import PathLengthMeasure
from src.actions.strafe_action import StrafeLeft, StrafeRight

__all__ = [
    "AgentPositionSensor",
    "ProximitySensor",
    "EpisodeInfoMeasure",
    "PathLengthMeasure",
    "StrafeLeft",
    "StrafeRight",
]
