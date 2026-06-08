# SR-75 Control Surface Configuration

## Physical Surfaces

The SR-75 JSBSim model currently defines 4 physical control surface outputs.

| Surface | JSBSim property |
|---|---|
| Left elevon | fcs/left-elevon-pos-norm |
| Right elevon | fcs/right-elevon-pos-norm |
| Left rudder | fcs/left-rudder-pos-norm |
| Right rudder | fcs/right-rudder-pos-norm |

## Mixer

Left elevon  = elevator + aileron  
Right elevon = elevator - aileron  
Left rudder  = rudder  
Right rudder = rudder  

## Assumed Geometry

| Surface | x | y | z | Area | Max deflection | Servo rate |
|---|---:|---:|---:|---:|---:|---:|
| Left elevon | 0.20 | -0.55 | 0.00 | 0.045 m² | ±25° | 120°/s |
| Right elevon | 0.20 | +0.55 | 0.00 | 0.045 m² | ±25° | 120°/s |
| Left rudder | -0.45 | -0.35 | 0.18 | 0.035 m² | ±25° | 100°/s |
| Right rudder | -0.45 | +0.35 | 0.18 | 0.035 m² | ±25° | 100°/s |

## Current Limitation

The surface geometry is documented but not yet used in variable aerodynamic force/moment calculations.

Current aerodynamic model is fixed/simple.

## Later Work

1. Add elevator/elevon effectiveness to pitch moment.
2. Add aileron/elevon effectiveness to roll moment.
3. Add rudder effectiveness to yaw moment.
4. Add servo rate limiting.
5. Validate signs using manual control commands.
6. Connect to ArduPilot servo outputs.
