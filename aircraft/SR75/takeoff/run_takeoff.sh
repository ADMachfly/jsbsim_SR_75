#!/usr/bin/env bash
set -e

cd /mnt/c/Users/hp/jsbsim

rm -f SR75_debug.csv

./build/src/JSBSim --aircraft=SR75 --initfile=takeoff/takeoff_rail_init --end=10

python3 aircraft/SR75/takeoff/check_takeoff.py

mkdir -p aircraft/SR75/takeoff/logs
cp SR75_debug.csv aircraft/SR75/takeoff/logs/SR75_takeoff_latest.csv

echo
echo "Saved log to aircraft/SR75/takeoff/logs/SR75_takeoff_latest.csv"
