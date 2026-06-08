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
