"""
Path Length Measure

A custom measure that tracks the cumulative path length traveled
by the agent during an episode. Useful for efficiency metrics
(e.g., SPL variants) or reward shaping.
"""

from typing import Any

import numpy as np

import habitat


@habitat.registry.register_measure
class PathLengthMeasure(habitat.Measure):
    """Measure that accumulates the Euclidean distance the agent travels.

    On each step the measure computes the displacement from the
    previous position and adds it to a running total.

    Args:
        sim: The Habitat simulator instance.
        config: The measure's structured config (``PathLengthMeasureConfig``).
    """

    def __init__(self, sim: Any, config: Any, **kwargs: Any) -> None:
        self._sim = sim
        self._config = config
        self._previous_position: np.ndarray | None = None
        super().__init__()

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "path_length"

    def reset_metric(
        self, *args: Any, episode: Any, **kwargs: Any
    ) -> None:
        """Reset path length to zero and record the starting position."""
        self._previous_position = np.array(
            self._sim.get_agent_state().position, dtype=np.float32
        )
        self._metric = 0.0

    def update_metric(
        self, *args: Any, episode: Any, action: Any, **kwargs: Any
    ) -> None:
        """Add the step displacement to the cumulative path length."""
        current_position = np.array(
            self._sim.get_agent_state().position, dtype=np.float32
        )
        if self._previous_position is not None:
            step_distance = float(
                np.linalg.norm(current_position - self._previous_position)
            )
            self._metric += step_distance
        self._previous_position = current_position
