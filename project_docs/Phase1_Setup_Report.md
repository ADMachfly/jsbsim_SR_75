# JSBSim Phase 1 Setup Report

## Development Environment

- Windows
- VS Code
- Git
- CMake
- Visual Studio C++ Build Tools

## Repository

Fork:
https://github.com/saipoojith-creator/jsbsim

Local Path:
C:\Users\hp\jsbsim

## Build Verification

Successfully built JSBSim using:

cmake ..
cmake --build . --config Release

Generated:

build/src/Release/JSBSim.exe

## Aircraft Modification

Modified:

aircraft/c172x/c172x.xml

Changed:

wingarea = 174.0 ft²

to

wingarea = 180 ft²

## Remaining Tasks

- Verify JSBSim runtime
- Verify ArduPilot SITL
- Verify Mission Planner
- Verify Gazebo