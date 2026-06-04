# SR-75 Required Inputs for Basic 6-DOF JSBSim Model

## 1. Mass Properties

| Parameter | Current / Required Value | Purpose |
|---|---:|---|
| Aircraft mass | 80–82.5 kg | Force and acceleration calculation |
| Fuel mass | 20 kg placeholder | Total mass and CG shift |
| RATO mass | 10 kg | Launch mass during booster phase |
| CG X | -0.15 m initial | Pitch stability |
| CG Y | 0.0 m | Lateral balance |
| CG Z | -0.05 m | Vertical mass reference |
| Ixx | 18 kg·m² | Roll inertia |
| Iyy | 45 kg·m² | Pitch inertia |
| Izz | 55 kg·m² | Yaw inertia |
| Ixz | 0 kg·m² | Cross inertia |

## 2. Geometry

| Parameter | Current Value | Purpose |
|---|---:|---|
| Wing area | 1.0 m² | Lift and drag reference |
| Wingspan | 1.6 m | Roll/yaw moment reference |
| Mean aerodynamic chord | 0.625 m | Pitch moment reference |
| Horizontal tail area | 0.20 m² placeholder | Pitch stability |
| Horizontal tail arm | 1.0 m placeholder | Pitch moment arm |
| Vertical tail area | 0.15 m² placeholder | Yaw stability |
| Vertical tail arm | 1.0 m placeholder | Yaw moment arm |

## 3. Flight Envelope

| Parameter | Value |
|---|---:|
| Stall speed target | 40 m/s |
| Cruise speed | 69 m/s |
| Max speed current | 125 m/s |
| RATO target end speed | 180+ m/s |
| Cruise altitude | 5000 m |
| Loiter altitude | 1000 m |
| Debug cruise altitude | 20000 m |

## 4. Aerodynamic Assumptions

| Coefficient | Starting Value | Meaning |
|---|---:|---|
| CL0 | 0.2 | Lift at zero angle of attack |
| CLalpha | 5.0 / rad | Lift slope |
| CD0 | 0.04 | Base drag |
| Elevator drag factor | 0.08 | Drag due to elevator input |
| Cm0 | 0.0 | Base pitch moment |
| Cmalpha | -0.5 | Pitch static stability |
| Cmq | -15.0 | Pitch damping |
| Cm_deltae | 1.2 | Elevator pitch authority |
| Clp | -0.5 | Roll damping |
| Cl_deltaa | 0.2 | Aileron authority |
| Cnr | -0.15 | Yaw damping |
| Cn_deltar | -0.1 | Rudder authority |

## 5. Control Surface Inputs

| Parameter | Value |
|---|---:|
| Elevator command range | -1 to +1 |
| Aileron command range | -1 to +1 |
| Rudder command range | -1 to +1 |
| Initial elevator limit | ±20 deg |
| Initial aileron limit | ±20 deg |
| Initial rudder limit | ±20 deg |

## 6. Engine Inputs

| Parameter | Current / Required Value |
|---|---:|
| Engine type | Turbojet |
| Final number of engines | 2 |
| Current validated engine count | 1 |
| Initial total thrust placeholder | 800 N |
| Initial thrust per engine placeholder | 400 N |
| Fuel tank placeholder | 20 kg |
| TSFC | To be tuned |
| Engine spool time | To be added |
| Left engine position | x=-0.5, y=-0.2, z=0 |
| Right engine position | x=-0.5, y=0.2, z=0 |

## 7. RATO Inputs

| Parameter | Value |
|---|---:|
| RATO thrust | 5800 N |
| RATO burn duration | 3.0 s |
| RATO mass | 10 kg |
| RATO target speed | 180+ m/s |
| RATO target altitude | 140–200 m |
| RATO target ground distance | ~600 m |

## 8. Mission Profile Inputs

| Segment | Required Inputs |
|---|---|
| Launch | Latitude, longitude, altitude, heading |
| RATO | Thrust, burn time, ignition condition, cutoff condition |
| Ascend | Climb rate, target altitude |
| Cruise out | Speed, altitude, distance |
| Descent to loiter | Sink rate, descent angle, target altitude |
| Loiter hold | Radius, altitude, duration |
| Ascend back | Climb rate, target altitude |
| Cruise back | Speed, altitude, distance |
| Recovery descent | Descent rate, recovery gate |
| VTOL landing | Vertical transition and final landing logic |