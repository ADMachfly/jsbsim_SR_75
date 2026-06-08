# SR-75 RATO Logic Plan

## Current Status

RATO file exists:

aircraft/SR75/Engines/rato_3p5kn.xml

RATO thrust:

3.5 kN = 3500 N = 786.8 lbf

RATO is currently inactive/commented in SR75.xml.

## Assumed RATO Timeline

| Event | Time |
|---|---:|
| Ignition | 0.2 sec |
| Full burn starts | 0.2 sec |
| Cutoff | 3.2 sec |
| Separation | 3.4 sec |

## Assumed RATO Mass

| Item | Mass |
|---|---:|
| Booster total mass | 10 kg |
| Propellant mass | 8 kg |
| Dry mass | 2 kg |

## Assumed RATO Mount

| Axis | Value |
|---|---:|
| x | -0.6 m |
| y | 0.0 m |
| z | -0.10 m |

## Required Implementation Later

1. Add RATO as third engine or external force.
2. Add independent RATO throttle/control property.
3. Activate RATO from t=0.2 sec to t=3.2 sec.
4. Remove thrust after cutoff.
5. Remove propellant/booster mass after separation.
6. Validate acceleration and pitch behavior.
7. Add RATO launch script.
8. Later connect RATO ignition to ArduPilot/Mission logic.

## Do Not Do Yet

Do not enable RATO continuously in SR75.xml.

Continuous 3.5 kN thrust without cutoff will produce unrealistic acceleration.
