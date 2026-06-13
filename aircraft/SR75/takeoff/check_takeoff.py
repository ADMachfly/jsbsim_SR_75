import csv
from pathlib import Path

path = Path("SR75_debug.csv")
rows = []

with path.open() as f:
    reader = csv.reader(f)
    for row in reader:
        if not row or row[0].startswith("#"):
            continue
        try:
            rows.append([float(x) for x in row])
        except ValueError:
            continue

if not rows:
    raise SystemExit("No numeric rows found in SR75_debug.csv")

# CSV column map:
# 0  JSBSim internal time
# 1  simulation/sim-time-sec
# 2  position/h-sl-ft
# 3  position/h-agl-ft
# 4  velocities/vt-fps
# 5  velocities/u-fps
# 6  velocities/w-fps
# 7  velocities/v-down-fps
# 8  attitude/phi-deg
# 9  attitude/theta-deg
# 10 attitude/psi-deg
# 11 aero/alpha-deg
# 12 aero/beta-deg
# 13 aero/qbar-psf
# 14 p-aero-rad_sec
# 15 q-aero-rad_sec
# 16 r-aero-rad_sec
# 17 throttle-cmd-norm
# 18 elevator-pos-norm
# 19 left-elevon-pos-norm
# 20 right-elevon-pos-norm
# 21 left-rudder-pos-norm
# 22 right-rudder-pos-norm
# 23 left-elevon-pos-deg
# 24 right-elevon-pos-deg
# 25 left-rudder-pos-deg
# 26 right-rudder-pos-deg
# 27 side_force
# 28 lift_force
# 29 drag_force
# 30 rato_enable_schedule
# 31 rato_separated_schedule
# 32 rato_thrust_lbf
# 33 rato_pitch_moment_lbf_ft
# 34 external/body RATO force magnitude

def nearest(t):
    return min(rows, key=lambda r: abs(r[1] - t))

def get(r, idx, default=0.0):
    return r[idx] if len(r) > idx else default

print("\nSR-75 TAKEOFF VALIDATION — corrected column mapping")
print("=" * 60)

for t in [0.0, 0.2, 1.0, 2.0, 3.2, 3.4, 5.0, 10.0]:
    r = nearest(t)

    sim_t = get(r, 1)
    alt_asl_m = get(r, 2) * 0.3048
    alt_agl_m = get(r, 3) * 0.3048
    vt_mps = get(r, 4) * 0.3048
    u_mps = get(r, 5) * 0.3048
    w_mps = get(r, 6) * 0.3048
    theta = get(r, 9)
    alpha = get(r, 11)
    qbar = get(r, 13)
    rato_on = get(r, 30)
    separated = get(r, 31)
    old_drag_rato = get(r, 32)
    body_force = r[-1]

    print(f"\nTime {sim_t:.2f} s")
    print(f"  Altitude ASL : {alt_asl_m:.2f} m")
    print(f"  Altitude AGL : {alt_agl_m:.2f} m")
    print(f"  Speed vt     : {vt_mps:.2f} m/s")
    print(f"  Body u       : {u_mps:.2f} m/s")
    print(f"  Body w       : {w_mps:.2f} m/s")
    print(f"  Pitch theta  : {theta:.2f} deg")
    print(f"  Alpha        : {alpha:.2f} deg")
    print(f"  qbar         : {qbar:.2f} psf")
    print(f"  RATO on      : {rato_on}")
    print(f"  Separated    : {separated}")
    print(f"  Old drag RATO: {old_drag_rato:.2f} lbf")
    print(f"  Body RATO    : {body_force:.2f} lbf")

max_speed = max(rows, key=lambda r: get(r, 4))
release = nearest(3.2)

print("\nMaximum speed:")
print(f"  Time         : {get(max_speed, 1):.2f} s")
print(f"  Speed        : {get(max_speed, 4) * 0.3048:.2f} m/s")

print("\nEnd-of-boost release estimate:")
print(f"  Time         : {get(release, 1):.2f} s")
print(f"  Speed        : {get(release, 4) * 0.3048:.2f} m/s")
print(f"  Altitude ASL : {get(release, 2) * 0.3048:.2f} m")
print(f"  Altitude AGL : {get(release, 3) * 0.3048:.2f} m")
print(f"  Pitch        : {get(release, 9):.2f} deg")
print(f"  Alpha        : {get(release, 11):.2f} deg")
print(f"  qbar         : {get(release, 13):.2f} psf")
print(f"  Body RATO    : {release[-1]:.2f} lbf")

print("\nApprox acceleration check from vt:")
for t1, t2 in [(0.2, 1.0), (1.0, 2.0), (2.0, 3.2), (3.2, 5.0), (5.0, 10.0)]:
    a = nearest(t1)
    b = nearest(t2)
    dv = (get(b, 4) - get(a, 4)) * 0.3048
    dt = get(b, 1) - get(a, 1)
    acc = dv / dt if dt else 0.0
    print(f"  {t1:.1f}-{t2:.1f} s : {acc:.2f} m/s² = {acc/9.81:.2f} g")

print("\nTargets:")
print("  RATO force        : 1303.9 lbf / 5.8 kN")
print("  Burn window       : 0.2 to 3.2 s")
print("  Separation flag   : active after 3.4 s")
print("  Max acceleration  : <= 6 g desired")
print("  First release speed check: 70-100 m/s region, then tune")
