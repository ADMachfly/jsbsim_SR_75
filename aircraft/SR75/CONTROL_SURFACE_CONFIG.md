# SR-75 Control Surface Configuration

## Visual Reference

The uploaded SR-75 top and side images show four main physical control surfaces:

1. Left elevon / left wing trailing-edge control surface
2. Right elevon / right wing trailing-edge control surface
3. Left rudder / left vertical-fin rudder
4. Right rudder / right vertical-fin rudder

The control surfaces are located near the aft/trailing-edge region of the aircraft.

---

## Coordinate Convention

Current JSBSim convention used in SR75.xml:

| Axis | Meaning |
|---|---|
| +X | Nose/front |
| -X | Tail/rear |
| +Y | Right side |
| -Y | Left side |
| Z | Vertical axis |

---

## Physical Control Surfaces

| Surface | JSBSim property |
|---|---|
| Left elevon | fcs/left-elevon-pos-norm |
| Right elevon | fcs/right-elevon-pos-norm |
| Left rudder | fcs/left-rudder-pos-norm |
| Right rudder | fcs/right-rudder-pos-norm |

---

## Mixer Logic

Left elevon  = elevator + aileron  
Right elevon = elevator - aileron  
Left rudder  = rudder  
Right rudder = rudder  

This matches the SR-75 fixed-wing / delta-wing layout where the rear wing surfaces act as elevons.

---

## Updated Assumed Geometry Based on Image

| Surface | x | y | z | Area | Max deflection | Servo rate |
|---|---:|---:|---:|---:|---:|---:|
| Left elevon | -0.55 m | -0.55 m | 0.00 m | 0.055 m² | ±25° | 120°/s |
| Right elevon | -0.55 m | +0.55 m | 0.00 m | 0.055 m² | ±25° | 120°/s |
| Left rudder | -0.62 m | -0.32 m | +0.18 m | 0.035 m² | ±25° | 100°/s |
| Right rudder | -0.62 m | +0.32 m | +0.18 m | 0.035 m² | ±25° | 100°/s |

---

## Current Implementation Status

Implemented in SR75.xml:

- elevator command
- aileron command
- rudder command
- left elevon mixer
- right elevon mixer
- left rudder mixer
- right rudder mixer
- debug logging for all 4 normalized surface outputs

Current active properties:

- fcs/left-elevon-pos-norm
- fcs/right-elevon-pos-norm
- fcs/left-rudder-pos-norm
- fcs/right-rudder-pos-norm

---

## Current Limitation

The control-surface geometry is documented but not yet used inside variable aerodynamic equations.

The current aerodynamic block remains fixed/simple as requested.

Later variable-aero work will use these surfaces for:

- pitch moment from elevons
- roll moment from differential elevons
- yaw moment from rudders
- drag increase due to control deflection

---

## Later Required Exact Inputs

Replace the assumed values after CAD confirmation:

1. Exact left elevon hinge line
2. Exact right elevon hinge line
3. Exact left rudder hinge line
4. Exact right rudder hinge line
5. Exact surface areas
6. Exact max deflection angles
7. Servo rate limits
8. Servo delay
9. Sign convention validation with ArduPilot
