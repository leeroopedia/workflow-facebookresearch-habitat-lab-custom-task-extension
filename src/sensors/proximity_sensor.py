"""
Proximity Sensor

A custom sensor that reports the Euclidean distance from the agent's
current position to the episode's goal location. Useful for reward
shaping or as an auxiliary observation channel.
"""

from typing import Any

import numpy as np
from gym import spaces

import habitat
from habitat.core.simulator import SensorTypes, Simulator


@habitat.registry.register_sensor(name="proximity_sensor")
class ProximitySensor(habitat.Sensor):
    """Sensor that returns the Euclidean distance to the goal.

    The distance is a scalar float32 value representing how far the
    agent is from the goal position specified in the current episode.

    Args:
        sim: The Habitat simulator instance.
        config: The sensor's structured config (``ProximitySensorConfig``).
    """

    def __init__(self, sim: Simulator, config: Any, **kwargs: Any) -> None:
        super().__init__(config=config)
        self._sim = sim
        self._max_range: float = getattr(config, "max_range", 50.0)

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "proximity_to_goal"

    def _get_sensor_type(self, *args: Any, **kwargs: Any) -> SensorTypes:
        return SensorTypes.MEASUREMENT

    def _get_observation_space(self, *args: Any, **kwargs: Any) -> spaces.Box:
        return spaces.Box(
            low=0.0,
            high=self._max_range,
            shape=(1,),
            dtype=np.float32,
        )

    def get_observation(
        self, observations: Any, *args: Any, episode: Any, **kwargs: Any
    ) -> np.ndarray:
        """Return the distance from the agent to the goal.

        Returns:
            A float32 array of shape ``(1,)`` with the Euclidean distance.
        """
        agent_position = np.array(
            self._sim.get_agent_state().position, dtype=np.float32
        )
        goal_position = np.array(episode.goals[0].position, dtype=np.float32)
        distance = np.linalg.norm(agent_position - goal_position)
        return np.array(
            [min(float(distance), self._max_range)], dtype=np.float32
        )
