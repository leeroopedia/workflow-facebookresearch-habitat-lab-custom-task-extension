#!/usr/bin/env python3
"""
Register custom components and run a Habitat environment.

This is the main entry point that demonstrates the complete Custom Task
Extension workflow:

1. Import custom components (triggers @registry.register_* decorators)
2. Load and modify Habitat configuration via Hydra
3. Inject custom sensor, measure, and action configs
4. Create the environment and run a short episode

Usage:
    python scripts/register_and_run.py --config config/default.yaml
    python scripts/register_and_run.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

# Ensure project root is on sys.path so ``src`` can be imported
_PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_PROJECT_ROOT))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--config",
        type=str,
        default="benchmark/nav/pointnav/pointnav_habitat_test.yaml",
        help="Path to a Habitat YAML config (relative to habitat-lab configs).",
    )
    parser.add_argument(
        "--num-steps",
        type=int,
        default=10,
        help="Number of environment steps to run per episode.",
    )
    parser.add_argument(
        "--num-episodes",
        type=int,
        default=1,
        help="Number of episodes to run.",
    )
    parser.add_argument(
        "--enable-strafe",
        action="store_true",
        default=False,
        help="Register custom strafe actions.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    logger.info("Custom Task Extension — register & run demo")

    # ------------------------------------------------------------------ #
    # Step 1 & 2: Import custom components → triggers registry decorators #
    # ------------------------------------------------------------------ #
    logger.info("Step 1-2: Importing and registering custom components...")
    from src.sensors.agent_position_sensor import AgentPositionSensor  # noqa: F401
    from src.sensors.proximity_sensor import ProximitySensor  # noqa: F401
    from src.measures.episode_info_measure import EpisodeInfoMeasure  # noqa: F401
    from src.measures.path_length_measure import PathLengthMeasure  # noqa: F401
    from src.actions.strafe_action import StrafeLeft, StrafeRight  # noqa: F401

    # Configs
    from src.config.sensor_configs import (
        AgentPositionSensorConfig,
        ProximitySensorConfig,
    )
    from src.config.measure_configs import (
        EpisodeInfoMeasureConfig,
        PathLengthMeasureConfig,
    )
    from src.config.action_configs import StrafeActionConfig

    logger.info("  ✓ AgentPositionSensor registered")
    logger.info("  ✓ ProximitySensor registered")
    logger.info("  ✓ EpisodeInfoMeasure registered")
    logger.info("  ✓ PathLengthMeasure registered")
    if args.enable_strafe:
        logger.info("  ✓ StrafeLeft / StrafeRight registered")

    # ------------------------------------------------------------------ #
    # Step 3-4: Build Hydra config and inject custom component configs   #
    # ------------------------------------------------------------------ #
    logger.info("Step 3-4: Building configuration...")
    import habitat
    from habitat.config.read_write import read_write

    config = habitat.get_config(args.config)

    with read_write(config):
        # Inject custom sensors
        config.habitat.task.lab_sensors["agent_position_sensor"] = (
            AgentPositionSensorConfig()
        )
        config.habitat.task.lab_sensors["proximity_sensor"] = (
            ProximitySensorConfig(max_range=50.0)
        )

        # Inject custom measures
        config.habitat.task.measurements["episode_info"] = (
            EpisodeInfoMeasureConfig(VALUE=42)
        )
        config.habitat.task.measurements["path_length"] = (
            PathLengthMeasureConfig()
        )

        # Optionally inject custom actions
        if args.enable_strafe:
            config.habitat.task.actions["strafe_left"] = StrafeActionConfig(
                type="StrafeLeft", move_amount=0.25, noise_amount=0.0
            )
            config.habitat.task.actions["strafe_right"] = StrafeActionConfig(
                type="StrafeRight", move_amount=0.25, noise_amount=0.0
            )

    logger.info("  Configuration built successfully.")

    # ------------------------------------------------------------------ #
    # Step 5: Create environment and run integration test                #
    # ------------------------------------------------------------------ #
    logger.info("Step 5: Creating environment and running episodes...")
    env = habitat.Env(config=config)

    for ep in range(args.num_episodes):
        observations = env.reset()
        logger.info(
            "Episode %d started | Observation keys: %s",
            ep + 1,
            list(observations.keys()),
        )

        if "agent_position" in observations:
            logger.info(
                "  agent_position = %s", observations["agent_position"]
            )
        if "proximity_to_goal" in observations:
            logger.info(
                "  proximity_to_goal = %.3f",
                observations["proximity_to_goal"][0],
            )

        for step_idx in range(args.num_steps):
            action = env.action_space.sample()
            observations = env.step(action)

            if env.episode_over:
                logger.info(
                    "  Episode ended at step %d", step_idx + 1
                )
                break

        metrics = env.get_metrics()
        logger.info("  Metrics: %s", {k: v for k, v in metrics.items()})

        if "path_length" in metrics:
            logger.info(
                "  Path length: %.3f meters", metrics["path_length"]
            )
        if "episode_info" in metrics:
            info = metrics["episode_info"]
            logger.info(
                "  Episode info custom_value: %s",
                info.get("custom_value", "N/A"),
            )

    env.close()
    logger.info("Completed successfully!")


if __name__ == "__main__":
    main()
