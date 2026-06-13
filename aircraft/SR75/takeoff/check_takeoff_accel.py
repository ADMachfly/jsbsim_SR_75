import csv
from pathlib import Path

rows = []
with Path("SR75_debug.csv").open() as f:
    reader = csv.reader(f)
    for row in reader:
        try:
            rows.append([float(x) for x in row])
        except Exception:
            pass

# Column map:
# 1 = sim time
# 4 = vt-fps
# 9 = theta-deg
# 11 = alpha-deg
# -1 = body RATO force

accels = []
for a, b in zip(rows, rows[1:]):
    t1, t2 = a[1], b[1]
    if t2 <= t1:
        continue
    v1 = a[4] * 0.3048
    v2 = b[4] * 0.3048
    acc = (v2 - v1) / (t2 - t1)
    accels.append((t2, acc, acc / 9.81, b[4] * 0.3048, b[9], b[11], b[-1]))

peak = max(accels, key=lambda x: x[1])
print("\nDetailed acceleration check from 10 Hz CSV")
print("=" * 55)
print(f"Peak time        : {peak[0]:.2f} s")
print(f"Peak acceleration: {peak[1]:.2f} m/s² = {peak[2]:.2f} g")
print(f"Speed at peak    : {peak[3]:.2f} m/s")
print(f"Pitch at peak    : {peak[4]:.2f} deg")
print(f"Alpha at peak    : {peak[5]:.2f} deg")
print(f"RATO force       : {peak[6]:.2f} lbf")

print("\nSamples above 6g:")
count = 0
for t, acc, g, v, theta, alpha, force in accels:
    if g > 6.0:
        print(f"  t={t:.2f}s  acc={g:.2f}g  speed={v:.2f}m/s  theta={theta:.2f}deg  alpha={alpha:.2f}deg  RATO={force:.1f}lbf")
        count += 1
print(f"\nTotal samples above 6g: {count}")
