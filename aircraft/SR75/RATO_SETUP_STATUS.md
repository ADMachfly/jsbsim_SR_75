# SR-75 RATO Setup Status

## Current JSBSim RATO Status

RATO Phase 2 is complete.

The model now includes a RATO-only internal timing schedule:

| Event | Time |
|---|---:|
| RATO OFF before ignition | 0.0–0.199 sec |
| RATO ignition | 0.2 sec |
| RATO burn active | 0.2–3.2 sec |
| RATO cutoff | after 3.2 sec |
| Separation flag | 3.4 sec onward |

## RATO Thrust

| Parameter | Value |
|---|---:|
| RATO thrust | 3.5 kN |
| RATO thrust | 3500 N |
| RATO thrust | 786.8 lbf |

Current JSBSim implementation uses negative drag-axis force as a forward thrust approximation:

- aero/sr75/rato_enable_schedule
- aero/sr75/rato_separated_schedule
- aero/sr75/rato_thrust_lbf

## Current Debug Output

The CSV output logs:

- aero/sr75/rato_enable_schedule
- aero/sr75/rato_separated_schedule
- aero/sr75/rato_thrust_lbf

Expected result:

| Time | Enable | Separated | Thrust |
|---:|---:|---:|---:|
| 0.0 sec | 0 | 0 | 0 |
| 0.2 sec | 1 | 0 | -786.8 lbf |
| 3.2 sec | 1 | 0 | -786.8 lbf |
| 3.3 sec | 0 | 0 | 0 |
| 3.4 sec | 0 | 1 | 0 |

## Assumed Booster Mass

| Parameter | Value |
|---|---:|
| Booster total mass | 10 kg |
| Propellant mass | 8 kg |
| Dry mass | 2 kg |
| Booster mount x | -0.6 m |
| Booster mount y | 0.0 m |
| Booster mount z | -0.10 m |

## Current Limitation

The booster mass is documented but not yet dynamically removed from the mass model.

Current completed behavior:

- RATO thrust ON/OFF works.
- RATO separation flag works.
- RATO force is applied during burn.

Pending physical behavior:

- Booster mass attached before separation.
- Propellant burn mass reduction.
- Booster dry mass removal after separation.
- CG and inertia update after separation.
- Proper force application at booster mount point instead of simple negative drag-axis force.

## Later ArduPilot Role

ArduPilot should eventually decide:

- when to ignite RATO
- when to cut off RATO
- when to command separation
- whether separation is based on time, speed, altitude, or 3 km distance

JSBSim should physically respond by:

- applying RATO thrust
- removing RATO thrust
- applying booster mass/CG/inertia effects
- removing booster mass after separation

---

## Phase 3 Update — Static Booster Mass Placeholder

A static RATO booster point mass has been added to SR75.xml.

| Parameter | Value |
|---|---:|
| Booster mass | 10 kg |
| Propellant mass assumption | 8 kg |
| Dry mass assumption | 2 kg |
| Booster x | -0.6 m |
| Booster y | 0.0 m |
| Booster z | -0.10 m |

Current implementation:

- Booster mass is attached as a static point mass.
- RATO thrust timing remains active from 0.2 sec to 3.2 sec.
- Separation flag activates after 3.4 sec.
- Booster mass is not dynamically removed yet.

Pending later:

- Propellant burn mass reduction.
- Dry booster mass removal after separation.
- CG/inertia update after separation.
- Proper mounted RATO force instead of negative drag-axis approximation.

---

## Phase 4 Update — Mounted RATO Force Approximation

A RATO pitch moment approximation has been added.

Current force model:

- RATO forward thrust is still applied as negative DRAG-axis force.
- Additional pitch moment approximates the RATO mount offset from CG.

Assumed values:

| Parameter | Value |
|---|---:|
| RATO thrust | 786.8 lbf |
| RATO mount z | -0.10 m |
| CG z | -0.05 m |
| Approx z offset | -0.05 m / -0.164 ft |
| Approx pitch moment | 130 ft-lbf |

New debug output:

- aero/sr75/rato_pitch_moment_lbf_ft

Current limitation:

- This is not yet a fully mounted external-force model.
- Sign must be validated with exact CAD and JSBSim moment convention.
- Proper mounted force should later replace the current negative-drag + pitch-moment approximation.

---

## Pending Dynamic Mass Removal

Current state:

- Static booster mass is included as RATO_BOOSTER_ATTACHED.
- RATO separation flag activates after 3.4 sec.
- Booster mass is not yet dynamically removed.

Reason:

- The current pointmass method is static.
- Dynamic mass removal must be implemented carefully to avoid invalid mass/inertia states.

Planned future behavior:

Before separation:

- SR-75 mass + fuel + RATO booster mass

After separation:

- SR-75 mass + fuel
- RATO booster dry mass removed
- CG and inertia updated

Planned approaches:

1. Use a proper separable mass method if supported cleanly.
2. Use a fuel/tank-style workaround for propellant burn.
3. Let ArduPilot command separation later, while JSBSim applies mass/CG update.

---

## Updated RATO Parameters From Provided Inputs

| Parameter | Value |
|---|---:|
| RATO thrust | 5.8 kN |
| RATO thrust | 5800 N |
| RATO thrust | 1303.9 lbf |
| Burn time | 3 sec |
| Booster total mass | 10 kg |
| Propellant mass | 9 kg |
| Dry mass assumption | 1 kg |
| Launch rail angle | 10° |
| Launch rail length | 3 m |
| Rail height above ground | 1 m |
| Max acceleration target | 6 g |
| Separation distance limit | max up to 2 km |

## Current JSBSim Implementation

Implemented:

- RATO thrust force = -1303.9 lbf during burn
- RATO pitch moment approximation = 214 ft-lbf during burn
- RATO enable schedule active from 0.2 sec to 3.2 sec
- RATO separation flag active after 3.4 sec
- Static booster point mass = 10 kg

Pending for final system integration:

- dynamic propellant burn mass reduction
- dry booster mass removal after separation
- distance-based separation up to 2 km
- ArduPilot-controlled ignition, cutoff, and separation
