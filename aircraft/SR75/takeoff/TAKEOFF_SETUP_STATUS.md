# SR-75 Takeoff Setup Status

## Purpose

This folder contains all files related to SR-75 RATO-assisted rail takeoff validation.

## Active Takeoff Configuration

- Launch type: RATO-assisted rail launch
- Rail angle: 10 deg
- Rail length: 3 m
- Rail height: 1 m
- Launch altitude: 240.2 m AMSL
- Takeoff init altitude: 241.2 m AMSL
- Initial heading: 315 deg
- Initial pitch: 10 deg
- Initial flight-path angle: 10 deg
- RATO thrust: 5.8 kN = 1303.9 lbf
- RATO burn: 0.2 s to 3.2 s
- RATO separation flag: active after 3.4 s
- Max acceleration target: <= 6 g

## Aerodynamic Values Applied

- CL0 = 0.02
- CL-alpha = 2.308 per rad
- CD0 = 0.008
- Induced drag factor K = 0.145
- Oswald efficiency = 0.75, documented
- Cm0 = 0.0251
- Cm-alpha = -1.764, stable sign convention
- Cm-q = -10.0, normalized as q*c/(2V)
- Cm-elevator = -1.15, using current pitch sign convention
- Cl-p = -0.5, normalized as p*b/(2V)
- Cn-r = -0.15, normalized as r*b/(2V)

## Files

- takeoff_rail_init.xml: rail-aligned takeoff initial condition
- apply_takeoff_aero.py: applies takeoff aerodynamic values to SR75.xml
- check_takeoff.py: reads SR75_debug.csv and prints takeoff validation results
- run_takeoff.sh: runs JSBSim takeoff test and saves latest log
- logs/: takeoff output CSV logs

## Remaining Work

- Confirm CLmax
- Confirm positive and negative stall angles
- Confirm Cl-aileron
- Confirm Cn-rudder
- Confirm beta/yaw stability derivative
- Confirm side-force derivative
- Add real rail constraint
- Add dynamic RATO mass burn
- Add booster mass removal after separation
- Tune turbojet climb takeover after RATO burnout
