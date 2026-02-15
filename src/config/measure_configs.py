"""
Structured config dataclasses for custom measures.

Each dataclass extends ``MeasurementConfig`` and provides typed,
Hydra-compatible configuration for the corresponding measure class.
"""

from dataclasses import dataclass, field

from habitat.config.default_structured_configs import MeasurementConfig


@dataclass
class EpisodeInfoMeasureConfig(MeasurementConfig):
    """Config for :class:`~src.measures.episode_info_measure.EpisodeInfoMeasure`.

    Attributes:
        type: Registry name. Must be ``"EpisodeInfoMeasure"``.
        VALUE: A custom integer value injected into the episode info dict.
    """

    type: str = "EpisodeInfoMeasure"
    VALUE: int = -1


@dataclass
class PathLengthMeasureConfig(MeasurementConfig):
    """Config for :class:`~src.measures.path_length_measure.PathLengthMeasure`.

    Attributes:
        type: Registry name. Must be ``"PathLengthMeasure"``.
    """

    type: str = "PathLengthMeasure"
