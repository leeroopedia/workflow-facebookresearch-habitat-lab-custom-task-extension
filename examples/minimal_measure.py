#!/usr/bin/env python3
"""
Minimal example: add a custom measure to Habitat in ~25 lines.

This standalone file shows the smallest possible custom measure
implementation.
"""

from typing import Any

import habitat


@habitat.registry.register_measure
class MyMeasure(habitat.Measure):
    def __init__(self, sim, config, **kwargs):
        self._sim = sim
        super().__init__()

    def _get_uuid(self, *args, **kwargs) -> str:
        return "my_measure"

    def reset_metric(self, *args, episode, **kwargs):
        self._metric = 0.0

    def update_metric(self, *args, episode, action, **kwargs):
        # Replace this with your custom metric logic
        self._metric += 1.0


if __name__ == "__main__":
    from habitat.core.registry import registry

    cls = registry.get_measure("MyMeasure")
    print(f"Registered: {cls.__name__}")
