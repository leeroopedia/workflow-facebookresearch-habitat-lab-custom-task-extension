"""
Tests for component registration in the Habitat registry.

These tests verify that importing the custom component modules
correctly registers them in ``habitat.registry``. They require
``habitat-lab`` to be installed but not ``habitat-sim``.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Import modules to trigger registration
import src.sensors.agent_position_sensor  # noqa: F401
import src.sensors.proximity_sensor  # noqa: F401
import src.measures.episode_info_measure  # noqa: F401
import src.measures.path_length_measure  # noqa: F401
import src.actions.strafe_action  # noqa: F401

from habitat.core.registry import registry


def test_agent_position_sensor_registered():
    cls = registry.get_sensor("agent_position_sensor")
    assert cls is not None
    assert cls.__name__ == "AgentPositionSensor"


def test_proximity_sensor_registered():
    cls = registry.get_sensor("proximity_sensor")
    assert cls is not None
    assert cls.__name__ == "ProximitySensor"


def test_episode_info_measure_registered():
    cls = registry.get_measure("EpisodeInfoMeasure")
    assert cls is not None
    assert cls.__name__ == "EpisodeInfoMeasure"


def test_path_length_measure_registered():
    cls = registry.get_measure("PathLengthMeasure")
    assert cls is not None
    assert cls.__name__ == "PathLengthMeasure"


def test_strafe_left_registered():
    cls = registry.get_task_action("StrafeLeft")
    assert cls is not None
    assert cls.__name__ == "StrafeLeft"


def test_strafe_right_registered():
    cls = registry.get_task_action("StrafeRight")
    assert cls is not None
    assert cls.__name__ == "StrafeRight"
