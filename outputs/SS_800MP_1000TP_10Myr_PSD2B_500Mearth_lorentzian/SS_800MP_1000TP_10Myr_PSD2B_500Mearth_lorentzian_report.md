# SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian — Simulation Report

Config file: `config/SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian.yaml`
Archive file: `outputs/SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian/SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian.bin`

## Provenance

- Run UUID: `fdbe4e21-4f13-439c-9f1d-d9819d364023`
- Created: 2026-11-10T13:38:54-03:00
- Finished: 2026-11-19T19:18:40-03:00
- Wall runtime: 38.3 s
- Outcome: completed
- Command: `src/simulation/run_simulation.py config/SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian.yaml`
- Git commit: `3e7363f0a333ca148dc5cb5e3517c0a5ae6e5943` (branch `main`) **(DIRTY — uncommitted tracked changes)**
    - modified: `README.md`
    - modified: `calibration/plot_all_rms_e_overlay.py`
    - modified: `calibration/rms_e_all_runs_fits.md`
    - modified: `calibration/rms_e_all_runs_overlay.png`
    - modified: `calibration/rms_e_all_runs_plus_stir_overlay.png`
    - modified: `notebooks/mass_model_playground.ipynb`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/SS_800MP_10Myr_1Mearth_slopeq2.5.bin`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/environment.txt`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/run_metadata.yaml`
    - modified: `src/diagnostics/report.py`
    - modified: `src/launch/fetch_outputs.py`
    - modified: `src/launch/remote.py`
    - modified: `src/launch/run_log.py`
    - modified: `src/simulation/run_simulation.py`
    - modified: `tests/test_launch_simulation.py`
- Software: python 3.12.14, rebound 5.0.0, numpy 2.4.6, pandas 3.0.3, matplotlib 3.10.9, pyyaml 6.0.3
- Resumed 6 time(s) after the first run
- Frozen config: `config.yaml` (this directory)
- Full environment: `environment.txt` (this directory)

## Simulation
- Name: SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian
- Output directory: outputs
- Dump/checkpoint enabled: True

## Units
- time = yr, length = AU, mass = Msun

## Integration
- Integrator: mercurius
- maxtime: 10000000
- time_step: 1000
- dt_yr (manual): 1
- timestep_fraction_of_planet_period: None
- exit_max_distance: 1000.0 au

## Star
- Mass: 1.0 Msun

## Giant Planet
- Mass: 1.57285351 Mjup
- a: 68.031371 au, e: 0.0, inc: 0.0 deg
- omega: 0.0 deg, Omega random: True
- t_peri_jd: 2451545.0, orbital_period_days: 204952.894, epoch_jd: 2451545.0

## Disk
- a: [95, 105] au
- a distribution: Lorentzian in ln a, mu_0 = 100 au, sigma = 1 au
- e: [0.0, 3.2e-05]
- inc: [0.0, 3.2e-05] deg

## Massive Planetesimals
- N: 800
- Mass-assignment method (config): loaded from CSV (mode=csv): variable=radius, path=src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_B/selected.csv, slope=3.5 (radii/masses read verbatim from file; disk mass computed from file, not split by a power law)
- **Mass is NOT uniform** across the 800 massive planetesimals:
  - min / median / max: 1.003434e-09 / 2.194171e-09 / 2.152034e-08 Msun
  - min / median / max: 3.340893e-04 / 7.305407e-04 / 7.165112e-03 Earth masses
  - total disk mass: 1.000000e+00 Earth masses

## Test Particles
- N: 1000
- Distribution: uniform

## Run Summary (from archive)
- Initial particle count: 1802
- Final particle count: 1768
- Particles lost (escaped / unbound / other removal): 34
- Archive time range: 0.000000e+00 to 1.000000e+07
- Number of snapshots: 10008
