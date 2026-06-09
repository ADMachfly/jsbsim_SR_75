# SR-75 Engine Setup Status

## Engine Data Provided

| Parameter | Value |
|---|---:|
| Pressure ratio | 3.8 |
| Mass flow | 0.67 kg/s |
| Full-load consumption | 1392 ml/min |
| Idle consumption | 200 ml/min |
| Engine weight | 4010 g |
| Diameter | 148.4 mm |
| Length | 390 mm |
| EGT | 480–750 °C |
| Idle RPM | 30000 rpm |
| Max RPM | 98000 rpm |
| Idle thrust | 14 N |
| Max thrust | 425 N |
| Exhaust gas velocity | 2122 km/h |
| Exhaust gas power output | 116.4 kW |
| SFC at max RPM | 0.157 kg/N/hr |

## JSBSim Conversion

| Parameter | JSBSim value |
|---|---:|
| Max thrust per engine | 95.55 lbf |
| Idle thrust per engine | 3.15 lbf |
| Idle thrust ratio | 0.033 |
| TSFC | approx 1.54 lb/lbf/hr |
| Idle N1/N2 | 30.6% |
| Max N1/N2 | 100% |

## Active Engine Setup

The SR-75 uses two turbojets:

| Engine | Location |
|---|---|
| Left engine | x=-0.5 m, y=-0.2 m, z=0.0 m |
| Right engine | x=-0.5 m, y=+0.2 m, z=0.0 m |

Current thrust direction:

| Axis | Value |
|---|---:|
| Pitch | 0° |
| Yaw | 0° |
| Roll | 0° |

## Mass Note

The current 80 kg aircraft mass is assumed to include the engines.

Do not add separate engine point masses unless the final mass budget excludes the engines.
