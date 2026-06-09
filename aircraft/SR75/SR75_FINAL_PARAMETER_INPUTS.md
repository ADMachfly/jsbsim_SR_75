# SR-75 Final Parameter Inputs — Current Provided Values

## Aircraft Physical Parameters

| Parameter | Value |
|---|---:|
| Aircraft mass without RATO | 80 kg |
| RATO mass | 10 kg |
| Total mass with RATO | 90 kg |
| Fuel volume | 35 L |
| Fuel mass | Included in 80 kg |
| Engine mass | Included in 80 kg |
| CG x/y/z | -0.15, 0.0, -0.05 m |
| Ixx | 19.0 kg·m² |
| Iyy | 34.14 kg·m² |
| Izz | 33.7 kg·m² |
| Wing area | 1.35 m² |
| Wingspan | 1.6 m |
| Mean chord | 0.625 m |
| Aircraft length | ~1.53 m |
| Aero reference point | 0,0,0 currently / needs confirmation |

## Aerodynamic Parameters for Later Variable Aero

| Parameter | Value |
|---|---:|
| CL0 | 0.02 |
| CL-alpha | 2.308 |
| CD0 | 0.008 |
| Induced drag factor | 0.145 |
| Oswald efficiency | 0.75 |
| Cm0 | 0.0251 |
| Cm-alpha | 1.764 |
| Cm-q | 10.0 |
| Cm-elevator | 1.15 |
| Cl-p | 0.5 |
| Cn-r | -0.15 |

Pending aero inputs:

- CLmax
- Alpha stall positive
- Alpha stall negative
- Cl-aileron
- Cn-rudder
- Beta/yaw stability derivative
- Side-force derivative

## RATO Parameters

| Parameter | Value |
|---|---:|
| RATO thrust | 5.8 kN |
| RATO thrust | 5800 N |
| RATO thrust | 1303.9 lbf |
| Burn time | 3 sec |
| Booster total mass | 10 kg |
| Propellant mass | 9 kg |
| Dry mass | 1 kg |
| Booster location x/y/z | -0.6, 0.0, -0.10 m |
| Booster direction pitch/yaw/roll | 0, 0, 0 deg |
| Launch rail angle | 10 deg |
| Launch rail length | 3 m |
| Rail height above ground | 1 m |
| Ignition trigger | 0.2 sec assumed |
| Cutoff trigger | 3.2 sec assumed |
| Separation trigger | As per profile |
| Max acceleration limit | 6 g |
| Separation distance | max 2 km |

## Mass Modelling Note

The 80 kg aircraft mass already includes:

- fuel
- engines
- base airframe

Therefore, JSBSim fuel tank mass is currently set to 0 kg to avoid double-counting fuel.

The only additional mass currently added is:

- RATO_BOOSTER_ATTACHED = 10 kg
