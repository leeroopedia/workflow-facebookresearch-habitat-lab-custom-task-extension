"""
Structured config dataclasses for custom actions.

Each dataclass extends ``ActionConfig`` and provides typed,
Hydra-compatible configuration for the corresponding action class.
"""

from dataclasses import dataclass, field

from habitat.config.default_structured_configs import ActionConfig


@dataclass
class StrafeActionConfig(ActionConfig):
    """Config for :class:`~src.actions.strafe_action.StrafeLeft` and
    :class:`~src.actions.strafe_action.StrafeRight`.

    Attributes:
        type: Registry name (``"StrafeLeft"`` or ``"StrafeRight"``).
        move_amount: Lateral distance (meters) per strafe step.
        noise_amount: Maximum random noise added to the movement distance.
    """

    type: str = "StrafeLeft"
    move_amount: float = 0.25
    noise_amount: float = 0.0
