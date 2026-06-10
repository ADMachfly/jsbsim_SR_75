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

---

## Control Surface Parameters Based on Visual Reference

The uploaded SR-75 top/side visual reference is used for the current control surface layout.

| Surface | x | y | z | Area | Max deflection | Servo rate |
|---|---:|---:|---:|---:|---:|---:|
| Left elevon | -0.55 m | -0.55 m | 0.00 m | 0.055 m² | ±25° | 120°/s |
| Right elevon | -0.55 m | +0.55 m | 0.00 m | 0.055 m² | ±25° | 120°/s |
| Left rudder | -0.62 m | -0.32 m | +0.18 m | 0.035 m² | ±25° | 100°/s |
| Right rudder | -0.62 m | +0.32 m | +0.18 m | 0.035 m² | ±25° | 100°/s |

Control mixer:

Left elevon  = elevator + aileron  
Right elevon = elevator - aileron  
Left rudder  = rudder  
Right rudder = rudder  

Current deflection output convention:

- normalized command ±1 equals ±25 degrees
- fcs/left-elevon-pos-deg
- fcs/right-elevon-pos-deg
- fcs/left-rudder-pos-deg
- fcs/right-rudder-pos-deg

## Final RATO / Launcher Parameters

| Section | Parameter | Final Value |
|---|---|---|
| Launcher | Launch rail angle | 10 deg |
| Launcher | Launch rail length | 3 m |
| Launcher | Rail height above ground | 1 m |
| Initial condition | Launch latitude / longitude | Current values used |
| Initial condition | Launch altitude | 240.2 m |
| Initial condition | Initial heading | 315 deg assumed |
| Validation | Target release speed | Needed, temporarily assume 180-195 m/s |
| Validation | Target release altitude | Needed, temporarily assume 50-150 m AGL |
| Validation | Target release pitch angle | Needed, temporarily assume 10-15 deg |
| Validation | Target release flight path angle | Needed, temporarily assume 8-12 deg |
| Validation | Max acceleration / g limit | 6 g |
| Separation | Separation distance | Max up to 2 km |
| Separation | Separation trigger | As per profile; current temporary schedule 3.4 sec |
| Mass | Booster total mass | 10 kg |
| Mass | Propellant mass | 9 kg |
| Time | Burn time | 3 sec |

## Important Validation Note

RATO thrust is 5.8 kN and total launch mass is 90 kg. The ideal static acceleration is approximately 6.57 g before drag and gravity projection. Therefore the 6 g limit must be checked during simulation using logged acceleration. The thrust value will not be changed unless validation shows it is necessary.

