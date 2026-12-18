#!/usr/bin/env bash
# GENGA encounter-setting benchmark on one NLHPC V100 (see bench_encounters.sh).
# Needs ~/genga/source/genga (nlhpc_build.sbatch) and inputs in $SRC.
#SBATCH --job-name=genga_bench
#SBATCH --partition=v100
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=8G
#SBATCH --time=01:15:00
#SBATCH --output=%x-%j.out
set -uo pipefail
module purge
module load GCC/12.3.0 CUDA/12.1.1
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
export SRC="$HOME/genga_runs/GENGA_test_PSD2A_1Mjup_100kyr" OUT="$HOME/genga_runs/genga_bench"
bash "$HOME/genga_jobs/bench_encounters.sh"
