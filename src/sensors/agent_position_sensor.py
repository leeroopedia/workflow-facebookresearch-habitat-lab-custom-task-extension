"""
Agent Position Sensor

A custom Habitat-Lab sensor that exposes the agent's 3D position
as an observation. Demonstrates the sensor extension pattern:
subclass ``habitat.Sensor``, implement the required abstract methods,
and register via ``@habitat.registry.register_sensor``.

Usage:
    Import this module before creating a Habitat environment so that
    the ``@register_sensor`` decorator executes at import time.
"""

from typing import Any

import numpy as np
from gym import spaces

import habitat
from habitat.core.simulator import SensorTypes, Simulator


@habitat.registry.register_sensor(name="agent_position_sensor")
class AgentPositionSensor(habitat.Sensor):
    """Sensor that returns the agent's current 3D position in world coordinates.

    This sensor queries the simulator for the agent state and returns
    a 3-element float32 array ``[x, y, z]``.

    Args:
        sim: The Habitat simulator instance.
        config: The sensor's structured config (``AgentPositionSensorConfig``).
    """

    def __init__(self, sim: Simulator, config: Any, **kwargs: Any) -> None:
        super().__init__(config=config)
        self._sim = sim

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "agent_position"

    def _get_sensor_type(self, *args: Any, **kwargs: Any) -> SensorTypes:
        return SensorTypes.POSITION

    def _get_observation_space(self, *args: Any, **kwargs: Any) -> spaces.Box:
        return spaces.Box(
            low=np.finfo(np.float32).min,
            high=np.finfo(np.float32).max,
            shape=(3,),
            dtype=np.float32,
        )

    def get_observation(
        self, observations: Any, *args: Any, episode: Any, **kwargs: Any
    ) -> np.ndarray:
        """Return the agent's current 3D position.

        Returns:
            A float32 array of shape ``(3,)`` representing ``[x, y, z]``.
        """
        agent_state = self._sim.get_agent_state()
        return np.array(agent_state.position, dtype=np.float32)
