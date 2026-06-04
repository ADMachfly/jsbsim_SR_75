# SR-75 JSBSim 6-DOF Aircraft Model

This folder contains the baseline JSBSim aircraft model for the SR-75 turbojet-powered UAV concept.

## Purpose

The SR-75 JSBSim model represents the aircraft physics layer of the development stack. It defines the physical aircraft behavior such as mass, CG, inertia, geometry, aerodynamics, control surfaces, landing gear contact, fuel tank, and propulsion.

This model does not contain mission decision logic such as when to ascend, descend, loiter, or land. That logic will be handled later by ArduPilot SITL and Mission Planner.

## Current Status

The current model includes:

- Basic 6-DOF aircraft configuration
- Mass, CG, and inertia assumptions
- Wing geometry
- Ground reaction model
- Basic flight control channels
- First-order aerodynamic assumptions
- Fuel tank
- One validated turbine/direct propulsion path
- Cruise initialization file

## Validated Test

The model has been tested in standalone JSBSim using:

```bash
./build/src/JSBSim --aircraft=SR75 --initfile=cruise_init --end=60