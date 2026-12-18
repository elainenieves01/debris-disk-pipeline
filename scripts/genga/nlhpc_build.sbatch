#!/usr/bin/env bash
# Build GENGA for the NLHPC V100 nodes (SM=70). Compiling needs no GPU, so this runs
# on a CPU partition and does not wait in the scarce GPU queue. Submit: sbatch nlhpc_build.sbatch
#SBATCH --job-name=genga_build
#SBATCH --partition=general
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=%x-%j.out
set -euo pipefail
module purge
module load GCC/12.3.0 CUDA/12.1.1
cd "$HOME/genga/source"
make SM=70 -j4
ls -l genga
