# Hardware and calibration

**Status:** Awaiting physical assembly and inspection.

Planned manipulator: Adeept Arduino-compatible robotic arm, advertised as 5 DOF. Verify the exact revision and whether the advertised DOF includes the gripper.

Record the following after unboxing:

- Model and controller revision; matching manufacturer manual.
- Power supply requirements and approved connection procedure.
- Servo types, joint axes, direction conventions and neutral positions.
- Measured link lengths, gripper geometry and joint limits.
- Camera mount and coordinate frames.
- Safe stopping procedure and test conditions.

Follow the revision-specific servo initialization steps before attaching horns or loading the joints. Test one joint at a time in a clear workspace at low speed. Never force a joint or assume a full 180-degree safe range. Disconnect power before mechanical adjustments.

Do not use assumed geometry or angles for autonomous physical motion.
