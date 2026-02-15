#!/usr/bin/env python3
"""
Minimal example: add a custom action to Habitat in ~25 lines.

This standalone file shows the smallest possible custom action
implementation.
"""

from typing import Any

import habitat
from habitat.core.embodied_task import SimulatorTaskAction


@habitat.registry.register_task_action
class MyAction(SimulatorTaskAction):
    def __init__(self, *args, config, sim, **kwargs):
        super().__init__(*args, config=config, sim=sim, **kwargs)
        self._sim = sim

    def _get_uuid(self, *args, **kwargs) -> str:
        return "my_action"

    def step(self, *args, **kwargs):
        # Replace this with your custom action logic
        return self._sim.get_observations_at(
            self._sim.get_agent_state().position,
            self._sim.get_agent_state().rotation,
        )


if __name__ == "__main__":
    from habitat.core.registry import registry

    cls = registry.get_task_action("MyAction")
    print(f"Registered: {cls.__name__}")
