# Proposed system architecture

The project separates perception, task decisions, kinematics and hardware control. None of the following physical interfaces is implemented yet.

```mermaid
flowchart TD
    A[Camera] --> B[Object detection and pose estimation]
    B --> C[Task planner]
    C --> D[Kinematics and motion planning]
    D --> E[Validated joint commands]
    E --> F[Serial interface]
    F --> G[Arduino and servos]
    G --> H[Physical manipulation]
    H --> I[Visual verification]
    I --> C
    I --> J[Experiment log]
```

## Interfaces and conventions

Use metres and radians internally. Document coordinate frames and joint sign conventions. Convert to hardware-specific units only at the driver boundary.

Start with a planar two-joint mathematical model independent of hardware. The real arm model will depend on measured geometry, joint limits and gripper configuration.

The task planner should reject unreachable goals. The driver should validate commands and provide a safe stop or timeout strategy. Command acknowledgement is not proof of actual joint position. Distinguish commanded, estimated and measured state.

## Scope

Use lightweight inert objects and synthetic ELN records. The project does not require institutional code or real biological samples.
