#!/bin/bash
# Run the stirring-level analysis on every finished 20 Myr archive on barbieri, N at a time.
# Usage:  ./run_all_20Myr_barbieri.sh [N]      (default N=6 parallel runs; each uses one core)
# Reads the .bin files only. Results go to StirringLevelsCode/outputs_particles/ (plot + 2 CSVs per run, named
# with the run name) and per-run logs to outputs_particles/logs/. Finished runs are skipped, so it can be re-run.
# PSD2C_500Mearth is skipped by name until its 20 Myr run has finished.
cd "$(dirname "$0")" || exit 1
N=${1:-6}
export PY=/hadoop_data/home/elaine.nieves/miniconda3/envs/debris_pipeline/bin/python
export OUTS=/hadoop_data/home/elaine.nieves/debris-disk-pipeline/outputs
export MPLBACKEND=Agg
mkdir -p outputs_particles/logs outputs_particles/data outputs_particles/images

one() {
  run=$1
  [ -f "outputs_particles/data/stirringCodeOutcomes_${run}.csv" ] && { echo "$(date '+%H:%M') SKIP (done): $run"; return; }
  echo "$(date '+%H:%M') START $run"
  "$PY" -u getDebrisStirringLevelInReboundSim_rb5_particles.py "$OUTS/$run/$run.bin" > "outputs_particles/logs/${run}.log" 2>&1
  echo "$(date '+%H:%M') END   $run (exit $?)"
}
export -f one

ls "$OUTS" | grep -E '^SS_800MP_1000TP_10Myr_PSD2[ABC]_.*_lorentzian$' | grep -v 'PSD2C_500Mearth' \
  | xargs -P "$N" -I{} bash -c 'one {}'
echo "ALL DONE $(date)"
