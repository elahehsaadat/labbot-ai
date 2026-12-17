# LabBot AI

**Vision-guided robotic manipulation for intelligent laboratory automation**

Status: Early development — mathematical modelling and hardware preparation.

## Objective

Build a low-cost robotic laboratory assistant that can identify, locate and manipulate lightweight objects using camera-based perception and structured experimental information. The project is an independent educational engineering prototype, not a validated laboratory instrument.

## Hardware

- Adeept Arduino-compatible robotic arm (advertised as 5 DOF; exact joint layout and dimensions to be confirmed after assembly).
- Host computer.
- Fixed external camera (planned).

## Roadmap

| Stage | Status |
| --- | --- |
| M0 — Planar kinematics and visualization | Next |
| M1 — Hardware assembly and calibration | Planned |
| M2 — Python–Arduino serial interface | Planned |
| M3 — Cartesian positioning | Planned |
| M4 — ROS 2 integration | Planned |
| M5 — Camera calibration and object pose estimation | Planned |
| M6 — Autonomous pick-and-place and verification | Planned |
| M7 — Mock ELN integration and performance evaluation | Planned |

## Development setup

Python 3.10 or newer.

```bash
git clone https://github.com/elahehsaadat/labbot-ai.git
cd labbot-ai
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python -m pytest
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1` instead.

The initial package is a scaffold; kinematics, simulation and physical control are not yet implemented.

## Repository layout

- `src/labbot/`: reusable Python robotics package.
- `tests/`: automated tests.
- `docs/`: architecture, roadmap and hardware notes.
- [Issues](https://github.com/elahehsaadat/labbot-ai/issues): development tasks and acceptance criteria.

## Engineering approach

Start with a two-link planar model, then replace illustrative geometry with measured hardware parameters. Validate kinematics and safe joint limits before connecting perception or autonomous control. Record commanded versus measured positions separately. Evaluate positioning error, repeatability, task success and failure handling.

## Documentation

[Architecture](docs/architecture.md) · [Roadmap](docs/roadmap.md) · [Hardware](docs/hardware.md)

## License

[MIT](LICENSE)
