#!/usr/bin/env bash
# Build GENGA for the NLHPC V100 nodes (SM=70). Submit: sbatch nlhpc_build.sbatch
#SBATCH --job-name=genga_build
#SBATCH --partition=v100
#SBATCH --gres=gpu:1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --mem=8G
#SBATCH --time=00:30:00
#SBATCH --output=%x-%j.out
set -euo pipefail
module purge
module load GCC/12.3.0 CUDA/12.1.1
cd "$HOME/genga/source"
nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
make SM=70 -j4
ls -l genga
