# Habitat-Lab Custom Task Extension

> Extend Habitat-Lab with custom sensors, measures, and actions using the registry pattern and Hydra configuration — without modifying the core framework.

## Overview

### What is this?

A template and reference implementation that shows how to add new functionality to [Habitat-Lab](https://github.com/facebookresearch/habitat-lab) from outside its source code. It uses Habitat's decorator-based registry system to define new observation sensors, evaluation measures, and action primitives that plug directly into the framework's environment loop.

### Why use this?

Habitat-Lab provides a rich set of built-in components, but research often requires novel observations (e.g., a custom object detector), custom reward signals, or new movement primitives. Without this pattern, you would need to fork and modify the Habitat-Lab source code — making upgrades painful and experiments hard to share. The registry extension pattern lets you add components as separate Python modules that work with any compatible Habitat-Lab version.

### When to use this?

Use this workflow when you need to:

- Add a new observation sensor (e.g., agent position, proximity readings, semantic labels)
- Define a custom evaluation metric or reward signal
- Create a new action primitive (e.g., lateral movement, object interaction)
- Compose multiple custom components into an experiment configuration

**Example use cases:**

- Adding a GPS-like sensor that returns the agent's world coordinates
- Tracking cumulative path length for efficiency-based rewards
- Implementing strafe (lateral movement) actions for navigation tasks
- Defining a domain-specific success metric for a novel task

---

## Quick Start

### Prerequisites

- Python 3.10+
- [habitat-lab](https://github.com/facebookresearch/habitat-lab) >= 0.3.0
- [habitat-sim](https://github.com/facebookresearch/habitat-sim) >= 0.3.0
- Scene data (e.g., `habitat_test_scenes` for basic testing)

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-facebookresearch-habitat-lab-custom-task-extension.git
cd workflow-facebookresearch-habitat-lab-custom-task-extension
pip install -r requirements.txt
```

Download test scene data (requires `habitat-sim`):

```bash
python -m habitat_sim.utils.datasets_download --uids habitat_test_scenes --data-path data/
```

### Basic Usage

Validate that all custom components register correctly (no scene data needed):

```bash
python scripts/validate_registration.py
```

Run the full workflow with a Habitat environment:

```bash
python scripts/register_and_run.py --num-episodes 2 --num-steps 20
```

Run with custom strafe actions enabled:

```bash
python scripts/register_and_run.py --enable-strafe --num-steps 50
```

---

## Project Structure

```
workflow-facebookresearch-habitat-lab-custom-task-extension/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   ├── default.yaml                # Default component parameters
│   └── experiments/
│       └── pointnav_with_custom.yaml  # Example experiment config
├── src/
│   ├── __init__.py
│   ├── sensors/                    # Custom sensor implementations
│   │   ├── __init__.py
│   │   ├── agent_position_sensor.py   # 3D agent position sensor
│   │   └── proximity_sensor.py        # Distance-to-goal sensor
│   ├── measures/                   # Custom measure implementations
│   │   ├── __init__.py
│   │   ├── episode_info_measure.py    # Episode metadata measure
│   │   └── path_length_measure.py     # Cumulative path length
│   ├── actions/                    # Custom action implementations
│   │   ├── __init__.py
│   │   └── strafe_action.py           # Strafe left/right actions
│   └── config/                     # Structured config dataclasses
│       ├── __init__.py
│       ├── sensor_configs.py
│       ├── measure_configs.py
│       └── action_configs.py
├── scripts/
│   ├── register_and_run.py         # Main entry point: full workflow
│   ├── validate_registration.py    # Lightweight registration check
│   └── run_gym_env.py              # Gym wrapper demo
├── examples/
│   ├── minimal_sensor.py           # ~30 line sensor template
│   ├── minimal_measure.py          # ~25 line measure template
│   └── minimal_action.py           # ~25 line action template
└── tests/
    ├── __init__.py
    ├── test_configs.py             # Config dataclass tests
    └── test_registration.py        # Registry integration tests
```

**Why this structure?** The repository mirrors the three extension types (sensors, measures, actions) as separate modules under `src/`, each with a matching config dataclass in `src/config/`. This separation of concerns makes it straightforward to add new components: create the class, create its config, and import it in a script. The `examples/` directory provides copy-paste starter templates.

---

## Configuration

Custom component parameters are defined as structured config dataclasses (Hydra-compatible) and injected programmatically into the Habitat config at runtime.

### Key Parameters

#### Sensors

| Parameter | Description | Default |
|-----------|-------------|---------|
| `AgentPositionSensorConfig.type` | Registry name | `"agent_position_sensor"` |
| `ProximitySensorConfig.type` | Registry name | `"proximity_sensor"` |
| `ProximitySensorConfig.max_range` | Maximum reportable distance (meters) | `50.0` |

#### Measures

| Parameter | Description | Default |
|-----------|-------------|---------|
| `EpisodeInfoMeasureConfig.type` | Registry name | `"EpisodeInfoMeasure"` |
| `EpisodeInfoMeasureConfig.VALUE` | Custom integer injected into metrics | `-1` |
| `PathLengthMeasureConfig.type` | Registry name | `"PathLengthMeasure"` |

#### Actions

| Parameter | Description | Default |
|-----------|-------------|---------|
| `StrafeActionConfig.type` | Registry name (`StrafeLeft` or `StrafeRight`) | `"StrafeLeft"` |
| `StrafeActionConfig.move_amount` | Lateral distance per step (meters) | `0.25` |
| `StrafeActionConfig.noise_amount` | Max random noise on movement | `0.0` |

---

## Detailed Usage

### Step-by-Step Guide

The Custom Task Extension workflow follows a consistent five-step cycle for every component type:

#### Step 1: Define the Component Class

Subclass the appropriate Habitat base class and implement the required abstract methods.

```python
import habitat
from habitat.core.simulator import SensorTypes
from gym import spaces
import numpy as np

class MyCustomSensor(habitat.Sensor):
    def __init__(self, sim, config, **kwargs):
        super().__init__(config=config)
        self._sim = sim

    def _get_uuid(self, *args, **kwargs) -> str:
        return "my_custom_sensor"

    def _get_sensor_type(self, *args, **kwargs):
        return SensorTypes.MEASUREMENT

    def _get_observation_space(self, *args, **kwargs):
        return spaces.Box(low=-1.0, high=1.0, shape=(3,), dtype=np.float32)

    def get_observation(self, observations, *args, episode, **kwargs):
        return np.zeros(3, dtype=np.float32)
```

#### Step 2: Register with the Registry

Apply the decorator to make the component discoverable at runtime:

```python
@habitat.registry.register_sensor(name="my_custom_sensor")
class MyCustomSensor(habitat.Sensor):
    ...
```

#### Step 3: Create a Structured Config

Define a typed dataclass extending the appropriate base config:

```python
from dataclasses import dataclass
from habitat.config.default_structured_configs import LabSensorConfig

@dataclass
class MyCustomSensorConfig(LabSensorConfig):
    type: str = "my_custom_sensor"
    # Add custom parameters here
```

#### Step 4: Wire into Hydra Configuration

Inject the config into the Habitat config before environment creation:

```python
import habitat
from habitat.config.read_write import read_write

config = habitat.get_config("benchmark/nav/pointnav/pointnav_habitat_test.yaml")
with read_write(config):
    config.habitat.task.lab_sensors["my_custom_sensor"] = MyCustomSensorConfig()
```

#### Step 5: Integration Testing

Create the environment and verify your component works:

```python
env = habitat.Env(config=config)
obs = env.reset()
assert "my_custom_sensor" in obs
print(obs["my_custom_sensor"])
env.close()
```

### Adding Your Own Components

1. Copy one of the `examples/minimal_*.py` templates
2. Modify the class to implement your logic
3. Create a config dataclass in `src/config/`
4. Import the component in your script before creating the environment
5. Inject the config and run

---

## Development

### Running Tests

```bash
# Config dataclass tests (no habitat-sim required)
pytest tests/test_configs.py -v

# Registration tests (requires habitat-lab)
pytest tests/test_registration.py -v

# All tests
pytest tests/ -v
```

### Validating Registration

```bash
python scripts/validate_registration.py
```

This prints a table showing whether each custom component is correctly registered in the Habitat registry.

---

## References

- [Habitat-Lab GitHub Repository](https://github.com/facebookresearch/habitat-lab)
- [Habitat-Lab Documentation](https://aihabitat.org/docs/habitat-lab/)
- [Habitat-Lab Registry API](https://github.com/facebookresearch/habitat-lab/blob/main/habitat-lab/habitat/core/registry.py)
- [Habitat-Lab Examples: New Actions](https://github.com/facebookresearch/habitat-lab/blob/main/examples/new_actions.py)
- [Habitat-Lab Examples: Custom Sensors and Measures](https://github.com/facebookresearch/habitat-lab/blob/main/examples/register_new_sensors_and_measures.py)
- [Hydra Configuration Framework](https://hydra.cc/)

---

## License

This project is released under the MIT License. The underlying Habitat-Lab framework is licensed under its own terms — see [Habitat-Lab LICENSE](https://github.com/facebookresearch/habitat-lab/blob/main/LICENSE).
