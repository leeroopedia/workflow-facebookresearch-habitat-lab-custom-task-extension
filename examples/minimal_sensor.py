#!/usr/bin/env python3
"""
Minimal example: add a custom sensor to Habitat in ~30 lines.

This standalone file shows the smallest possible custom sensor
implementation. Copy and modify it as a starting point for your own.
"""

from typing import Any

import numpy as np
from gym import spaces

import habitat
from habitat.core.simulator import SensorTypes


@habitat.registry.register_sensor(name="my_sensor")
class MySensor(habitat.Sensor):
    def __init__(self, sim, config, **kwargs):
        super().__init__(config=config)
        self._sim = sim

    def _get_uuid(self, *args, **kwargs) -> str:
        return "my_sensor"

    def _get_sensor_type(self, *args, **kwargs):
        return SensorTypes.MEASUREMENT

    def _get_observation_space(self, *args, **kwargs):
        return spaces.Box(low=-1.0, high=1.0, shape=(1,), dtype=np.float32)

    def get_observation(self, observations, *args, episode, **kwargs):
        # Replace this with your custom observation logic
        return np.array([0.0], dtype=np.float32)


if __name__ == "__main__":
    from habitat.core.registry import registry

    cls = registry.get_sensor("my_sensor")
    print(f"Registered: {cls.__name__}")
