"""
Episode Info Measure

A custom measure that exposes episode metadata and a configurable
custom value as a metric. Demonstrates the define-register-configure
cycle for Habitat-Lab measures.
"""

from typing import Any

import habitat


@habitat.registry.register_measure
class EpisodeInfoMeasure(habitat.Measure):
    """Measure that returns episode metadata combined with a custom value.

    On each reset the measure captures the episode's attributes (scene,
    episode ID, start position, etc.) and appends a user-configurable
    ``VALUE`` from the structured config.

    Args:
        sim: The Habitat simulator instance.
        config: The measure's structured config (``EpisodeInfoMeasureConfig``).
    """

    def __init__(self, sim: Any, config: Any, **kwargs: Any) -> None:
        self._sim = sim
        self._config = config
        super().__init__()

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "episode_info"

    def reset_metric(
        self, *args: Any, episode: Any, **kwargs: Any
    ) -> None:
        """Reset the metric at the start of a new episode.

        Captures episode metadata and injects the configured ``VALUE``.
        """
        self._metric = vars(episode).copy()
        self._metric["custom_value"] = getattr(self._config, "VALUE", -1)

    def update_metric(
        self, *args: Any, episode: Any, action: Any, **kwargs: Any
    ) -> None:
        """Update the metric after each environment step.

        Re-captures episode metadata to reflect any changes.
        """
        self._metric = vars(episode).copy()
        self._metric["custom_value"] = getattr(self._config, "VALUE", -1)
