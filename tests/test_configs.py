"""
Tests for structured config dataclasses.

These tests verify that config dataclasses have the expected fields
and default values, and that they can be instantiated correctly.
They do not require ``habitat-sim`` or scene data.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.config.sensor_configs import (
    AgentPositionSensorConfig,
    ProximitySensorConfig,
)
from src.config.measure_configs import (
    EpisodeInfoMeasureConfig,
    PathLengthMeasureConfig,
)
from src.config.action_configs import StrafeActionConfig


def test_agent_position_sensor_config_defaults():
    cfg = AgentPositionSensorConfig()
    assert cfg.type == "agent_position_sensor"


def test_proximity_sensor_config_defaults():
    cfg = ProximitySensorConfig()
    assert cfg.type == "proximity_sensor"
    assert cfg.max_range == 50.0


def test_proximity_sensor_config_custom():
    cfg = ProximitySensorConfig(max_range=100.0)
    assert cfg.max_range == 100.0


def test_episode_info_measure_config_defaults():
    cfg = EpisodeInfoMeasureConfig()
    assert cfg.type == "EpisodeInfoMeasure"
    assert cfg.VALUE == -1


def test_episode_info_measure_config_custom():
    cfg = EpisodeInfoMeasureConfig(VALUE=42)
    assert cfg.VALUE == 42


def test_path_length_measure_config_defaults():
    cfg = PathLengthMeasureConfig()
    assert cfg.type == "PathLengthMeasure"


def test_strafe_action_config_defaults():
    cfg = StrafeActionConfig()
    assert cfg.type == "StrafeLeft"
    assert cfg.move_amount == 0.25
    assert cfg.noise_amount == 0.0


def test_strafe_action_config_for_right():
    cfg = StrafeActionConfig(type="StrafeRight", move_amount=0.3, noise_amount=0.1)
    assert cfg.type == "StrafeRight"
    assert cfg.move_amount == 0.3
    assert cfg.noise_amount == 0.1
