# GENGA support

Status: **step 1 (inputs out, archive back) written and unit-tested. GENGA built and
smoke-tested on the GPU machine (see "GPU machine"). A first run of our own inputs was
accepted but slow (see "Speed so far"); `convert` is not yet tested on real GENGA output.**

## Folder layout

GPU (GENGA) work is kept apart from the REBOUND/CPU runs: configs in `config/genga/`,
outputs in `outputs/genga/<name>/`. CPU configs stay in `config/`, outputs in `outputs/<name>/`.

## Workflow

```bash
# 1. Same initial conditions as the REBOUND run (same seed), exported for GENGA
python src/genga/genga_io.py prepare config/genga/<cfg>.yaml     # -> outputs/genga/<name>/
# 2. On the GPU machine (cd into that folder, GENGA built there):  ./genga
# 3. Back on the pipeline machine: GENGA Out files -> REBOUND archive
python src/genga/genga_io.py convert outputs/genga/<name>/
# 4. Existing tools work on the result: summary_figures, report, apply_rayleigh_cut, ...
```

`prepare` writes `initial.dat`, `param.dat`, `id_map.csv` (GENGA index -> `GP`/`MP_n`/`TP_n`
name; GENGA has no name column) and `initial_rebound.bin` (the exact REBOUND ICs).
Diagnostic figures from the IC build go to `<out>/ic_diagnostics/`, never into the
REBOUND run's own `outputs/<name>/`.

Needs `integration.dt_yr` set, and `maxtime` / `time_step` must be multiples of it.
Optional config block:

```yaml
genga:
  order: 2                  # 2, 4 or 6
  particle_radius_au: 1e-10 # tiny: the REBOUND runs have no collisions
  inner_truncation_au: 1.0
```

## Units (verified in tests)

GENGA is G=1, AU, Msun, time unit day' = day/k (k = 0.01720209895). REBOUND's
`yr/AU/Msun` G comes from SI constants and is **not** 4π² (1 AU circular P =
1.0000189 yr), so everything converts through `sqrt(G_reb)`:
`v_genga = v_reb / sqrt(G)`, `dt_days = dt_yr * sqrt(G) / k`.

## Mapping choices and what is NOT yet verified (check on the GPU machine)

| Item | What we do | To verify |
|---|---|---|
| Test particles | `Use Test Particles = 1`, `Particle Minimum Mass` = half the smallest MP mass (matches REBOUND `N_active`) | TPs feel GP+MPs, don't act on anything |
| Collisions | no documented off switch; every body gets r = 1e-10 AU so merging is effectively impossible | zero entries in `Collisions<name>.dat` |
| Output time column | **verified**: Julian years (365.25 d); converter uses it | done (smoke test: 2000×6 d → t = 32.8542) |
| Escapes | `Outer truncation radius = exit_max_distance`; GENGA does not drop e>1 bodies, `convert` does (as the pipeline does); `--keep-unbound` disables | `Ejections<name>.dat` |
| Inner truncation | 1 AU (GENGA default 0.2) | n/a for disks at ≥ 70 AU |
| Output volume | text, one file per output (10 000 files × 1801 lines for the 10 Myr runs) | consider `Use output binary files = 1` + reader |
| Resume | not wired in: GENGA has its own `Restart timestep` (-1 = last output) replacing `dump_data.json` | |
| Energy output | `Energy output interval` = coordinate interval | |

## Known REBOUND 5.0.0 quirk

Particle names are C pointers; an archive read back *in the process that wrote it* can
show wrong names (~1 in 60 in tests). Read archives in a fresh process (all pipeline
tools do; tests/test_genga_io.py does too). See `src/utilities/archive_names.py`.

## Next steps

1. Time the short cases in `scripts/genga/bench_encounters.sh` to decide whether GENGA is
   worth using for dense-ring runs; resolve the table above.
2. Full 10 Myr run vs the existing Mercurius result: compare rms e/i, a–e, survivors.
3. Native GENGA reader (no REBOUND archive) + figures, so the two post-processing paths
   can be diffed for information lost in conversion.
4. Launch/fetch integration (`compute.remotes` entry for the GPU host).

## GPU machine (inctgpuserv, elaine@10.16.39.89)

RTX 5080 (SM 12.0), CUDA 13.4 at /usr/local/cuda (not on PATH), gcc 15.2, no Slurm, no conda.
Source: `~/genga` (git clone of https://bitbucket.org/sigrimm/genga, commit feb7871).

```bash
export PATH=/usr/local/cuda/bin:$PATH
cd ~/genga/source && make SM=120
```

One local patch was needed: CUDA 13 removed `clockRate`, `memoryClockRate` and
`deviceOverlap` from `cudaDeviceProp`; `Host2.cu` now reads them with
`cudaDeviceGetAttribute` (diagnostic line in master.out only). `git -C ~/genga diff` shows it.
Smoke test (`~/genga_smoke`, bundled 2048-body example, 2000 steps): 2.7 s, relative
energy error a few 1e-11.

The GPU is shared (no scheduler): check `nvidia-smi` before starting a run.

### Speed so far

PSD2A 1 Mjup ring (801 massive + 1000 test particles, dt = 1 yr), one run, stopped by hand:

- first 1000 steps: 637 s (0.64 s/step), relative energy error 1.3e-6, no collisions or ejections
- close-encounter pairs grew during the run; speed after step 1000 was not measured
- the REBOUND/CPU 10 Myr run of this config averaged about 0.02 s/step, so at 0.64 s/step
  GENGA is about 33x slower (about 74 days for 10 Myr)
- it is not recorded whether other jobs were sharing the GPU during that run

Untested explanation: MP critical radii (n1 = 3 Hill radii) overlap many neighbours in the
narrow ring, giving large close-encounter groups. Benchmark (copies of the test inputs,
300 steps each, refuses to start if the GPU is in use):

```bash
bash ~/runs/bench_encounters.sh
```

Python env on the GPU machine: Miniconda in `~/miniconda3`, env `debris_disk_env`
(Python 3.12, same pins as `environment.yml`: rebound 5.0.0, numpy 2.4.6, pandas 3.0.3,
scipy 1.17.1, matplotlib 3.10.9, PyYAML 6.0.3, pytest). Created with
`conda create -n debris_disk_env --override-channels -c conda-forge python=3.12 pip`
then `pip install` of the pins, because conda 26 refuses the `defaults` channel until
Anaconda's Terms of Service are accepted (a decision left to the user).
Activate: `source ~/miniconda3/bin/activate debris_disk_env`.
