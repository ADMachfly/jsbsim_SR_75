# SR-75 BODY-Axis RATO Status

## Status

BODY-axis RATO force implementation is now active and validated for JSBSim loading and execution.

## Implemented

- RATO force moved away from wind/drag-axis force.
- RATO force is now applied through `external_reactions/rato_boost/magnitude`.
- Force frame: BODY.
- RATO thrust magnitude: 1303.9 lbf, equivalent to 5.8 kN.
- Burn schedule:
  - 0.0 to 0.199 sec: 0 lbf
  - 0.2 to 3.2 sec: 1303.9 lbf
  - after 3.201 sec: 0 lbf
- Old drag-axis RATO force is disabled.
- RATO separation flag remains time-based and becomes active after 3.4 sec.

## Current Validation Result

The BODY-axis RATO force remains constant at 1303.9 lbf during burn and drops to 0 after cutoff. JSBSim reaches 3.6 sec without floating point exception.

## Remaining Work

- Tune launch attitude / aero behavior.
- Validate target release speed.
- Validate target release pitch angle.
- Validate target release flight path angle.
- Add proper rail constraint or launcher release model.
- Add dynamic booster mass burn and separation.
