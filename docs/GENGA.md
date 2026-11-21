# GENGA support

Status: **step 1 (inputs out, archive back) written and unit-tested; not yet run
against a real GENGA binary.**

## Workflow

```bash
# 1. Same initial conditions as the REBOUND run (same seed), exported for GENGA
python src/genga/genga_io.py prepare config/<cfg>.yaml          # -> outputs/<name>_genga/
# 2. On the GPU machine (cd into that folder, GENGA built there):  ./genga
# 3. Back on the pipeline machine: GENGA Out files -> REBOUND archive
python src/genga/genga_io.py convert outputs/<name>_genga/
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
| Output time column | assumed to be 2π day' per "year" | first Out file's `t` vs step×dt; else use `convert --time-scale` |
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

1. Build GENGA on the GPU machine; run `prepare` on the PSD2A 1 Mjup config and a short
   (e.g. 100 kyr) GENGA run; resolve the table above.
2. Full 10 Myr run vs the existing Mercurius result: compare rms e/i, a–e, survivors.
3. Native GENGA reader (no REBOUND archive) + figures, so the two post-processing paths
   can be diffed for information lost in conversion.
4. Launch/fetch integration (`compute.remotes` entry for the GPU host).
