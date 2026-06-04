# SR-75 RATO Model Notes

The RATO booster should initially be modeled as an additional short-duration thrust source.

## Intended Behavior

1. Ignite at launch.
2. Apply high forward thrust for fixed burn time.
3. Accelerate aircraft rapidly.
4. Reach target altitude/speed envelope.
5. Cut off and eject booster.
6. Continue under turbojet propulsion.

## Initial Booster Logic

The first model can use:

```text
if time_since_launch < burn_duration:
    apply RATO thrust
else:
    RATO thrust = 0