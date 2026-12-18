#!/usr/bin/env bash
# Short GENGA timing tests on the GPU machine (inctgpuserv; see docs/GENGA.md).
# Run there:  bash bench_encounters.sh [setup]
# "setup" only writes the case folders (no GPU used). Without it the cases run,
# but only if no other compute process is on the (shared) GPU.
set -euo pipefail

SRC="${SRC:-$HOME/runs/GENGA_test_PSD2A_1Mjup_100kyr}"   # inputs from `genga_io.py prepare`
OUT="${OUT:-$HOME/runs/genga_bench}"
GENGA="${GENGA:-$HOME/genga/source/genga}"
STEPS=300
EVERY=100
LIMIT=600   # wall-clock cap per case, seconds

# name | extra param.dat lines (";" separated) | keep massive planetesimals?
CASES=(
    "baseline||yes"
    "no_mp||no"
    "n1_1|n1 = 1|yes"
    "n1_1_n2_01|n1 = 1;n2 = 0.1|yes"
)

setup_case() {
    local name=$1 extra=$2 mp=$3 dir="$OUT/$1"
    mkdir -p "$dir"
    sed -e "s/^Integration steps = .*/Integration steps = $STEPS/" \
        -e "s/^Energy output interval = .*/Energy output interval = $EVERY/" \
        -e "s/^Coordinates output interval = .*/Coordinates output interval = $EVERY/" \
        -e "s/^Output name = .*/Output name = $name/" "$SRC/param.dat" > "$dir/param.dat"
    if [[ -n $extra ]]; then tr ';' '\n' <<< "$extra" >> "$dir/param.dat"; fi
    if [[ $mp == yes ]]; then
        cp "$SRC/initial.dat" "$dir/initial.dat"
    else
        # keep the giant planet (m > 1e-5 Msun) and the massless test particles
        awk '$2 == 0 || $2 > 1e-5' "$SRC/initial.dat" > "$dir/initial.dat"
    fi
}

for case in "${CASES[@]}"; do
    IFS='|' read -r name extra mp <<< "$case"
    setup_case "$name" "$extra" "$mp"
done
if [[ ${1:-} == setup ]]; then
    echo "case folders written under $OUT"
    exit 0
fi

# notifications (notify.sh next to this script; silent if absent or unreachable)
notify() { if [[ -f "$(dirname "$0")/notify.sh" ]]; then bash "$(dirname "$0")/notify.sh" "$@" || true; fi; }
finish() {
    local rc=$? lines="" name
    for case in "${CASES[@]}"; do
        IFS='|' read -r name _ _ <<< "$case"
        lines+="$name: $(tail -n1 "$OUT/$name/time$name.dat" 2>/dev/null || echo 'no result') (step, s)"$'\n'
    done
    notify "GENGA benchmark ended (exit $rc)" "job ${SLURM_JOB_ID:-local}"$'\n'"$lines"
}
trap finish EXIT
notify "GENGA benchmark started" "job ${SLURM_JOB_ID:-local} on $(hostname)"

for case in "${CASES[@]}"; do
    IFS='|' read -r name _ _ <<< "$case"
    # on a shared machine without a scheduler, do not start next to someone else's job
    busy=""
    if [[ -z ${SLURM_JOB_ID:-} ]]; then busy=$(nvidia-smi --query-compute-apps=pid --format=csv,noheader); fi
    if [[ -n $busy ]]; then
        echo "GPU in use by another process (pid $busy); not starting $name" >&2
        exit 1
    fi
    cd "$OUT/$name"
    rm -f lock.dat
    echo "== $name"
    timeout "$LIMIT" "$GENGA" > genga_stdout.log 2>&1 || echo "exit status $? (124 = time cap)"
    echo "-- step, cumulative seconds";  cat "time$name.dat" 2>/dev/null || true
    echo "-- time, relative energy error"
    awk '{print $1, $NF}' "Energy$name.dat" 2>/dev/null || true
    echo "-- collision and ejection counts"
    wc -l "Collisions$name.dat" "Ejections$name.dat" 2>/dev/null || true
done
