#!/usr/bin/env python3
"""
Validate that custom components are correctly registered in Habitat's registry.

This lightweight script imports all custom components, checks they appear
in the global registry, and prints a summary. It does **not** create an
environment, so it works without scene data or ``habitat-sim``.

Usage:
    python scripts/validate_registration.py
"""

import sys
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))


def main() -> None:
    # Import to trigger registration decorators
    import src.sensors.agent_position_sensor  # noqa: F401
    import src.sensors.proximity_sensor  # noqa: F401
    import src.measures.episode_info_measure  # noqa: F401
    import src.measures.path_length_measure  # noqa: F401
    import src.actions.strafe_action  # noqa: F401

    from habitat.core.registry import registry

    checks = [
        ("sensor", "agent_position_sensor"),
        ("sensor", "proximity_sensor"),
        ("measure", "EpisodeInfoMeasure"),
        ("measure", "PathLengthMeasure"),
        ("task_action", "StrafeLeft"),
        ("task_action", "StrafeRight"),
    ]

    all_ok = True
    for component_type, name in checks:
        getter = getattr(registry, f"get_{component_type}", None)
        if getter is None:
            print(f"[ERROR] No getter for type '{component_type}'")
            all_ok = False
            continue

        try:
            cls = getter(name)
            print(f"[OK]    {component_type:12s} | {name:30s} -> {cls.__name__}")
        except Exception as exc:
            print(f"[FAIL]  {component_type:12s} | {name:30s} -> {exc}")
            all_ok = False

    print()
    if all_ok:
        print("All custom components registered successfully.")
    else:
        print("Some components failed registration. See errors above.")
        sys.exit(1)


if __name__ == "__main__":
    main()
