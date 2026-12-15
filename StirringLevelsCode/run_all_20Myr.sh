#!/bin/bash
# Run the stirring-level analysis on every 20 Myr archive on the external drive.
# Reads the .bin files only; all results go to StirringLevelsCode/outputs/ (plot + 2 CSVs per run,
# named with the run name) and a per-run log to outputs/logs/. Finished runs are skipped, so this
# can be re-run safely (e.g. after PSD2C_500Mearth is copied to the drive).
cd "$(dirname "$0")" || exit 1
PY=/Users/elainenieves/opt/anaconda3/envs/debris_pipeline/bin/python
ARCH=/Volumes/DebrisDiskDrive/archive_20Myr
mkdir -p outputs/logs outputs/data outputs/images
export MPLBACKEND=Agg

for dir in "$ARCH"/SS_800MP_1000TP_10Myr_*_lorentzian; do
  run=$(basename "$dir")
  bin="$dir/$run.bin"
  total="outputs/data/stirringCodeOutcomes_${run}.csv"
  [ -f "$bin" ] || { echo "$(date '+%H:%M') SKIP (no .bin): $run"; continue; }
  [ -f "$total" ] && { echo "$(date '+%H:%M') SKIP (done): $run"; continue; }
  echo "$(date '+%H:%M') START $run"
  "$PY" -u getDebrisStirringLevelInReboundSim_rb5.py "$bin" > "outputs/logs/${run}.log" 2>&1
  rc=$?
  echo "$(date '+%H:%M') END   $run (exit $rc)"
  [ -d "$ARCH" ] || { echo "DRIVE GONE - stopping"; exit 2; }
done
echo "ALL DONE $(date)"
