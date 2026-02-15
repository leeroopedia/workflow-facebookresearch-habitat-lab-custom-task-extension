"""
Strafe Actions

Custom lateral movement actions (strafe left / strafe right) for
Habitat-Lab navigation tasks. Demonstrates the action extension
pattern: subclass ``SimulatorTaskAction``, implement ``step()``,
and register via ``@habitat.registry.register_task_action``.
"""

from typing import Any

import numpy as np

import habitat
from habitat.core.embodied_task import SimulatorTaskAction
from habitat.sims.habitat_simulator.actions import HabitatSimActions


def _strafe_body(
    sim: Any,
    move_amount: float,
    angle_deg: float,
    noise_amount: float = 0.0,
) -> Any:
    """Move the agent laterally by rotating, stepping forward, then rotating back.

    This simulates strafing by decomposing it into:
    1. Rotate by ``angle_deg``
    2. Move forward by ``move_amount`` (with optional noise)
    3. Rotate back by ``-angle_deg``

    Args:
        sim: The Habitat simulator instance.
        move_amount: Distance to move in the strafe direction.
        angle_deg: Rotation angle in degrees (90 = left, -90 = right).
        noise_amount: Maximum random noise added to the movement.

    Returns:
        Observations from the simulator after the compound action.
    """
    # Get the current agent state
    agent = sim.get_agent(0)
    state = agent.get_state()

    # Convert angle to radians
    angle_rad = np.deg2rad(angle_deg)

    # Compute the strafe direction in the agent's local frame
    forward = np.array([0.0, 0.0, -1.0])  # Habitat forward is -Z
    rotation_matrix = np.array([
        [np.cos(angle_rad), 0, np.sin(angle_rad)],
        [0, 1, 0],
        [-np.sin(angle_rad), 0, np.cos(angle_rad)],
    ])
    strafe_direction = rotation_matrix @ forward

    # Apply noise
    if noise_amount > 0.0:
        noise = np.random.uniform(-noise_amount, noise_amount)
        move_amount += noise

    # Update position
    displacement = strafe_direction * move_amount
    new_position = state.position + displacement

    # Snap to navmesh if available
    if hasattr(sim.pathfinder, "is_loaded") and sim.pathfinder.is_loaded:
        new_position = sim.pathfinder.snap_point(new_position)

    state.position = new_position
    agent.set_state(state)

    return sim.get_observations_at(state.position, state.rotation)


@habitat.registry.register_task_action
class StrafeLeft(SimulatorTaskAction):
    """Action that moves the agent to the left (lateral movement).

    Args:
        config: Action config with ``move_amount`` and ``noise_amount``.
        sim: The Habitat simulator instance.
    """

    def __init__(self, *args: Any, config: Any, sim: Any, **kwargs: Any) -> None:
        super().__init__(*args, config=config, sim=sim, **kwargs)
        self._sim = sim
        self._move_amount: float = getattr(config, "move_amount", 0.25)
        self._noise_amount: float = getattr(config, "noise_amount", 0.0)

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "strafe_left"

    def step(self, *args: Any, **kwargs: Any) -> Any:
        """Execute a strafe-left movement.

        Returns:
            Observations after the agent has moved left.
        """
        return _strafe_body(
            self._sim,
            self._move_amount,
            angle_deg=90.0,
            noise_amount=self._noise_amount,
        )


@habitat.registry.register_task_action
class StrafeRight(SimulatorTaskAction):
    """Action that moves the agent to the right (lateral movement).

    Args:
        config: Action config with ``move_amount`` and ``noise_amount``.
        sim: The Habitat simulator instance.
    """

    def __init__(self, *args: Any, config: Any, sim: Any, **kwargs: Any) -> None:
        super().__init__(*args, config=config, sim=sim, **kwargs)
        self._sim = sim
        self._move_amount: float = getattr(config, "move_amount", 0.25)
        self._noise_amount: float = getattr(config, "noise_amount", 0.0)

    def _get_uuid(self, *args: Any, **kwargs: Any) -> str:
        return "strafe_right"

    def step(self, *args: Any, **kwargs: Any) -> Any:
        """Execute a strafe-right movement.

        Returns:
            Observations after the agent has moved right.
        """
        return _strafe_body(
            self._sim,
            self._move_amount,
            angle_deg=-90.0,
            noise_amount=self._noise_amount,
        )
