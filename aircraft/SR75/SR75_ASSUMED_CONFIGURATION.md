# SR-75 JSBSim Assumed Configuration

## Purpose

This file stores the assumed configuration values used during the SR-75 JSBSim setup phase.

These values are temporary and will be replaced after exact CAD, mass, engine, RATO, and control-surface data are available.

Current active model philosophy:

- Fixed lift coefficient
- Fixed drag coefficient
- Fixed/simple pitch, roll, yaw stabilizing terms
- No alpha-based lift table for today's setup
- No variable aerodynamic coefficient model yet
- RATO file exists but remains inactive until ignition/cutoff/separation logic is added

---

## Airframe Assumptions

| Parameter | Value |
|---|---:|
| Airframe length | 1.53 m |
| Wingspan | 1.6 m |
| Wing area | 1.0 m² |
| Mean chord | 0.625 m |
| Empty mass | 82.5 kg |
| Fuel mass | 20 kg |
| Approx total mass | 102.5 kg |
| CG x | -0.15 m |
| CG y | 0.0 m |
| CG z | -0.05 m |
| Ixx | 18 kg·m² |
| Iyy | 45 kg·m² |
| Izz | 55 kg·m² |

---

## Control Surfaces — 4 Physical Surfaces

| Surface | Location / hinge assumption | Area | Max deflection | Servo rate |
|---|---|---:|---:|---:|
| Left elevon | x=0.20 m, y=-0.55 m, z=0.00 m | 0.045 m² | ±25° | 120°/s |
| Right elevon | x=0.20 m, y=+0.55 m, z=0.00 m | 0.045 m² | ±25° | 120°/s |
| Left rudder | x=-0.45 m, y=-0.35 m, z=0.18 m | 0.035 m² | ±25° | 100°/s |
| Right rudder | x=-0.45 m, y=+0.35 m, z=0.18 m | 0.035 m² | ±25° | 100°/s |

## Current Mixer Logic

Left elevon  = elevator + aileron  
Right elevon = elevator - aileron  
Left rudder  = rudder  
Right rudder = rudder  

Current JSBSim outputs:

- fcs/left-elevon-pos-norm
- fcs/right-elevon-pos-norm
- fcs/left-rudder-pos-norm
- fcs/right-rudder-pos-norm

These are currently logged in SR75_debug.csv.

---

## Engine Assumptions

| Parameter | Value |
|---|---:|
| Number of engines | 2 |
| Thrust per engine | 400 N |
| Total thrust | 800 N |
| Thrust per engine | 89.9 lbf |
| Engine left location | x=-0.5 m, y=-0.2 m, z=0.0 m |
| Engine right location | x=-0.5 m, y=+0.2 m, z=0.0 m |
| Thrust pitch direction | 0° |
| Thrust yaw direction | 0° |
| Thrust roll direction | 0° |
| Spool-up time assumption | 1.0 sec |
| Spool-down time assumption | 0.8 sec |
| Idle thrust assumption | 10% |
| Current test throttle | 0.35 |

Current engine file:

aircraft/SR75/Engines/sr75_turbojet.xml

---

## RATO Assumptions

| Parameter | Value |
|---|---:|
| RATO thrust | 3.5 kN |
| RATO thrust | 3500 N |
| RATO thrust | 786.8 lbf |
| Burn time | 3.0 sec |
| Booster total mass | 10 kg |
| Propellant mass | 8 kg |
| Dry mass | 2 kg |
| Booster mount x | -0.6 m |
| Booster mount y | 0.0 m |
| Booster mount z | -0.10 m |
| RATO pitch direction | 0° |
| RATO yaw direction | 0° |
| RATO roll direction | 0° |
| Launch rail angle | 12° assumed |
| Ignition time | 0.2 sec |
| Cutoff time | 3.2 sec |
| Separation time | 3.4 sec |

Current RATO file:

aircraft/SR75/Engines/rato_3p5kn.xml

RATO is currently kept inactive/commented in SR75.xml during cruise testing.

---

## Fixed Aerodynamic Baseline

Current active aerodynamic block uses fixed coefficients:

Lift = qbar × wing area × 0.58  
Drag = qbar × wing area × 0.035  

Pitch, roll, and yaw are kept as fixed/simple stabilizing/damping functions.

Variable aerodynamics are intentionally disabled for now.

Later variable model will include:

- CL-alpha table
- CD0 + induced drag
- Cm-alpha
- Cm-q
- elevator pitch authority
- roll/yaw derivative tuning

---

## Next Update Required After Exact Data

Replace these assumptions with final values from:

- CAD geometry
- Mass budget
- Inertia calculation
- Engine datasheet
- RATO datasheet
- Control surface layout
- Aerodynamic analysis
