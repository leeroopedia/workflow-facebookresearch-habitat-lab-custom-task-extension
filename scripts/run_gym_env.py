#!/usr/bin/env python3
"""
Run the custom-extended environment through the Gym wrapper.

Demonstrates using ``habitat.gym.make_gym_from_config`` so that
custom sensors appear in the standard Gym observation space and
custom actions appear in the action space.

Usage:
    python scripts/run_gym_env.py --config config/default.yaml
    python scripts/run_gym_env.py --help
"""

import argparse
import logging
import sys
from pathlib import Path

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
        help="Habitat YAML config path.",
    )
    parser.add_argument(
        "--num-steps",
        type=int,
        default=20,
        help="Number of steps per episode.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    logger.info("Gym wrapper demo with custom components")

    # Import custom components (triggers registration)
    import src.sensors.agent_position_sensor  # noqa: F401
    import src.sensors.proximity_sensor  # noqa: F401
    import src.measures.episode_info_measure  # noqa: F401
    import src.measures.path_length_measure  # noqa: F401

    from src.config.sensor_configs import (
        AgentPositionSensorConfig,
        ProximitySensorConfig,
    )
    from src.config.measure_configs import (
        EpisodeInfoMeasureConfig,
        PathLengthMeasureConfig,
    )

    import habitat
    from habitat.config.read_write import read_write

    config = habitat.get_config(args.config)

    with read_write(config):
        config.habitat.task.lab_sensors["agent_position_sensor"] = (
            AgentPositionSensorConfig()
        )
        config.habitat.task.lab_sensors["proximity_sensor"] = (
            ProximitySensorConfig(max_range=50.0)
        )
        config.habitat.task.measurements["episode_info"] = (
            EpisodeInfoMeasureConfig(VALUE=42)
        )
        config.habitat.task.measurements["path_length"] = (
            PathLengthMeasureConfig()
        )

    env = habitat.gym.make_gym_from_config(config)

    logger.info("Observation space: %s", env.observation_space)
    logger.info("Action space: %s", env.action_space)

    obs, info = env.reset()
    logger.info("Initial observation keys: %s", list(obs.keys()) if isinstance(obs, dict) else type(obs))

    for step_idx in range(args.num_steps):
        action = env.action_space.sample()
        obs, reward, terminated, truncated, info = env.step(action)
        if terminated or truncated:
            logger.info("Episode ended at step %d", step_idx + 1)
            obs, info = env.reset()

    env.close()
    logger.info("Gym demo completed.")


if __name__ == "__main__":
    main()
