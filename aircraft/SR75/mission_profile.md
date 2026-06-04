# SR-75 Concept Mission Profile

This document describes the SR-75 concept mission profile based on the altitude-versus-distance mission diagram.

## Mission Segments

| Phase | Segment | Approx Altitude | Purpose |
|---|---|---:|---|
| 1 | Launch + RATO | 0 km | Rocket-assisted launch and initial acceleration |
| 2 | Ascend | 0 to 5 km | Climb to cruise altitude |
| 3 | Cruise Out | 5 km | Outbound cruise phase |
| 4 | Descent to Loiter | 5 km to 1 km | Descend toward mission area |
| 5 | Loiter Hold | 1 km | Hold / surveillance / mission phase |
| 6 | Ascend Back | 1 km to 5 km | Climb back to return cruise altitude |
| 7 | Cruise Back | 5 km | Return cruise phase |
| 8 | Recovery Descent | 5 km to 1 km | Descend toward recovery zone |
| 9 | VTOL / Vertical Landing | 1 km to 0 km | Final recovery and landing phase |

## Software Responsibility Split

| Layer | Responsibility |
|---|---|
| JSBSim | Aircraft physics, aerodynamics, mass, engine, control response |
| ArduPilot | Mission logic, navigation, mode control, TECS, RATO/VLAND logic |
| Mission Planner | Mission upload, monitoring, parameter tuning |
| MAVExplorer / Python | Log analysis and performance validation |

## Important Note

JSBSim does not decide when to ascend, descend, loiter, or land. Those decisions will be implemented in ArduPilot mission logic and flight modes. JSBSim only calculates how the aircraft physically responds to control and thrust inputs.
