# SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian — Simulation Report

Config file: `config/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.yaml`
Archive file: `outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.bin`

## Provenance

- Run UUID: `39c57911-6c26-4da1-96f4-50601ca7f3ae`
- Created: 2026-11-10T13:38:53-03:00
- Finished: 2026-11-30T03:44:00-03:00
- Wall runtime: 223311.2 s
- Outcome: completed
- Command: `src/simulation/run_simulation.py config/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.yaml`
- Git commit: `a24579c546c23f6c7c9578f19d1a7200b45db231` (branch `main`) **(DIRTY — uncommitted tracked changes)**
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
- Resumed 8 time(s) after the first run
- Frozen config: `config.yaml` (this directory)
- Full environment: `environment.txt` (this directory)

## Simulation
- Name: SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian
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
- Mass-assignment method (config): loaded from CSV (mode=csv): variable=radius, path=src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_C/selected.csv, slope=4.2 (radii/masses read verbatim from file; disk mass computed from file, not split by a power law)
- **Mass is NOT uniform** across the 800 massive planetesimals:
  - min / median / max: 9.658151e-10 / 1.715214e-09 / 4.504445e-08 Msun
  - min / median / max: 3.215643e-04 / 5.710737e-04 / 1.499737e-02 Earth masses
  - total disk mass: 1.000000e+00 Earth masses

## Test Particles
- N: 1000
- Distribution: uniform

## Run Summary (from archive)
- Initial particle count: 1802
- Final particle count: 1742
- Particles lost (escaped / unbound / other removal): 60
- Archive time range: 0.000000e+00 to 1.000000e+07
- Number of snapshots: 10009

## Terminal Output

```
Saving SimulationArchive to: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.bin
Resuming from t=7.383000e+06 yr: times=array([ 7383000.,  7384000.,  7385000., ...,  9998000.,  9999000.,
       10000000.], shape=(2618,))
Found dump file. Restoring simulation from snapshot...
  Timestep: 1.000000e+00 (manual, integration.dt_yr)
Restored simulation from snapshot number at t=7.383000e+06 yr with N=1768 particles.

Stirrer-coverage check (Krivov & Booth 2018: N x delta_af >= delta_a):
  Stirrers inside the belt [95, 105]: N = 687
  delta_af = 8 sqrt(3) h_M a_M:  mean = 1.337284e+00, sum over stirrers = 9.187138e+02
  Belt width delta_a = 1.000000e+01
  Coverage ratio (sum delta_af / delta_a) = 91.871
  OK: stirrer feeding zones span the belt.

Beginning the main integration
Output 1/2617: t=7383000.0 yr, dE/E0=0.00e+00, N=1768
  Estimated time remaining to complete simulation: 5 minutes, 21 seconds
  Estimated time remaining to next output: 0 seconds
Output 2/2617: t=7384000.0 yr, dE/E0=4.75e-12, N=1768
  Estimated time remaining to complete simulation: 22 hours, 5 minutes, 57 seconds
  Estimated time remaining to next output: 30 seconds
Output 3/2617: t=7385000.0 yr, dE/E0=1.46e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 5 hours, 5 minutes, 50 seconds
  Estimated time remaining to next output: 40 seconds
Output 4/2617: t=7386000.0 yr, dE/E0=2.43e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 9 hours, 10 minutes, 45 seconds
  Estimated time remaining to next output: 45 seconds
Output 5/2617: t=7387000.0 yr, dE/E0=8.76e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 11 hours, 10 minutes, 46 seconds
  Estimated time remaining to next output: 48 seconds
Output 6/2617: t=7388000.0 yr, dE/E0=3.84e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 12 hours, 7 minutes, 48 seconds
  Estimated time remaining to next output: 49 seconds
Output 7/2617: t=7389000.0 yr, dE/E0=1.19e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 13 hours, 5 minutes, 57 seconds
  Estimated time remaining to next output: 51 seconds
Output 8/2617: t=7390000.0 yr, dE/E0=1.65e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 13 hours, 32 minutes, 32 seconds
  Estimated time remaining to next output: 51 seconds
Output 9/2617: t=7391000.0 yr, dE/E0=1.31e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 13 hours, 57 minutes, 15 seconds
  Estimated time remaining to next output: 52 seconds
Output 10/2617: t=7392000.0 yr, dE/E0=1.89e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 19 minutes, 19 seconds
  Estimated time remaining to next output: 52 seconds
Output 11/2617: t=7393000.0 yr, dE/E0=7.13e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 43 minutes, 40 seconds
  Estimated time remaining to next output: 53 seconds
Output 12/2617: t=7394000.0 yr, dE/E0=3.98e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 5 minutes, 18 seconds
  Estimated time remaining to next output: 54 seconds
Output 13/2617: t=7395000.0 yr, dE/E0=1.26e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 14 minutes, 49 seconds
  Estimated time remaining to next output: 54 seconds
Output 14/2617: t=7396000.0 yr, dE/E0=1.85e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 33 minutes, 21 seconds
  Estimated time remaining to next output: 54 seconds
Output 15/2617: t=7397000.0 yr, dE/E0=1.94e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 48 minutes, 18 seconds
  Estimated time remaining to next output: 55 seconds
Output 16/2617: t=7398000.0 yr, dE/E0=3.71e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 4 minutes, 9 seconds
  Estimated time remaining to next output: 55 seconds
Output 17/2617: t=7399000.0 yr, dE/E0=4.11e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 16 minutes, 41 seconds
  Estimated time remaining to next output: 55 seconds
Output 18/2617: t=7400000.0 yr, dE/E0=1.68e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 18 minutes, 55 seconds
  Estimated time remaining to next output: 55 seconds
Output 19/2617: t=7401000.0 yr, dE/E0=2.66e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 25 minutes, 23 seconds
  Estimated time remaining to next output: 56 seconds
Output 20/2617: t=7402000.0 yr, dE/E0=3.37e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 29 minutes, 45 seconds
  Estimated time remaining to next output: 56 seconds
Output 21/2617: t=7403000.0 yr, dE/E0=1.71e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 33 minutes, 58 seconds
  Estimated time remaining to next output: 56 seconds
Output 22/2617: t=7404000.0 yr, dE/E0=6.51e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 44 minutes, 52 seconds
  Estimated time remaining to next output: 56 seconds
Output 23/2617: t=7405000.0 yr, dE/E0=3.49e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 47 minutes, 16 seconds
  Estimated time remaining to next output: 56 seconds
Output 24/2617: t=7406000.0 yr, dE/E0=9.02e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 52 minutes, 8 seconds
  Estimated time remaining to next output: 56 seconds
Output 25/2617: t=7407000.0 yr, dE/E0=2.59e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 53 minutes, 32 seconds
  Estimated time remaining to next output: 56 seconds
Output 26/2617: t=7408000.0 yr, dE/E0=1.76e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 46 minutes, 53 seconds
  Estimated time remaining to next output: 56 seconds
Output 27/2617: t=7409000.0 yr, dE/E0=2.80e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 50 minutes, 33 seconds
  Estimated time remaining to next output: 56 seconds
Output 28/2617: t=7410000.0 yr, dE/E0=3.16e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 43 minutes
  Estimated time remaining to next output: 56 seconds
Output 29/2617: t=7411000.0 yr, dE/E0=4.00e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 39 minutes, 21 seconds
  Estimated time remaining to next output: 56 seconds
Output 30/2617: t=7412000.0 yr, dE/E0=1.97e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 33 minutes, 28 seconds
  Estimated time remaining to next output: 56 seconds
Output 31/2617: t=7413000.0 yr, dE/E0=1.94e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 34 minutes, 59 seconds
  Estimated time remaining to next output: 56 seconds
Output 32/2617: t=7414000.0 yr, dE/E0=4.22e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 29 minutes, 57 seconds
  Estimated time remaining to next output: 56 seconds
Output 33/2617: t=7415000.0 yr, dE/E0=6.59e-14, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 25 minutes, 30 seconds
  Estimated time remaining to next output: 56 seconds
Output 34/2617: t=7416000.0 yr, dE/E0=3.97e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 22 minutes, 25 seconds
  Estimated time remaining to next output: 56 seconds
Output 35/2617: t=7417000.0 yr, dE/E0=1.12e-14, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 19 minutes, 48 seconds
  Estimated time remaining to next output: 56 seconds
Output 36/2617: t=7418000.0 yr, dE/E0=2.16e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 18 minutes, 37 seconds
  Estimated time remaining to next output: 56 seconds
Output 37/2617: t=7419000.0 yr, dE/E0=3.68e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 21 minutes, 17 seconds
  Estimated time remaining to next output: 56 seconds
Output 38/2617: t=7420000.0 yr, dE/E0=1.11e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 22 minutes, 2 seconds
  Estimated time remaining to next output: 56 seconds
Output 39/2617: t=7421000.0 yr, dE/E0=3.83e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 19 minutes, 32 seconds
  Estimated time remaining to next output: 56 seconds
Output 40/2617: t=7422000.0 yr, dE/E0=3.23e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 16 minutes, 50 seconds
  Estimated time remaining to next output: 56 seconds
Output 41/2617: t=7423000.0 yr, dE/E0=3.57e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 14 minutes, 14 seconds
  Estimated time remaining to next output: 56 seconds
Output 42/2617: t=7424000.0 yr, dE/E0=3.18e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 12 minutes, 36 seconds
  Estimated time remaining to next output: 56 seconds
Output 43/2617: t=7425000.0 yr, dE/E0=2.09e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 9 minutes, 11 seconds
  Estimated time remaining to next output: 56 seconds
Output 44/2617: t=7426000.0 yr, dE/E0=1.28e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 8 minutes, 43 seconds
  Estimated time remaining to next output: 56 seconds
Output 45/2617: t=7427000.0 yr, dE/E0=3.76e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 7 minutes, 37 seconds
  Estimated time remaining to next output: 56 seconds
Output 46/2617: t=7428000.0 yr, dE/E0=2.00e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 11 minutes, 20 seconds
  Estimated time remaining to next output: 56 seconds
Output 47/2617: t=7429000.0 yr, dE/E0=2.88e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 9 minutes, 16 seconds
  Estimated time remaining to next output: 56 seconds
Output 48/2617: t=7430000.0 yr, dE/E0=3.49e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 9 minutes, 50 seconds
  Estimated time remaining to next output: 56 seconds
Output 49/2617: t=7431000.0 yr, dE/E0=2.13e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 8 minutes, 34 seconds
  Estimated time remaining to next output: 56 seconds
Output 50/2617: t=7432000.0 yr, dE/E0=3.39e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 8 minutes, 37 seconds
  Estimated time remaining to next output: 56 seconds
Output 51/2617: t=7433000.0 yr, dE/E0=2.87e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 6 minutes, 28 seconds
  Estimated time remaining to next output: 56 seconds
Output 52/2617: t=7434000.0 yr, dE/E0=4.63e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 5 minutes, 2 seconds
  Estimated time remaining to next output: 56 seconds
Output 53/2617: t=7435000.0 yr, dE/E0=4.21e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 1 minutes, 57 seconds
  Estimated time remaining to next output: 56 seconds
Output 54/2617: t=7436000.0 yr, dE/E0=2.09e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 16 hours, 37 seconds
  Estimated time remaining to next output: 56 seconds
Output 55/2617: t=7437000.0 yr, dE/E0=1.10e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 58 minutes, 32 seconds
  Estimated time remaining to next output: 56 seconds
Output 56/2617: t=7438000.0 yr, dE/E0=1.96e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 57 minutes, 38 seconds
  Estimated time remaining to next output: 56 seconds
Output 57/2617: t=7439000.0 yr, dE/E0=1.58e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 57 minutes, 17 seconds
  Estimated time remaining to next output: 56 seconds
Output 58/2617: t=7440000.0 yr, dE/E0=4.02e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 54 minutes, 7 seconds
  Estimated time remaining to next output: 56 seconds
Output 59/2617: t=7441000.0 yr, dE/E0=1.48e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 51 minutes, 15 seconds
  Estimated time remaining to next output: 56 seconds
Output 60/2617: t=7442000.0 yr, dE/E0=2.46e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 48 minutes, 15 seconds
  Estimated time remaining to next output: 56 seconds
Output 61/2617: t=7443000.0 yr, dE/E0=3.88e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 48 minutes, 7 seconds
  Estimated time remaining to next output: 56 seconds
Output 62/2617: t=7444000.0 yr, dE/E0=2.32e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 45 minutes, 29 seconds
  Estimated time remaining to next output: 56 seconds
Output 63/2617: t=7445000.0 yr, dE/E0=4.57e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 43 minutes, 44 seconds
  Estimated time remaining to next output: 56 seconds
Output 64/2617: t=7446000.0 yr, dE/E0=3.12e-14, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 42 minutes, 50 seconds
  Estimated time remaining to next output: 56 seconds
Output 65/2617: t=7447000.0 yr, dE/E0=1.38e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 39 minutes, 49 seconds
  Estimated time remaining to next output: 55 seconds
Output 66/2617: t=7448000.0 yr, dE/E0=2.59e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 40 minutes, 58 seconds
  Estimated time remaining to next output: 56 seconds
Output 67/2617: t=7449000.0 yr, dE/E0=3.83e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 40 minutes, 17 seconds
  Estimated time remaining to next output: 56 seconds
Output 68/2617: t=7450000.0 yr, dE/E0=3.46e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 37 minutes, 30 seconds
  Estimated time remaining to next output: 55 seconds
Output 69/2617: t=7451000.0 yr, dE/E0=2.80e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 34 minutes, 36 seconds
  Estimated time remaining to next output: 55 seconds
Output 70/2617: t=7452000.0 yr, dE/E0=3.14e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 33 minutes, 49 seconds
  Estimated time remaining to next output: 55 seconds
Output 71/2617: t=7453000.0 yr, dE/E0=2.37e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 32 minutes, 16 seconds
  Estimated time remaining to next output: 55 seconds
Output 72/2617: t=7454000.0 yr, dE/E0=2.33e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 31 minutes, 54 seconds
  Estimated time remaining to next output: 55 seconds
Output 73/2617: t=7455000.0 yr, dE/E0=2.10e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 28 minutes, 36 seconds
  Estimated time remaining to next output: 55 seconds
Output 74/2617: t=7456000.0 yr, dE/E0=2.31e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 28 minutes, 40 seconds
  Estimated time remaining to next output: 55 seconds
Output 75/2617: t=7457000.0 yr, dE/E0=1.64e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 26 minutes, 29 seconds
  Estimated time remaining to next output: 55 seconds
Output 76/2617: t=7458000.0 yr, dE/E0=8.83e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 25 minutes, 52 seconds
  Estimated time remaining to next output: 55 seconds
Output 77/2617: t=7459000.0 yr, dE/E0=3.01e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 25 minutes, 47 seconds
  Estimated time remaining to next output: 55 seconds
Output 78/2617: t=7460000.0 yr, dE/E0=1.41e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 25 minutes, 30 seconds
  Estimated time remaining to next output: 55 seconds
Output 79/2617: t=7461000.0 yr, dE/E0=1.56e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 25 minutes, 28 seconds
  Estimated time remaining to next output: 55 seconds
Output 80/2617: t=7462000.0 yr, dE/E0=7.55e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 23 minutes, 13 seconds
  Estimated time remaining to next output: 55 seconds
Output 81/2617: t=7463000.0 yr, dE/E0=3.38e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 21 minutes, 15 seconds
  Estimated time remaining to next output: 55 seconds
Output 82/2617: t=7464000.0 yr, dE/E0=1.99e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 19 minutes, 56 seconds
  Estimated time remaining to next output: 55 seconds
Output 83/2617: t=7465000.0 yr, dE/E0=2.20e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 19 minutes, 31 seconds
  Estimated time remaining to next output: 55 seconds
Output 84/2617: t=7466000.0 yr, dE/E0=2.13e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 18 minutes, 1 seconds
  Estimated time remaining to next output: 55 seconds
Output 85/2617: t=7467000.0 yr, dE/E0=3.29e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 17 minutes, 2 seconds
  Estimated time remaining to next output: 55 seconds
Output 86/2617: t=7468000.0 yr, dE/E0=1.17e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 15 minutes, 24 seconds
  Estimated time remaining to next output: 55 seconds
Output 87/2617: t=7469000.0 yr, dE/E0=4.87e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 15 minutes, 4 seconds
  Estimated time remaining to next output: 55 seconds
Output 88/2617: t=7470000.0 yr, dE/E0=1.34e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 14 minutes, 30 seconds
  Estimated time remaining to next output: 55 seconds
Output 89/2617: t=7471000.0 yr, dE/E0=3.64e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 14 minutes, 29 seconds
  Estimated time remaining to next output: 55 seconds
Output 90/2617: t=7472000.0 yr, dE/E0=1.94e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 12 minutes, 34 seconds
  Estimated time remaining to next output: 55 seconds
Output 91/2617: t=7473000.0 yr, dE/E0=1.70e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 12 minutes, 32 seconds
  Estimated time remaining to next output: 55 seconds
Output 92/2617: t=7474000.0 yr, dE/E0=1.78e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 12 minutes, 11 seconds
  Estimated time remaining to next output: 55 seconds
Output 93/2617: t=7475000.0 yr, dE/E0=1.97e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 10 minutes, 52 seconds
  Estimated time remaining to next output: 55 seconds
Output 94/2617: t=7476000.0 yr, dE/E0=6.68e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 10 minutes, 24 seconds
  Estimated time remaining to next output: 55 seconds
Output 95/2617: t=7477000.0 yr, dE/E0=5.49e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 8 minutes, 36 seconds
  Estimated time remaining to next output: 55 seconds
Output 96/2617: t=7478000.0 yr, dE/E0=2.72e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 6 minutes, 28 seconds
  Estimated time remaining to next output: 55 seconds
Output 97/2617: t=7479000.0 yr, dE/E0=3.12e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 4 minutes, 51 seconds
  Estimated time remaining to next output: 55 seconds
Output 98/2617: t=7480000.0 yr, dE/E0=1.22e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 3 minutes, 4 seconds
  Estimated time remaining to next output: 55 seconds
Output 99/2617: t=7481000.0 yr, dE/E0=1.73e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 1 minutes, 3 seconds
  Estimated time remaining to next output: 55 seconds
Output 100/2617: t=7482000.0 yr, dE/E0=3.80e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 15 hours, 18 seconds
  Estimated time remaining to next output: 55 seconds
Output 101/2617: t=7483000.0 yr, dE/E0=5.98e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 59 minutes, 13 seconds
  Estimated time remaining to next output: 55 seconds
Output 102/2617: t=7484000.0 yr, dE/E0=2.51e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 56 minutes, 51 seconds
  Estimated time remaining to next output: 55 seconds
Output 103/2617: t=7485000.0 yr, dE/E0=3.33e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 55 minutes, 6 seconds
  Estimated time remaining to next output: 55 seconds
Output 104/2617: t=7486000.0 yr, dE/E0=2.40e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 52 minutes, 46 seconds
  Estimated time remaining to next output: 55 seconds
Output 105/2617: t=7487000.0 yr, dE/E0=7.75e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 53 minutes
  Estimated time remaining to next output: 55 seconds
Output 106/2617: t=7488000.0 yr, dE/E0=7.43e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 52 minutes, 18 seconds
  Estimated time remaining to next output: 55 seconds
Output 107/2617: t=7489000.0 yr, dE/E0=4.73e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 51 minutes, 10 seconds
  Estimated time remaining to next output: 55 seconds
Output 108/2617: t=7490000.0 yr, dE/E0=2.38e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 50 minutes, 8 seconds
  Estimated time remaining to next output: 55 seconds
Output 109/2617: t=7491000.0 yr, dE/E0=4.35e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 48 minutes, 51 seconds
  Estimated time remaining to next output: 55 seconds
Output 110/2617: t=7492000.0 yr, dE/E0=2.13e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 47 minutes, 32 seconds
  Estimated time remaining to next output: 55 seconds
Output 111/2617: t=7493000.0 yr, dE/E0=2.37e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 46 minutes, 54 seconds
  Estimated time remaining to next output: 55 seconds
Output 112/2617: t=7494000.0 yr, dE/E0=5.59e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 45 minutes, 53 seconds
  Estimated time remaining to next output: 55 seconds
Output 113/2617: t=7495000.0 yr, dE/E0=2.48e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 47 minutes, 21 seconds
  Estimated time remaining to next output: 55 seconds
Output 114/2617: t=7496000.0 yr, dE/E0=1.89e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 47 minutes, 5 seconds
  Estimated time remaining to next output: 55 seconds
Output 115/2617: t=7497000.0 yr, dE/E0=8.91e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 45 minutes, 56 seconds
  Estimated time remaining to next output: 55 seconds
Output 116/2617: t=7498000.0 yr, dE/E0=4.55e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 46 minutes, 7 seconds
  Estimated time remaining to next output: 55 seconds
Output 117/2617: t=7499000.0 yr, dE/E0=1.98e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 45 minutes, 42 seconds
  Estimated time remaining to next output: 55 seconds
Output 118/2617: t=7500000.0 yr, dE/E0=3.31e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 44 minutes, 17 seconds
  Estimated time remaining to next output: 55 seconds
Output 119/2617: t=7501000.0 yr, dE/E0=5.27e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 43 minutes, 8 seconds
  Estimated time remaining to next output: 55 seconds
Output 120/2617: t=7502000.0 yr, dE/E0=2.87e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 42 minutes, 33 seconds
  Estimated time remaining to next output: 55 seconds
Output 121/2617: t=7503000.0 yr, dE/E0=5.32e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 41 minutes, 16 seconds
  Estimated time remaining to next output: 55 seconds
Output 122/2617: t=7504000.0 yr, dE/E0=1.97e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 41 minutes, 33 seconds
  Estimated time remaining to next output: 55 seconds
Output 123/2617: t=7505000.0 yr, dE/E0=5.60e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 41 minutes, 20 seconds
  Estimated time remaining to next output: 55 seconds
Output 124/2617: t=7506000.0 yr, dE/E0=5.36e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 40 minutes, 32 seconds
  Estimated time remaining to next output: 55 seconds
Output 125/2617: t=7507000.0 yr, dE/E0=2.48e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 39 minutes, 29 seconds
  Estimated time remaining to next output: 55 seconds
Output 126/2617: t=7508000.0 yr, dE/E0=2.29e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 38 minutes, 25 seconds
  Estimated time remaining to next output: 55 seconds
Output 127/2617: t=7509000.0 yr, dE/E0=6.04e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 38 minutes, 9 seconds
  Estimated time remaining to next output: 55 seconds
Output 128/2617: t=7510000.0 yr, dE/E0=5.74e-13, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 37 minutes, 25 seconds
  Estimated time remaining to next output: 55 seconds
Output 129/2617: t=7511000.0 yr, dE/E0=6.37e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 36 minutes, 22 seconds
  Estimated time remaining to next output: 55 seconds
Output 130/2617: t=7512000.0 yr, dE/E0=2.01e-12, N=1768
  Estimated time remaining to complete simulation: 1 days, 14 hours, 35 minutes, 49 seconds
  Estimated time remaining to next output: 55 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 906
Remaining particles: 1767
Output 131/2617: t=7512848.0 yr, dE/E0=5.06e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 32 minutes, 27 seconds
  Estimated time remaining to next output: 55 seconds
Output 132/2617: t=7514000.0 yr, dE/E0=2.68e-13, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 33 minutes, 56 seconds
  Estimated time remaining to next output: 55 seconds
Output 133/2617: t=7515000.0 yr, dE/E0=4.28e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 33 minutes, 15 seconds
  Estimated time remaining to next output: 55 seconds
Output 134/2617: t=7516000.0 yr, dE/E0=9.75e-13, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 33 minutes, 17 seconds
  Estimated time remaining to next output: 55 seconds
Output 135/2617: t=7517000.0 yr, dE/E0=8.23e-14, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 33 minutes, 10 seconds
  Estimated time remaining to next output: 55 seconds
Output 136/2617: t=7518000.0 yr, dE/E0=5.06e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 32 minutes, 40 seconds
  Estimated time remaining to next output: 55 seconds
Output 137/2617: t=7519000.0 yr, dE/E0=3.34e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 32 minutes, 22 seconds
  Estimated time remaining to next output: 55 seconds
Output 138/2617: t=7520000.0 yr, dE/E0=2.69e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 31 minutes, 23 seconds
  Estimated time remaining to next output: 55 seconds
Output 139/2617: t=7521000.0 yr, dE/E0=5.38e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 30 minutes, 53 seconds
  Estimated time remaining to next output: 55 seconds
Output 140/2617: t=7522000.0 yr, dE/E0=4.13e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 30 minutes, 52 seconds
  Estimated time remaining to next output: 55 seconds
Output 141/2617: t=7523000.0 yr, dE/E0=1.68e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 30 minutes, 2 seconds
  Estimated time remaining to next output: 55 seconds
Output 142/2617: t=7524000.0 yr, dE/E0=4.00e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 29 minutes, 10 seconds
  Estimated time remaining to next output: 55 seconds
Output 143/2617: t=7525000.0 yr, dE/E0=3.13e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 27 minutes, 16 seconds
  Estimated time remaining to next output: 55 seconds
Output 144/2617: t=7526000.0 yr, dE/E0=1.76e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 25 minutes, 59 seconds
  Estimated time remaining to next output: 55 seconds
Output 145/2617: t=7527000.0 yr, dE/E0=1.37e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 25 minutes, 24 seconds
  Estimated time remaining to next output: 55 seconds
Output 146/2617: t=7528000.0 yr, dE/E0=3.49e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 24 minutes, 44 seconds
  Estimated time remaining to next output: 55 seconds
Output 147/2617: t=7529000.0 yr, dE/E0=3.24e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 24 minutes, 33 seconds
  Estimated time remaining to next output: 55 seconds
Output 148/2617: t=7530000.0 yr, dE/E0=5.06e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 23 minutes, 59 seconds
  Estimated time remaining to next output: 55 seconds
Output 149/2617: t=7531000.0 yr, dE/E0=1.31e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 24 minutes, 13 seconds
  Estimated time remaining to next output: 56 seconds
Output 150/2617: t=7532000.0 yr, dE/E0=1.86e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 24 minutes, 8 seconds
  Estimated time remaining to next output: 56 seconds
Output 151/2617: t=7533000.0 yr, dE/E0=4.65e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 23 minutes, 53 seconds
  Estimated time remaining to next output: 56 seconds
Output 152/2617: t=7534000.0 yr, dE/E0=3.28e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 23 minutes, 24 seconds
  Estimated time remaining to next output: 56 seconds
Output 153/2617: t=7535000.0 yr, dE/E0=6.00e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 22 minutes, 41 seconds
  Estimated time remaining to next output: 56 seconds
Output 154/2617: t=7536000.0 yr, dE/E0=2.42e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 21 minutes, 39 seconds
  Estimated time remaining to next output: 56 seconds
Output 155/2617: t=7537000.0 yr, dE/E0=1.01e-12, N=1767
  Estimated time remaining to complete simulation: 1 days, 14 hours, 20 minutes, 33 seconds
  Estimated time remaining to next output: 56 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 997
Remaining particles: 1766
Output 156/2617: t=7537353.0 yr, dE/E0=3.41e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 10 minutes, 2 seconds
  Estimated time remaining to next output: 55 seconds
Output 157/2617: t=7539000.0 yr, dE/E0=7.56e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 18 minutes, 13 seconds
  Estimated time remaining to next output: 56 seconds
Output 158/2617: t=7540000.0 yr, dE/E0=3.18e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 16 minutes, 58 seconds
  Estimated time remaining to next output: 56 seconds
Output 159/2617: t=7541000.0 yr, dE/E0=1.60e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 16 minutes, 24 seconds
  Estimated time remaining to next output: 56 seconds
Output 160/2617: t=7542000.0 yr, dE/E0=6.11e-13, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 15 minutes, 44 seconds
  Estimated time remaining to next output: 56 seconds
Output 161/2617: t=7543000.0 yr, dE/E0=5.08e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 15 minutes, 28 seconds
  Estimated time remaining to next output: 56 seconds
Output 162/2617: t=7544000.0 yr, dE/E0=1.24e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 14 minutes, 27 seconds
  Estimated time remaining to next output: 56 seconds
Output 163/2617: t=7545000.0 yr, dE/E0=2.39e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 14 minutes, 12 seconds
  Estimated time remaining to next output: 56 seconds
Output 164/2617: t=7546000.0 yr, dE/E0=2.10e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 14 minutes, 13 seconds
  Estimated time remaining to next output: 56 seconds
Output 165/2617: t=7547000.0 yr, dE/E0=1.75e-14, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 14 minutes, 2 seconds
  Estimated time remaining to next output: 56 seconds
Output 166/2617: t=7548000.0 yr, dE/E0=2.69e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 14 minutes, 15 seconds
  Estimated time remaining to next output: 56 seconds
Output 167/2617: t=7549000.0 yr, dE/E0=6.35e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 13 minutes, 31 seconds
  Estimated time remaining to next output: 56 seconds
Output 168/2617: t=7550000.0 yr, dE/E0=3.05e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 12 minutes, 49 seconds
  Estimated time remaining to next output: 56 seconds
Output 169/2617: t=7551000.0 yr, dE/E0=5.51e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 13 minutes, 38 seconds
  Estimated time remaining to next output: 56 seconds
Output 170/2617: t=7552000.0 yr, dE/E0=3.26e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 12 minutes, 11 seconds
  Estimated time remaining to next output: 56 seconds
Output 171/2617: t=7553000.0 yr, dE/E0=3.10e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 11 minutes, 36 seconds
  Estimated time remaining to next output: 56 seconds
Output 172/2617: t=7554000.0 yr, dE/E0=3.46e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 10 minutes, 19 seconds
  Estimated time remaining to next output: 56 seconds
Output 173/2617: t=7555000.0 yr, dE/E0=4.10e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 11 minutes, 54 seconds
  Estimated time remaining to next output: 56 seconds
Output 174/2617: t=7556000.0 yr, dE/E0=6.11e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 15 minutes, 56 seconds
  Estimated time remaining to next output: 56 seconds
Output 175/2617: t=7557000.0 yr, dE/E0=1.81e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 22 minutes, 33 seconds
  Estimated time remaining to next output: 56 seconds
Output 176/2617: t=7558000.0 yr, dE/E0=4.29e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 28 minutes, 25 seconds
  Estimated time remaining to next output: 56 seconds
Output 177/2617: t=7559000.0 yr, dE/E0=8.44e-13, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 34 minutes, 54 seconds
  Estimated time remaining to next output: 56 seconds
Output 178/2617: t=7560000.0 yr, dE/E0=3.09e-12, N=1766
  Estimated time remaining to complete simulation: 1 days, 14 hours, 40 minutes, 28 seconds
  Estimated time remaining to next output: 57 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 333
Remaining particles: 1765
Output 179/2617: t=7560895.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 14 hours, 44 minutes, 20 seconds
  Estimated time remaining to next output: 57 seconds
Output 180/2617: t=7562000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 14 hours, 51 minutes, 49 seconds
  Estimated time remaining to next output: 57 seconds
Output 181/2617: t=7563000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 14 hours, 57 minutes, 44 seconds
  Estimated time remaining to next output: 57 seconds
Output 182/2617: t=7564000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 2 minutes, 40 seconds
  Estimated time remaining to next output: 57 seconds
Output 183/2617: t=7565000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 8 minutes, 42 seconds
  Estimated time remaining to next output: 57 seconds
Output 184/2617: t=7566000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 13 minutes, 58 seconds
  Estimated time remaining to next output: 58 seconds
Output 185/2617: t=7567000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 19 minutes, 45 seconds
  Estimated time remaining to next output: 58 seconds
Output 186/2617: t=7568000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 24 minutes, 50 seconds
  Estimated time remaining to next output: 58 seconds
Output 187/2617: t=7569000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 30 minutes, 41 seconds
  Estimated time remaining to next output: 58 seconds
Output 188/2617: t=7570000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 36 minutes, 12 seconds
  Estimated time remaining to next output: 58 seconds
Output 189/2617: t=7571000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 39 minutes, 50 seconds
  Estimated time remaining to next output: 58 seconds
Output 190/2617: t=7572000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 44 minutes, 14 seconds
  Estimated time remaining to next output: 58 seconds
Output 191/2617: t=7573000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 48 minutes, 28 seconds
  Estimated time remaining to next output: 59 seconds
Output 192/2617: t=7574000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 53 minutes
  Estimated time remaining to next output: 59 seconds
Output 193/2617: t=7575000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 15 hours, 57 minutes, 43 seconds
  Estimated time remaining to next output: 59 seconds
Output 194/2617: t=7576000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 1 minutes, 24 seconds
  Estimated time remaining to next output: 59 seconds
Output 195/2617: t=7577000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 5 minutes, 42 seconds
  Estimated time remaining to next output: 59 seconds
Output 196/2617: t=7578000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 10 minutes, 5 seconds
  Estimated time remaining to next output: 59 seconds
Output 197/2617: t=7579000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 15 minutes, 1 seconds
  Estimated time remaining to next output: 59 seconds
Output 198/2617: t=7580000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 18 minutes, 40 seconds
  Estimated time remaining to next output: 59 seconds
Output 199/2617: t=7581000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 23 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes
Output 200/2617: t=7582000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 26 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes
Output 201/2617: t=7583000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 30 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes
Output 202/2617: t=7584000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 33 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes
Output 203/2617: t=7585000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 37 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes
Output 204/2617: t=7586000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 41 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes
Output 205/2617: t=7587000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 46 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes
Output 206/2617: t=7588000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 49 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes
Output 207/2617: t=7589000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 52 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 208/2617: t=7590000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 16 hours, 56 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 209/2617: t=7591000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 1 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 210/2617: t=7592000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 4 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 211/2617: t=7593000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 7 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 212/2617: t=7594000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 11 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 213/2617: t=7595000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 14 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 214/2617: t=7596000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 18 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 215/2617: t=7597000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 22 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 216/2617: t=7598000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 25 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 217/2617: t=7599000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 29 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 218/2617: t=7600000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 31 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 219/2617: t=7601000.0 yr, dE/E0=1.69e-07, N=1765
  Estimated time remaining to complete simulation: 1 days, 17 hours, 34 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 232
Remaining particles: 1764
Output 220/2617: t=7601988.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 37 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 221/2617: t=7603000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 40 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 222/2617: t=7604000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 44 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 223/2617: t=7605000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 46 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 224/2617: t=7606000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 50 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 2 seconds
Output 225/2617: t=7607000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 52 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 226/2617: t=7608000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 55 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 227/2617: t=7609000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 17 hours, 58 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 228/2617: t=7610000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 1 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 229/2617: t=7611000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 3 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 230/2617: t=7612000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 5 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 231/2617: t=7613000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 8 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 232/2617: t=7614000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 10 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 233/2617: t=7615000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 13 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 234/2617: t=7616000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 15 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 235/2617: t=7617000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 17 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 236/2617: t=7618000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 20 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 237/2617: t=7619000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 21 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 238/2617: t=7620000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 24 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 239/2617: t=7621000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 26 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 240/2617: t=7622000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 28 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 241/2617: t=7623000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 30 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 242/2617: t=7624000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 33 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 243/2617: t=7625000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 35 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 244/2617: t=7626000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 37 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 245/2617: t=7627000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 39 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 246/2617: t=7628000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 41 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 247/2617: t=7629000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 43 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 248/2617: t=7630000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 44 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 249/2617: t=7631000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 46 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 250/2617: t=7632000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 48 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 251/2617: t=7633000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 51 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 252/2617: t=7634000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 52 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 253/2617: t=7635000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 54 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 254/2617: t=7636000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 56 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 255/2617: t=7637000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 57 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 256/2617: t=7638000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 18 hours, 58 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 257/2617: t=7639000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 24 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 258/2617: t=7640000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 1 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 259/2617: t=7641000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 3 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 260/2617: t=7642000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 4 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 261/2617: t=7643000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 6 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 262/2617: t=7644000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 7 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 263/2617: t=7645000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 9 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 264/2617: t=7646000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 10 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 265/2617: t=7647000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 11 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 266/2617: t=7648000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 14 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 267/2617: t=7649000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 16 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 268/2617: t=7650000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 18 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 269/2617: t=7651000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 19 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 270/2617: t=7652000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 20 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 271/2617: t=7653000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 22 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 272/2617: t=7654000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 23 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 273/2617: t=7655000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 24 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 274/2617: t=7656000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 25 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 275/2617: t=7657000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 27 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 276/2617: t=7658000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 28 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 277/2617: t=7659000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 29 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 278/2617: t=7660000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 30 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 279/2617: t=7661000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 32 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 280/2617: t=7662000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 33 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 281/2617: t=7663000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 34 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 282/2617: t=7664000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 36 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 283/2617: t=7665000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 37 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 284/2617: t=7666000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 38 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 285/2617: t=7667000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 39 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 286/2617: t=7668000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 40 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 287/2617: t=7669000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 42 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 288/2617: t=7670000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 43 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 289/2617: t=7671000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 44 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 290/2617: t=7672000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 46 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 291/2617: t=7673000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 47 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 292/2617: t=7674000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 49 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 293/2617: t=7675000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 50 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 294/2617: t=7676000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 52 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 295/2617: t=7677000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 53 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 296/2617: t=7678000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 55 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 297/2617: t=7679000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 56 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 298/2617: t=7680000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 57 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 299/2617: t=7681000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 19 hours, 59 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 300/2617: t=7682000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 301/2617: t=7683000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 1 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 302/2617: t=7684000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 3 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 303/2617: t=7685000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 4 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 304/2617: t=7686000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 6 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 305/2617: t=7687000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 8 minutes
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 306/2617: t=7688000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 8 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 307/2617: t=7689000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 10 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 308/2617: t=7690000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 11 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 309/2617: t=7691000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 12 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 310/2617: t=7692000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 13 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 8 seconds
Output 311/2617: t=7693000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 14 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 312/2617: t=7694000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 15 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 313/2617: t=7695000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 16 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 314/2617: t=7696000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 17 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 315/2617: t=7697000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 18 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 316/2617: t=7698000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 19 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 317/2617: t=7699000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 20 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 318/2617: t=7700000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 319/2617: t=7701000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 22 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 320/2617: t=7702000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 24 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 321/2617: t=7703000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 25 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 322/2617: t=7704000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 26 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 323/2617: t=7705000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 28 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 324/2617: t=7706000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 29 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 325/2617: t=7707000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 30 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 326/2617: t=7708000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 31 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 327/2617: t=7709000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 32 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 328/2617: t=7710000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 32 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 329/2617: t=7711000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 32 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 330/2617: t=7712000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 33 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 331/2617: t=7713000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 33 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 332/2617: t=7714000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 34 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 333/2617: t=7715000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 35 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 334/2617: t=7716000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 35 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 335/2617: t=7717000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 36 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 336/2617: t=7718000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 37 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 337/2617: t=7719000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 38 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 338/2617: t=7720000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 339/2617: t=7721000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 40 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 340/2617: t=7722000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 40 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 341/2617: t=7723000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 342/2617: t=7724000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 343/2617: t=7725000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 344/2617: t=7726000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 345/2617: t=7727000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 346/2617: t=7728000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 347/2617: t=7729000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 348/2617: t=7730000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 349/2617: t=7731000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 350/2617: t=7732000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 351/2617: t=7733000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 352/2617: t=7734000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 353/2617: t=7735000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 354/2617: t=7736000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 355/2617: t=7737000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 356/2617: t=7738000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 357/2617: t=7739000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 48 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 358/2617: t=7740000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 49 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 359/2617: t=7741000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 49 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 360/2617: t=7742000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 361/2617: t=7743000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 362/2617: t=7744000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 363/2617: t=7745000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 364/2617: t=7746000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 365/2617: t=7747000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 51 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 366/2617: t=7748000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 367/2617: t=7749000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 368/2617: t=7750000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 369/2617: t=7751000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 370/2617: t=7752000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 53 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 371/2617: t=7753000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 53 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 372/2617: t=7754000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 373/2617: t=7755000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 374/2617: t=7756000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 375/2617: t=7757000.0 yr, dE/E0=3.68e-07, N=1764
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1463
Remaining particles: 1763
Output 376/2617: t=7757135.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 377/2617: t=7759000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 378/2617: t=7760000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 379/2617: t=7761000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 380/2617: t=7762000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 381/2617: t=7763000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 382/2617: t=7764000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 383/2617: t=7765000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 384/2617: t=7766000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 51 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 385/2617: t=7767000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 386/2617: t=7768000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 387/2617: t=7769000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 388/2617: t=7770000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 389/2617: t=7771000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 390/2617: t=7772000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 53 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 391/2617: t=7773000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 392/2617: t=7774000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 393/2617: t=7775000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 394/2617: t=7776000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 52 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 395/2617: t=7777000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 51 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 396/2617: t=7778000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 51 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 397/2617: t=7779000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 51 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 398/2617: t=7780000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 399/2617: t=7781000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 400/2617: t=7782000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 401/2617: t=7783000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 402/2617: t=7784000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 50 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 403/2617: t=7785000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 49 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 404/2617: t=7786000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 49 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 405/2617: t=7787000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 49 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 406/2617: t=7788000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 48 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 407/2617: t=7789000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 48 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 408/2617: t=7790000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 409/2617: t=7791000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 410/2617: t=7792000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 411/2617: t=7793000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 412/2617: t=7794000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 413/2617: t=7795000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 47 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 414/2617: t=7796000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 415/2617: t=7797000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 416/2617: t=7798000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 417/2617: t=7799000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 418/2617: t=7800000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 419/2617: t=7801000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 45 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 420/2617: t=7802000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 421/2617: t=7803000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 422/2617: t=7804000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 44 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 423/2617: t=7805000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 424/2617: t=7806000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 425/2617: t=7807000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 43 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 426/2617: t=7808000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 427/2617: t=7809000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 428/2617: t=7810000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 42 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 429/2617: t=7811000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 430/2617: t=7812000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 431/2617: t=7813000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 432/2617: t=7814000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 433/2617: t=7815000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 41 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 434/2617: t=7816000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 40 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 435/2617: t=7817000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 40 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 436/2617: t=7818000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 437/2617: t=7819000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 438/2617: t=7820000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 439/2617: t=7821000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 440/2617: t=7822000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 441/2617: t=7823000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 39 minutes
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 442/2617: t=7824000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 38 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 443/2617: t=7825000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 38 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 444/2617: t=7826000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 37 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 445/2617: t=7827000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 36 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 446/2617: t=7828000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 36 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 447/2617: t=7829000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 36 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 448/2617: t=7830000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 35 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 449/2617: t=7831000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 35 minutes
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 450/2617: t=7832000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 34 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 451/2617: t=7833000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 33 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 452/2617: t=7834000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 33 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 453/2617: t=7835000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 33 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 454/2617: t=7836000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 32 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 455/2617: t=7837000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 32 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 456/2617: t=7838000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 31 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 457/2617: t=7839000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 31 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 458/2617: t=7840000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 30 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 459/2617: t=7841000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 30 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 460/2617: t=7842000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 30 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 461/2617: t=7843000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 29 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 462/2617: t=7844000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 29 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 463/2617: t=7845000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 29 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 464/2617: t=7846000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 29 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 465/2617: t=7847000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 28 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 466/2617: t=7848000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 28 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 467/2617: t=7849000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 27 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 468/2617: t=7850000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 27 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 469/2617: t=7851000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 27 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 470/2617: t=7852000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 27 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 471/2617: t=7853000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 27 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 472/2617: t=7854000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 26 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 473/2617: t=7855000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 25 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 474/2617: t=7856000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 25 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 475/2617: t=7857000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 24 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 476/2617: t=7858000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 24 minutes
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 477/2617: t=7859000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 23 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 478/2617: t=7860000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 23 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 479/2617: t=7861000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 23 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 480/2617: t=7862000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 22 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 481/2617: t=7863000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 22 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 482/2617: t=7864000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 22 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 483/2617: t=7865000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 484/2617: t=7866000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 485/2617: t=7867000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 486/2617: t=7868000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 487/2617: t=7869000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 21 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 488/2617: t=7870000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 20 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 489/2617: t=7871000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 20 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 490/2617: t=7872000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 19 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 491/2617: t=7873000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 19 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 492/2617: t=7874000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 18 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 493/2617: t=7875000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 18 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 494/2617: t=7876000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 17 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 495/2617: t=7877000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 17 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 496/2617: t=7878000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 17 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 497/2617: t=7879000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 17 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 498/2617: t=7880000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 16 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 499/2617: t=7881000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 16 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 500/2617: t=7882000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 16 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 501/2617: t=7883000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 15 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 502/2617: t=7884000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 14 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 503/2617: t=7885000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 14 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 504/2617: t=7886000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 13 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 505/2617: t=7887000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 13 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 506/2617: t=7888000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 12 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 507/2617: t=7889000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 12 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 508/2617: t=7890000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 11 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 509/2617: t=7891000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 11 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 510/2617: t=7892000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 10 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 511/2617: t=7893000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 10 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 512/2617: t=7894000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 10 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 513/2617: t=7895000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 9 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 514/2617: t=7896000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 8 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 515/2617: t=7897000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 8 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 516/2617: t=7898000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 7 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 517/2617: t=7899000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 7 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 518/2617: t=7900000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 7 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 519/2617: t=7901000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 6 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 520/2617: t=7902000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 5 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 521/2617: t=7903000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 4 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 522/2617: t=7904000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 4 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 523/2617: t=7905000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 3 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 524/2617: t=7906000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 2 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 525/2617: t=7907000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 2 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 526/2617: t=7908000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 1 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 527/2617: t=7909000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 20 hours, 46 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 528/2617: t=7910000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 59 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 529/2617: t=7911000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 59 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 530/2617: t=7912000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 58 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 531/2617: t=7913000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 57 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 532/2617: t=7914000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 56 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 533/2617: t=7915000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 55 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 534/2617: t=7916000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 55 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 535/2617: t=7917000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 54 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 536/2617: t=7918000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 53 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 537/2617: t=7919000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 52 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 538/2617: t=7920000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 51 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 539/2617: t=7921000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 51 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 540/2617: t=7922000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 50 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 541/2617: t=7923000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 49 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 542/2617: t=7924000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 48 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 543/2617: t=7925000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 47 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 544/2617: t=7926000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 46 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 545/2617: t=7927000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 45 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 546/2617: t=7928000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 44 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 547/2617: t=7929000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 44 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 548/2617: t=7930000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 43 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 549/2617: t=7931000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 42 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 550/2617: t=7932000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 41 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 551/2617: t=7933000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 40 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 552/2617: t=7934000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 39 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 553/2617: t=7935000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 38 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 554/2617: t=7936000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 37 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 555/2617: t=7937000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 36 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 556/2617: t=7938000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 35 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 557/2617: t=7939000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 34 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 558/2617: t=7940000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 33 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 559/2617: t=7941000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 32 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 560/2617: t=7942000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 31 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 561/2617: t=7943000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 30 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 562/2617: t=7944000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 30 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 563/2617: t=7945000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 28 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 564/2617: t=7946000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 27 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 565/2617: t=7947000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 26 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 566/2617: t=7948000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 25 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 567/2617: t=7949000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 24 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 568/2617: t=7950000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 24 minutes
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 569/2617: t=7951000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 23 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 570/2617: t=7952000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 22 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 571/2617: t=7953000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 21 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 572/2617: t=7954000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 20 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 573/2617: t=7955000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 19 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 574/2617: t=7956000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 18 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 575/2617: t=7957000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 17 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 576/2617: t=7958000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 16 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 577/2617: t=7959000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 15 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 578/2617: t=7960000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 14 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 579/2617: t=7961000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 13 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 580/2617: t=7962000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 12 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 581/2617: t=7963000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 11 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 582/2617: t=7964000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 9 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 583/2617: t=7965000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 8 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 584/2617: t=7966000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 7 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 585/2617: t=7967000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 6 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 586/2617: t=7968000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 6 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 587/2617: t=7969000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 5 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 588/2617: t=7970000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 4 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 589/2617: t=7971000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 3 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 590/2617: t=7972000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 2 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 591/2617: t=7973000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 1 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 592/2617: t=7974000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 19 hours, 8 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 593/2617: t=7975000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 59 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 594/2617: t=7976000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 58 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 595/2617: t=7977000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 56 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 596/2617: t=7978000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 55 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 597/2617: t=7979000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 54 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 598/2617: t=7980000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 53 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 599/2617: t=7981000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 52 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 600/2617: t=7982000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 52 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 601/2617: t=7983000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 51 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 602/2617: t=7984000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 50 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 603/2617: t=7985000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 49 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 604/2617: t=7986000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 48 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 605/2617: t=7987000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 47 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 606/2617: t=7988000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 46 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 607/2617: t=7989000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 46 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 608/2617: t=7990000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 45 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 609/2617: t=7991000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 44 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 610/2617: t=7992000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 43 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 611/2617: t=7993000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 42 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 612/2617: t=7994000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 41 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 613/2617: t=7995000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 40 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 614/2617: t=7996000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 39 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 615/2617: t=7997000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 39 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 616/2617: t=7998000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 38 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 617/2617: t=7999000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 37 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 618/2617: t=8000000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 36 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 619/2617: t=8001000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 35 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 620/2617: t=8002000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 34 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 621/2617: t=8003000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 33 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 622/2617: t=8004000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 32 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 623/2617: t=8005000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 31 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 624/2617: t=8006000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 31 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 625/2617: t=8007000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 30 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 626/2617: t=8008000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 29 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 627/2617: t=8009000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 28 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 628/2617: t=8010000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 27 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 629/2617: t=8011000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 26 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 630/2617: t=8012000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 25 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 631/2617: t=8013000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 24 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 632/2617: t=8014000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 24 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 633/2617: t=8015000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 23 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 634/2617: t=8016000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 22 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 635/2617: t=8017000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 21 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 636/2617: t=8018000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 21 minutes
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 637/2617: t=8019000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 20 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 638/2617: t=8020000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 19 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 639/2617: t=8021000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 18 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 640/2617: t=8022000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 17 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 641/2617: t=8023000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 16 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 642/2617: t=8024000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 15 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 643/2617: t=8025000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 14 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 644/2617: t=8026000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 14 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 645/2617: t=8027000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 13 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 646/2617: t=8028000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 12 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 647/2617: t=8029000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 12 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 648/2617: t=8030000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 11 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 649/2617: t=8031000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 10 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 650/2617: t=8032000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 9 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 651/2617: t=8033000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 8 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 652/2617: t=8034000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 7 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 653/2617: t=8035000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 6 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 654/2617: t=8036000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 6 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 655/2617: t=8037000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 5 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 656/2617: t=8038000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 4 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 657/2617: t=8039000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 3 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 658/2617: t=8040000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 2 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 659/2617: t=8041000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 2 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 660/2617: t=8042000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 1 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 661/2617: t=8043000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 18 hours, 30 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 662/2617: t=8044000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 59 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 663/2617: t=8045000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 58 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 664/2617: t=8046000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 57 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 665/2617: t=8047000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 56 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 666/2617: t=8048000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 56 minutes
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 667/2617: t=8049000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 54 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 668/2617: t=8050000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 54 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 669/2617: t=8051000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 53 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 670/2617: t=8052000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 52 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 671/2617: t=8053000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 51 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 672/2617: t=8054000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 50 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 673/2617: t=8055000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 49 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 674/2617: t=8056000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 48 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 675/2617: t=8057000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 47 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 676/2617: t=8058000.0 yr, dE/E0=3.68e-07, N=1763
  Estimated time remaining to complete simulation: 1 days, 17 hours, 46 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 444
Remaining particles: 1762
Output 677/2617: t=8058078.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 41 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 678/2617: t=8060000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 44 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 679/2617: t=8061000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 43 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 680/2617: t=8062000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 42 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 681/2617: t=8063000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 41 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 682/2617: t=8064000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 40 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 683/2617: t=8065000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 39 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 684/2617: t=8066000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 38 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 685/2617: t=8067000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 37 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 686/2617: t=8068000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 36 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 687/2617: t=8069000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 35 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 688/2617: t=8070000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 34 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 689/2617: t=8071000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 33 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 690/2617: t=8072000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 32 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 691/2617: t=8073000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 31 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 692/2617: t=8074000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 30 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 693/2617: t=8075000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 29 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 694/2617: t=8076000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 28 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 695/2617: t=8077000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 27 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 696/2617: t=8078000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 26 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 697/2617: t=8079000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 25 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 698/2617: t=8080000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 24 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 699/2617: t=8081000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 23 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 700/2617: t=8082000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 22 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 701/2617: t=8083000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 21 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 702/2617: t=8084000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 20 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 703/2617: t=8085000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 19 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 704/2617: t=8086000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 18 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 705/2617: t=8087000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 17 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 706/2617: t=8088000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 16 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 707/2617: t=8089000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 15 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 708/2617: t=8090000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 13 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 709/2617: t=8091000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 12 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 710/2617: t=8092000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 11 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 711/2617: t=8093000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 10 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 712/2617: t=8094000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 9 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 713/2617: t=8095000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 8 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 714/2617: t=8096000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 7 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 715/2617: t=8097000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 6 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 716/2617: t=8098000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 5 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 717/2617: t=8099000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 3 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 718/2617: t=8100000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 2 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 719/2617: t=8101000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 1 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 720/2617: t=8102000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 17 hours, 41 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 721/2617: t=8103000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 59 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 722/2617: t=8104000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 58 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 723/2617: t=8105000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 57 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 724/2617: t=8106000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 56 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 725/2617: t=8107000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 55 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 726/2617: t=8108000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 54 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 727/2617: t=8109000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 53 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 728/2617: t=8110000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 51 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 729/2617: t=8111000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 50 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 730/2617: t=8112000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 49 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 731/2617: t=8113000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 48 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 732/2617: t=8114000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 46 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 733/2617: t=8115000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 45 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 734/2617: t=8116000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 45 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 735/2617: t=8117000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 44 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 736/2617: t=8118000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 42 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 737/2617: t=8119000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 41 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 738/2617: t=8120000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 40 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 739/2617: t=8121000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 39 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 740/2617: t=8122000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 38 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 741/2617: t=8123000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 36 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 742/2617: t=8124000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 35 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 743/2617: t=8125000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 34 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 744/2617: t=8126000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 33 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 745/2617: t=8127000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 31 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 746/2617: t=8128000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 30 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 747/2617: t=8129000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 29 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 748/2617: t=8130000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 28 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 749/2617: t=8131000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 27 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 750/2617: t=8132000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 26 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 751/2617: t=8133000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 24 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 752/2617: t=8134000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 23 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 753/2617: t=8135000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 22 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 754/2617: t=8136000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 21 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 755/2617: t=8137000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 20 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 756/2617: t=8138000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 19 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 757/2617: t=8139000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 18 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 758/2617: t=8140000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 16 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 759/2617: t=8141000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 15 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 760/2617: t=8142000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 14 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 761/2617: t=8143000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 13 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 762/2617: t=8144000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 12 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 763/2617: t=8145000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 11 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 764/2617: t=8146000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 10 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 765/2617: t=8147000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 9 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 766/2617: t=8148000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 8 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 767/2617: t=8149000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 6 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 768/2617: t=8150000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 6 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 769/2617: t=8151000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 5 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 770/2617: t=8152000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 3 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 771/2617: t=8153000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 2 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 772/2617: t=8154000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 1 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 773/2617: t=8155000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 16 hours, 32 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 774/2617: t=8156000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 59 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 775/2617: t=8157000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 58 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 776/2617: t=8158000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 57 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 777/2617: t=8159000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 55 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 778/2617: t=8160000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 54 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 779/2617: t=8161000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 53 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 780/2617: t=8162000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 52 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 781/2617: t=8163000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 51 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 782/2617: t=8164000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 50 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 783/2617: t=8165000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 49 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 784/2617: t=8166000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 48 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 785/2617: t=8167000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 47 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 786/2617: t=8168000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 45 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 787/2617: t=8169000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 44 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 788/2617: t=8170000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 43 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 789/2617: t=8171000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 42 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 790/2617: t=8172000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 41 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 791/2617: t=8173000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 40 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 792/2617: t=8174000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 39 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 793/2617: t=8175000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 37 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 794/2617: t=8176000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 36 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 795/2617: t=8177000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 35 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 796/2617: t=8178000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 34 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 797/2617: t=8179000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 33 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 798/2617: t=8180000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 32 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 799/2617: t=8181000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 31 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 800/2617: t=8182000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 30 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 801/2617: t=8183000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 29 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 802/2617: t=8184000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 28 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 803/2617: t=8185000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 26 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 804/2617: t=8186000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 25 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 805/2617: t=8187000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 24 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 806/2617: t=8188000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 23 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 807/2617: t=8189000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 22 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 808/2617: t=8190000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 21 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 809/2617: t=8191000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 20 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 810/2617: t=8192000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 19 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 811/2617: t=8193000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 18 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 812/2617: t=8194000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 17 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 813/2617: t=8195000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 16 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 814/2617: t=8196000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 15 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 815/2617: t=8197000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 13 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 816/2617: t=8198000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 13 minutes
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 817/2617: t=8199000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 11 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 818/2617: t=8200000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 10 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 819/2617: t=8201000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 9 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 820/2617: t=8202000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 8 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 821/2617: t=8203000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 7 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 822/2617: t=8204000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 6 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 823/2617: t=8205000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 5 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 824/2617: t=8206000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 4 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 825/2617: t=8207000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 3 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 826/2617: t=8208000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 2 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 827/2617: t=8209000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 15 hours, 1 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 828/2617: t=8210000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 59 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 829/2617: t=8211000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 58 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 830/2617: t=8212000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 57 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 831/2617: t=8213000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 56 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 832/2617: t=8214000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 55 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 833/2617: t=8215000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 54 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 834/2617: t=8216000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 53 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 835/2617: t=8217000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 52 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 836/2617: t=8218000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 51 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 837/2617: t=8219000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 50 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 838/2617: t=8220000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 49 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 839/2617: t=8221000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 48 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 840/2617: t=8222000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 46 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 841/2617: t=8223000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 45 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 842/2617: t=8224000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 44 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 843/2617: t=8225000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 43 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 844/2617: t=8226000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 42 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 845/2617: t=8227000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 41 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 846/2617: t=8228000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 40 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 847/2617: t=8229000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 39 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 848/2617: t=8230000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 37 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 849/2617: t=8231000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 36 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 850/2617: t=8232000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 35 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 851/2617: t=8233000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 34 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 852/2617: t=8234000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 33 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 853/2617: t=8235000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 32 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 854/2617: t=8236000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 30 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 855/2617: t=8237000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 29 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 856/2617: t=8238000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 28 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 857/2617: t=8239000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 27 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 858/2617: t=8240000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 26 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 859/2617: t=8241000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 25 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 860/2617: t=8242000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 23 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 861/2617: t=8243000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 22 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 862/2617: t=8244000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 21 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 863/2617: t=8245000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 20 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 864/2617: t=8246000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 18 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 865/2617: t=8247000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 17 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 866/2617: t=8248000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 16 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 867/2617: t=8249000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 15 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 868/2617: t=8250000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 13 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 869/2617: t=8251000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 12 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 870/2617: t=8252000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 11 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 871/2617: t=8253000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 10 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 872/2617: t=8254000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 9 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 873/2617: t=8255000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 7 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 874/2617: t=8256000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 6 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 875/2617: t=8257000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 5 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 876/2617: t=8258000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 4 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 877/2617: t=8259000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 3 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 878/2617: t=8260000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 1 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 879/2617: t=8261000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 14 hours, 25 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 880/2617: t=8262000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 59 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 881/2617: t=8263000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 57 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 882/2617: t=8264000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 56 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 883/2617: t=8265000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 55 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 884/2617: t=8266000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 54 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 885/2617: t=8267000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 52 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 886/2617: t=8268000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 51 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 887/2617: t=8269000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 50 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 888/2617: t=8270000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 49 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 889/2617: t=8271000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 47 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 890/2617: t=8272000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 46 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 891/2617: t=8273000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 45 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 892/2617: t=8274000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 44 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 893/2617: t=8275000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 42 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 894/2617: t=8276000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 41 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 895/2617: t=8277000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 40 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 896/2617: t=8278000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 39 minutes
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 897/2617: t=8279000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 37 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 898/2617: t=8280000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 36 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 899/2617: t=8281000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 35 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 900/2617: t=8282000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 34 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 901/2617: t=8283000.0 yr, dE/E0=4.75e-07, N=1762
  Estimated time remaining to complete simulation: 1 days, 13 hours, 32 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1087
Remaining particles: 1761
Output 902/2617: t=8283276.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 29 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 903/2617: t=8285000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 30 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 904/2617: t=8286000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 28 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 905/2617: t=8287000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 27 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 906/2617: t=8288000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 26 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 907/2617: t=8289000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 24 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 908/2617: t=8290000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 23 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 909/2617: t=8291000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 22 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 910/2617: t=8292000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 21 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 911/2617: t=8293000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 19 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 912/2617: t=8294000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 18 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 913/2617: t=8295000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 17 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 914/2617: t=8296000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 15 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 915/2617: t=8297000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 14 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 916/2617: t=8298000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 13 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 917/2617: t=8299000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 11 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 918/2617: t=8300000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 10 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 919/2617: t=8301000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 9 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 920/2617: t=8302000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 8 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 921/2617: t=8303000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 6 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 922/2617: t=8304000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 5 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 923/2617: t=8305000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 4 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 924/2617: t=8306000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 3 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 925/2617: t=8307000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 1 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 926/2617: t=8308000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 13 hours, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 927/2617: t=8309000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 59 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 928/2617: t=8310000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 58 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 929/2617: t=8311000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 56 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 930/2617: t=8312000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 55 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 931/2617: t=8313000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 54 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 932/2617: t=8314000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 53 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 933/2617: t=8315000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 52 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 934/2617: t=8316000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 50 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 935/2617: t=8317000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 49 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 936/2617: t=8318000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 48 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 937/2617: t=8319000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 47 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 938/2617: t=8320000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 45 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 939/2617: t=8321000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 44 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 940/2617: t=8322000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 43 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 941/2617: t=8323000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 42 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 942/2617: t=8324000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 40 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 943/2617: t=8325000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 39 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 944/2617: t=8326000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 38 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 945/2617: t=8327000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 37 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 946/2617: t=8328000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 35 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 947/2617: t=8329000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 34 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 948/2617: t=8330000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 33 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 949/2617: t=8331000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 32 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 950/2617: t=8332000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 31 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 951/2617: t=8333000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 29 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 952/2617: t=8334000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 28 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 953/2617: t=8335000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 27 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 954/2617: t=8336000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 26 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 955/2617: t=8337000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 24 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 956/2617: t=8338000.0 yr, dE/E0=4.75e-07, N=1761
  Estimated time remaining to complete simulation: 1 days, 12 hours, 23 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1000
Remaining particles: 1760
Output 957/2617: t=8338203.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 20 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 958/2617: t=8340000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 21 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 959/2617: t=8341000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 20 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 960/2617: t=8342000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 18 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 961/2617: t=8343000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 17 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 962/2617: t=8344000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 16 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 963/2617: t=8345000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 15 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 964/2617: t=8346000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 14 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 965/2617: t=8347000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 12 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 966/2617: t=8348000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 11 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 967/2617: t=8349000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 10 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 968/2617: t=8350000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 9 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 969/2617: t=8351000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 8 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 970/2617: t=8352000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 6 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 971/2617: t=8353000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 5 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 972/2617: t=8354000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 4 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 973/2617: t=8355000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 3 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 974/2617: t=8356000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 2 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 975/2617: t=8357000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 1 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 976/2617: t=8358000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 12 hours, 22 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 977/2617: t=8359000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 59 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 978/2617: t=8360000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 58 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 979/2617: t=8361000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 56 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 980/2617: t=8362000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 55 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 981/2617: t=8363000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 54 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 982/2617: t=8364000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 53 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 983/2617: t=8365000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 52 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 984/2617: t=8366000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 51 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 985/2617: t=8367000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 50 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 986/2617: t=8368000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 48 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 987/2617: t=8369000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 47 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 988/2617: t=8370000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 46 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 989/2617: t=8371000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 45 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 990/2617: t=8372000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 44 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 991/2617: t=8373000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 43 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 992/2617: t=8374000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 42 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 993/2617: t=8375000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 40 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 994/2617: t=8376000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 39 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 995/2617: t=8377000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 38 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 996/2617: t=8378000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 37 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 997/2617: t=8379000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 36 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 998/2617: t=8380000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 34 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 999/2617: t=8381000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 33 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1000/2617: t=8382000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 32 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1001/2617: t=8383000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 31 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1002/2617: t=8384000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 30 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1003/2617: t=8385000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 29 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1004/2617: t=8386000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 28 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1005/2617: t=8387000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 26 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1006/2617: t=8388000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 25 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1007/2617: t=8389000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 24 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1008/2617: t=8390000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 23 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1009/2617: t=8391000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 21 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1010/2617: t=8392000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 20 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1011/2617: t=8393000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 19 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1012/2617: t=8394000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 18 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1013/2617: t=8395000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 17 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1014/2617: t=8396000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 16 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1015/2617: t=8397000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 14 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1016/2617: t=8398000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 13 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1017/2617: t=8399000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 12 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1018/2617: t=8400000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 11 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1019/2617: t=8401000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 9 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1020/2617: t=8402000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 8 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1021/2617: t=8403000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 7 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1022/2617: t=8404000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 6 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1023/2617: t=8405000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 4 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1024/2617: t=8406000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 3 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1025/2617: t=8407000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 2 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1026/2617: t=8408000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 1 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1027/2617: t=8409000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 11 hours, 6 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1028/2617: t=8410000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 58 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1029/2617: t=8411000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 57 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1030/2617: t=8412000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 56 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1031/2617: t=8413000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 55 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1032/2617: t=8414000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 53 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1033/2617: t=8415000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 52 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1034/2617: t=8416000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 51 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1035/2617: t=8417000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 50 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1036/2617: t=8418000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 48 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1037/2617: t=8419000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 47 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1038/2617: t=8420000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 46 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1039/2617: t=8421000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 45 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1040/2617: t=8422000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 43 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1041/2617: t=8423000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 42 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1042/2617: t=8424000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 41 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1043/2617: t=8425000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 40 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1044/2617: t=8426000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 38 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1045/2617: t=8427000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 37 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1046/2617: t=8428000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 36 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1047/2617: t=8429000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 35 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1048/2617: t=8430000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 33 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1049/2617: t=8431000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 32 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1050/2617: t=8432000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 31 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1051/2617: t=8433000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 30 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1052/2617: t=8434000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 28 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1053/2617: t=8435000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 27 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1054/2617: t=8436000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 26 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1055/2617: t=8437000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 25 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1056/2617: t=8438000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 23 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1057/2617: t=8439000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 22 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1058/2617: t=8440000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 21 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1059/2617: t=8441000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 20 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1060/2617: t=8442000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 18 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1061/2617: t=8443000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 17 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1062/2617: t=8444000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 16 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1063/2617: t=8445000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 14 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1064/2617: t=8446000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 13 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1065/2617: t=8447000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 12 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1066/2617: t=8448000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 11 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1067/2617: t=8449000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 9 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1068/2617: t=8450000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 8 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1069/2617: t=8451000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 7 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1070/2617: t=8452000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 6 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1071/2617: t=8453000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 4 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1072/2617: t=8454000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 3 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1073/2617: t=8455000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 2 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1074/2617: t=8456000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 10 hours, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1075/2617: t=8457000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 59 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1076/2617: t=8458000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 58 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1077/2617: t=8459000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 56 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1078/2617: t=8460000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 55 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1079/2617: t=8461000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 54 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1080/2617: t=8462000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 52 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1081/2617: t=8463000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 51 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1082/2617: t=8464000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 50 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1083/2617: t=8465000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 48 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1084/2617: t=8466000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 47 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1085/2617: t=8467000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 46 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1086/2617: t=8468000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 44 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1087/2617: t=8469000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 43 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1088/2617: t=8470000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 42 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1089/2617: t=8471000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 41 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1090/2617: t=8472000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 39 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1091/2617: t=8473000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 38 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1092/2617: t=8474000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 37 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1093/2617: t=8475000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 36 minutes
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1094/2617: t=8476000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 34 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1095/2617: t=8477000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 33 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1096/2617: t=8478000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 32 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1097/2617: t=8479000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 30 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1098/2617: t=8480000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 29 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1099/2617: t=8481000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 28 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1100/2617: t=8482000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 27 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1101/2617: t=8483000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 25 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1102/2617: t=8484000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 24 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1103/2617: t=8485000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 23 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1104/2617: t=8486000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 21 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1105/2617: t=8487000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 20 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1106/2617: t=8488000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 19 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1107/2617: t=8489000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 18 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1108/2617: t=8490000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 16 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1109/2617: t=8491000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 15 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1110/2617: t=8492000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 14 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1111/2617: t=8493000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 13 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1112/2617: t=8494000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 12 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1113/2617: t=8495000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 10 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1114/2617: t=8496000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 9 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1115/2617: t=8497000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 8 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1116/2617: t=8498000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 7 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1117/2617: t=8499000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 5 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1118/2617: t=8500000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 4 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1119/2617: t=8501000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 3 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1120/2617: t=8502000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 2 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1121/2617: t=8503000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 9 hours, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1122/2617: t=8504000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 59 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1123/2617: t=8505000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 58 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1124/2617: t=8506000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 57 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1125/2617: t=8507000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 56 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1126/2617: t=8508000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 54 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1127/2617: t=8509000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 53 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1128/2617: t=8510000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 52 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1129/2617: t=8511000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 50 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1130/2617: t=8512000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 49 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1131/2617: t=8513000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 48 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1132/2617: t=8514000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 47 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1133/2617: t=8515000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 45 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1134/2617: t=8516000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 44 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1135/2617: t=8517000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 43 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1136/2617: t=8518000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 42 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1137/2617: t=8519000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 41 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1138/2617: t=8520000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 40 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1139/2617: t=8521000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 38 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1140/2617: t=8522000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 37 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1141/2617: t=8523000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 36 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1142/2617: t=8524000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 35 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1143/2617: t=8525000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 33 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1144/2617: t=8526000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 32 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1145/2617: t=8527000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 31 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1146/2617: t=8528000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 30 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1147/2617: t=8529000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 29 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1148/2617: t=8530000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 27 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1149/2617: t=8531000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 26 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1150/2617: t=8532000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 25 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1151/2617: t=8533000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 24 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1152/2617: t=8534000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 22 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1153/2617: t=8535000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 21 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1154/2617: t=8536000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 20 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1155/2617: t=8537000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 19 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1156/2617: t=8538000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 17 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1157/2617: t=8539000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 16 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1158/2617: t=8540000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 15 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1159/2617: t=8541000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 14 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1160/2617: t=8542000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 13 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1161/2617: t=8543000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 11 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1162/2617: t=8544000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 10 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1163/2617: t=8545000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 9 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1164/2617: t=8546000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 8 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1165/2617: t=8547000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 7 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1166/2617: t=8548000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 6 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1167/2617: t=8549000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 4 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1168/2617: t=8550000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 3 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1169/2617: t=8551000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 2 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1170/2617: t=8552000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 8 hours, 1 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1171/2617: t=8553000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 59 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1172/2617: t=8554000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 58 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1173/2617: t=8555000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 57 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1174/2617: t=8556000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 56 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1175/2617: t=8557000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 55 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1176/2617: t=8558000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 53 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1177/2617: t=8559000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 52 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1178/2617: t=8560000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 51 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1179/2617: t=8561000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 50 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1180/2617: t=8562000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 48 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1181/2617: t=8563000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 47 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1182/2617: t=8564000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 46 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1183/2617: t=8565000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 45 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1184/2617: t=8566000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 44 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1185/2617: t=8567000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 42 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1186/2617: t=8568000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 41 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1187/2617: t=8569000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 40 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1188/2617: t=8570000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 38 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1189/2617: t=8571000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 37 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1190/2617: t=8572000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 36 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1191/2617: t=8573000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 35 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1192/2617: t=8574000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 34 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1193/2617: t=8575000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 32 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1194/2617: t=8576000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 31 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1195/2617: t=8577000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 30 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1196/2617: t=8578000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 29 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1197/2617: t=8579000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 27 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1198/2617: t=8580000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 26 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1199/2617: t=8581000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 25 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1200/2617: t=8582000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 24 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1201/2617: t=8583000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 22 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1202/2617: t=8584000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 21 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1203/2617: t=8585000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 20 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1204/2617: t=8586000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 18 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1205/2617: t=8587000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 17 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1206/2617: t=8588000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 16 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1207/2617: t=8589000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 15 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1208/2617: t=8590000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 13 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1209/2617: t=8591000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 12 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1210/2617: t=8592000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 11 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1211/2617: t=8593000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 10 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1212/2617: t=8594000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 8 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1213/2617: t=8595000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 7 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1214/2617: t=8596000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 6 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1215/2617: t=8597000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 4 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1216/2617: t=8598000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 3 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1217/2617: t=8599000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 2 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1218/2617: t=8600000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 7 hours, 1 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1219/2617: t=8601000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 59 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1220/2617: t=8602000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 58 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1221/2617: t=8603000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 57 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1222/2617: t=8604000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 55 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1223/2617: t=8605000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 54 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1224/2617: t=8606000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 53 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1225/2617: t=8607000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 51 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1226/2617: t=8608000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 50 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1227/2617: t=8609000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 49 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1228/2617: t=8610000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 48 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1229/2617: t=8611000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 46 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1230/2617: t=8612000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 45 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1231/2617: t=8613000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 44 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1232/2617: t=8614000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 42 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1233/2617: t=8615000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 41 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1234/2617: t=8616000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 40 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1235/2617: t=8617000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 38 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1236/2617: t=8618000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 37 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1237/2617: t=8619000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 36 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1238/2617: t=8620000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 35 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1239/2617: t=8621000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 33 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1240/2617: t=8622000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 32 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1241/2617: t=8623000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 31 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1242/2617: t=8624000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 29 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1243/2617: t=8625000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 28 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1244/2617: t=8626000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 26 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1245/2617: t=8627000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 25 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1246/2617: t=8628000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 24 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1247/2617: t=8629000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 22 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1248/2617: t=8630000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 21 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1249/2617: t=8631000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 20 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1250/2617: t=8632000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 19 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1251/2617: t=8633000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 17 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1252/2617: t=8634000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 16 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1253/2617: t=8635000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 15 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1254/2617: t=8636000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 13 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1255/2617: t=8637000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 12 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1256/2617: t=8638000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 11 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1257/2617: t=8639000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 9 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1258/2617: t=8640000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 8 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1259/2617: t=8641000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 7 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1260/2617: t=8642000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 5 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1261/2617: t=8643000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 4 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1262/2617: t=8644000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 3 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1263/2617: t=8645000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 1 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1264/2617: t=8646000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 6 hours, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1265/2617: t=8647000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 59 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1266/2617: t=8648000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 58 minutes
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1267/2617: t=8649000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 56 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1268/2617: t=8650000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 55 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1269/2617: t=8651000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 54 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1270/2617: t=8652000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 52 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1271/2617: t=8653000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 51 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1272/2617: t=8654000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 50 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1273/2617: t=8655000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 48 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1274/2617: t=8656000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 47 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1275/2617: t=8657000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 46 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1276/2617: t=8658000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 44 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1277/2617: t=8659000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 43 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1278/2617: t=8660000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 42 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1279/2617: t=8661000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 40 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1280/2617: t=8662000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 39 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1281/2617: t=8663000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 38 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1282/2617: t=8664000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 36 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1283/2617: t=8665000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 35 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1284/2617: t=8666000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 33 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1285/2617: t=8667000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 32 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1286/2617: t=8668000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 31 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1287/2617: t=8669000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 29 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1288/2617: t=8670000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 28 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1289/2617: t=8671000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 27 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1290/2617: t=8672000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 26 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1291/2617: t=8673000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 24 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1292/2617: t=8674000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 23 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1293/2617: t=8675000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 22 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1294/2617: t=8676000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 20 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1295/2617: t=8677000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 19 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1296/2617: t=8678000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 18 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1297/2617: t=8679000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 16 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1298/2617: t=8680000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 15 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1299/2617: t=8681000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 14 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1300/2617: t=8682000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 13 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1301/2617: t=8683000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 11 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1302/2617: t=8684000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 10 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1303/2617: t=8685000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 9 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1304/2617: t=8686000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 7 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1305/2617: t=8687000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 6 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1306/2617: t=8688000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 5 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1307/2617: t=8689000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 4 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1308/2617: t=8690000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 2 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1309/2617: t=8691000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 1 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1310/2617: t=8692000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 5 hours, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1311/2617: t=8693000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 58 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1312/2617: t=8694000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 57 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1313/2617: t=8695000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 56 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1314/2617: t=8696000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 55 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1315/2617: t=8697000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 53 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1316/2617: t=8698000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 52 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1317/2617: t=8699000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 51 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1318/2617: t=8700000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 50 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1319/2617: t=8701000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 48 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1320/2617: t=8702000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 47 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1321/2617: t=8703000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 46 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1322/2617: t=8704000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 45 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1323/2617: t=8705000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 43 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1324/2617: t=8706000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 42 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1325/2617: t=8707000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 41 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1326/2617: t=8708000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 40 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1327/2617: t=8709000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 38 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1328/2617: t=8710000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 37 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1329/2617: t=8711000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 36 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1330/2617: t=8712000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 35 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1331/2617: t=8713000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 33 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1332/2617: t=8714000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 32 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1333/2617: t=8715000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 31 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1334/2617: t=8716000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 30 minutes
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1335/2617: t=8717000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 28 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1336/2617: t=8718000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 27 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1337/2617: t=8719000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 26 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1338/2617: t=8720000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 24 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1339/2617: t=8721000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 23 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1340/2617: t=8722000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 22 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1341/2617: t=8723000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 21 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1342/2617: t=8724000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 19 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1343/2617: t=8725000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 18 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1344/2617: t=8726000.0 yr, dE/E0=4.75e-07, N=1760
  Estimated time remaining to complete simulation: 1 days, 4 hours, 17 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1735
Remaining particles: 1759
Output 1345/2617: t=8726578.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 15 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 1346/2617: t=8728000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 14 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1347/2617: t=8729000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 13 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1348/2617: t=8730000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 12 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1349/2617: t=8731000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 11 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1350/2617: t=8732000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 9 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1351/2617: t=8733000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 8 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1352/2617: t=8734000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 7 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1353/2617: t=8735000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 6 minutes
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1354/2617: t=8736000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 4 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1355/2617: t=8737000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 3 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1356/2617: t=8738000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 2 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1357/2617: t=8739000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 4 hours, 1 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1358/2617: t=8740000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 59 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1359/2617: t=8741000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 58 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1360/2617: t=8742000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 57 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1361/2617: t=8743000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 56 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1362/2617: t=8744000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 54 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1363/2617: t=8745000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 53 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1364/2617: t=8746000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 52 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1365/2617: t=8747000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 50 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1366/2617: t=8748000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 49 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1367/2617: t=8749000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 48 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1368/2617: t=8750000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 46 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1369/2617: t=8751000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 45 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1370/2617: t=8752000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 44 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1371/2617: t=8753000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 43 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1372/2617: t=8754000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 41 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1373/2617: t=8755000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 40 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1374/2617: t=8756000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 39 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1375/2617: t=8757000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 37 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1376/2617: t=8758000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 36 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1377/2617: t=8759000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 35 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1378/2617: t=8760000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 34 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1379/2617: t=8761000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 32 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1380/2617: t=8762000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 31 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1381/2617: t=8763000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 30 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1382/2617: t=8764000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 28 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1383/2617: t=8765000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 27 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1384/2617: t=8766000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 26 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1385/2617: t=8767000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 24 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1386/2617: t=8768000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 23 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1387/2617: t=8769000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 22 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1388/2617: t=8770000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 21 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1389/2617: t=8771000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 19 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1390/2617: t=8772000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 18 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1391/2617: t=8773000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 17 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1392/2617: t=8774000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 15 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1393/2617: t=8775000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 14 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1394/2617: t=8776000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 13 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1395/2617: t=8777000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 11 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1396/2617: t=8778000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 10 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1397/2617: t=8779000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 9 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1398/2617: t=8780000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 8 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1399/2617: t=8781000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 6 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1400/2617: t=8782000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 5 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1401/2617: t=8783000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 4 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1402/2617: t=8784000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 2 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1403/2617: t=8785000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 1 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1404/2617: t=8786000.0 yr, dE/E0=4.75e-07, N=1759
  Estimated time remaining to complete simulation: 1 days, 3 hours, 6 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 146
Remaining particles: 1758
Output 1405/2617: t=8786340.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 57 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1406/2617: t=8788000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 57 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1407/2617: t=8789000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 56 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1408/2617: t=8790000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 54 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1409/2617: t=8791000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 53 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1410/2617: t=8792000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 52 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1411/2617: t=8793000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 50 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1412/2617: t=8794000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 49 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1413/2617: t=8795000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 48 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1414/2617: t=8796000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 46 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1415/2617: t=8797000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 45 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1416/2617: t=8798000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 44 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1417/2617: t=8799000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 42 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1418/2617: t=8800000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 41 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1419/2617: t=8801000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 40 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1420/2617: t=8802000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 38 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1421/2617: t=8803000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 37 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1422/2617: t=8804000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 36 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1423/2617: t=8805000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 34 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1424/2617: t=8806000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 33 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1425/2617: t=8807000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 32 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1426/2617: t=8808000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 30 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1427/2617: t=8809000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 29 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1428/2617: t=8810000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 28 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1429/2617: t=8811000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 26 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1430/2617: t=8812000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 25 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1431/2617: t=8813000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 24 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1432/2617: t=8814000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 22 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1433/2617: t=8815000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 21 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1434/2617: t=8816000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 20 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1435/2617: t=8817000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 18 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1436/2617: t=8818000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 17 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1437/2617: t=8819000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 16 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1438/2617: t=8820000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 15 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1439/2617: t=8821000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 13 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1440/2617: t=8822000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 12 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1441/2617: t=8823000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 11 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1442/2617: t=8824000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 10 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1443/2617: t=8825000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 9 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1444/2617: t=8826000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 9 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1445/2617: t=8827000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 8 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1446/2617: t=8828000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 7 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1447/2617: t=8829000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 6 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1448/2617: t=8830000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 6 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1449/2617: t=8831000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 5 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1450/2617: t=8832000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 4 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1451/2617: t=8833000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 3 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1452/2617: t=8834000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 3 minutes
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1453/2617: t=8835000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 2 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1454/2617: t=8836000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 1 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1455/2617: t=8837000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 2 hours, 39 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1456/2617: t=8838000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 59 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1457/2617: t=8839000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 59 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1458/2617: t=8840000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 58 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1459/2617: t=8841000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 57 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1460/2617: t=8842000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 56 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1461/2617: t=8843000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 55 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1462/2617: t=8844000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 55 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1463/2617: t=8845000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 54 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1464/2617: t=8846000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 53 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1465/2617: t=8847000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 52 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1466/2617: t=8848000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 52 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1467/2617: t=8849000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 51 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1468/2617: t=8850000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 50 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 1469/2617: t=8851000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 49 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1470/2617: t=8852000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 49 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1471/2617: t=8853000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 48 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1472/2617: t=8854000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 47 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1473/2617: t=8855000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 46 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1474/2617: t=8856000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 46 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1475/2617: t=8857000.0 yr, dE/E0=8.02e-07, N=1758
  Estimated time remaining to complete simulation: 1 days, 1 hours, 45 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 154
Remaining particles: 1757
Output 1476/2617: t=8857926.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 44 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1477/2617: t=8859000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 43 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1478/2617: t=8860000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 42 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1479/2617: t=8861000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 42 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1480/2617: t=8862000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 41 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1481/2617: t=8863000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 40 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1482/2617: t=8864000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 39 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1483/2617: t=8865000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 39 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1484/2617: t=8866000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 38 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1485/2617: t=8867000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 37 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1486/2617: t=8868000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 36 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1487/2617: t=8869000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 35 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1488/2617: t=8870000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 35 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1489/2617: t=8871000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 34 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1490/2617: t=8872000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 33 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1491/2617: t=8873000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 33 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1492/2617: t=8874000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 32 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1493/2617: t=8875000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 31 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1494/2617: t=8876000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 30 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1495/2617: t=8877000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 29 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1496/2617: t=8878000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 29 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1497/2617: t=8879000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 28 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1498/2617: t=8880000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 27 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1499/2617: t=8881000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 26 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1500/2617: t=8882000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 26 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 1501/2617: t=8883000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 25 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1502/2617: t=8884000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 24 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1503/2617: t=8885000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 23 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1504/2617: t=8886000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 22 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1505/2617: t=8887000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 22 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1506/2617: t=8888000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 21 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1507/2617: t=8889000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 20 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1508/2617: t=8890000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 19 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1509/2617: t=8891000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 19 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1510/2617: t=8892000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 18 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1511/2617: t=8893000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 17 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1512/2617: t=8894000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 16 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1513/2617: t=8895000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 15 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1514/2617: t=8896000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 15 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1515/2617: t=8897000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 14 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1516/2617: t=8898000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 13 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1517/2617: t=8899000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 12 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1518/2617: t=8900000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 12 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1519/2617: t=8901000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 11 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1520/2617: t=8902000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 10 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1521/2617: t=8903000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 9 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1522/2617: t=8904000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 8 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1523/2617: t=8905000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 7 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1524/2617: t=8906000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 6 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1525/2617: t=8907000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 5 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1526/2617: t=8908000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 5 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1527/2617: t=8909000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 4 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1528/2617: t=8910000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 3 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1529/2617: t=8911000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 2 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1530/2617: t=8912000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 1 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1531/2617: t=8913000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 1 hours, 40 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1532/2617: t=8914000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 59 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1533/2617: t=8915000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 58 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1534/2617: t=8916000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 57 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 1535/2617: t=8917000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 57 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1536/2617: t=8918000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 56 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1537/2617: t=8919000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 55 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1538/2617: t=8920000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 54 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1539/2617: t=8921000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 53 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1540/2617: t=8922000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 52 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1541/2617: t=8923000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 51 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1542/2617: t=8924000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 50 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1543/2617: t=8925000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 49 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1544/2617: t=8926000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 48 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1545/2617: t=8927000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 47 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1546/2617: t=8928000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 46 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1547/2617: t=8929000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 45 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1548/2617: t=8930000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 44 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1549/2617: t=8931000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 43 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1550/2617: t=8932000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 42 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1551/2617: t=8933000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 42 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1552/2617: t=8934000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 41 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1553/2617: t=8935000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 40 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1554/2617: t=8936000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 39 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1555/2617: t=8937000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 38 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1556/2617: t=8938000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 37 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1557/2617: t=8939000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 36 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1558/2617: t=8940000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 35 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1559/2617: t=8941000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 34 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1560/2617: t=8942000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 33 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1561/2617: t=8943000.0 yr, dE/E0=1.16e-06, N=1757
  Estimated time remaining to complete simulation: 1 days, 32 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 819
Remaining particles: 1756
Output 1562/2617: t=8943845.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 31 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1563/2617: t=8945000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 30 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1564/2617: t=8946000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 29 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1565/2617: t=8947000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 28 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1566/2617: t=8948000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 27 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1567/2617: t=8949000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 26 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1568/2617: t=8950000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 25 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1569/2617: t=8951000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 24 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1570/2617: t=8952000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 23 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1571/2617: t=8953000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 22 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1572/2617: t=8954000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 21 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1573/2617: t=8955000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 20 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1574/2617: t=8956000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 19 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1575/2617: t=8957000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 18 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 1576/2617: t=8958000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 17 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1577/2617: t=8959000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 16 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1578/2617: t=8960000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 15 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1579/2617: t=8961000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 14 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1580/2617: t=8962000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 13 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1581/2617: t=8963000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 12 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1582/2617: t=8964000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 11 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1583/2617: t=8965000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 10 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1584/2617: t=8966000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 9 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1585/2617: t=8967000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 8 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1586/2617: t=8968000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 7 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1587/2617: t=8969000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 6 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1588/2617: t=8970000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 5 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1589/2617: t=8971000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 4 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1590/2617: t=8972000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 3 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1591/2617: t=8973000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 2 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1592/2617: t=8974000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 1 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1593/2617: t=8975000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 1 days, 31 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1594/2617: t=8976000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 59 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1595/2617: t=8977000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 58 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1596/2617: t=8978000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 57 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1597/2617: t=8979000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 56 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1598/2617: t=8980000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 55 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1599/2617: t=8981000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 54 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1600/2617: t=8982000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 53 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1601/2617: t=8983000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 52 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1602/2617: t=8984000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 51 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1603/2617: t=8985000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 50 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1604/2617: t=8986000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 49 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1605/2617: t=8987000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 48 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1606/2617: t=8988000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 47 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1607/2617: t=8989000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 46 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1608/2617: t=8990000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 45 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1609/2617: t=8991000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 44 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1610/2617: t=8992000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 43 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1611/2617: t=8993000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 42 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1612/2617: t=8994000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 41 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1613/2617: t=8995000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 40 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1614/2617: t=8996000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 39 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1615/2617: t=8997000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 38 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1616/2617: t=8998000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 37 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1617/2617: t=8999000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 36 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 1618/2617: t=9000000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 35 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1619/2617: t=9001000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 34 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1620/2617: t=9002000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 33 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1621/2617: t=9003000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 32 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1622/2617: t=9004000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 31 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1623/2617: t=9005000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 30 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1624/2617: t=9006000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 29 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1625/2617: t=9007000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 28 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1626/2617: t=9008000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 27 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1627/2617: t=9009000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 25 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1628/2617: t=9010000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 24 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1629/2617: t=9011000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 23 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1630/2617: t=9012000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 22 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1631/2617: t=9013000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 21 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1632/2617: t=9014000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 20 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1633/2617: t=9015000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 19 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1634/2617: t=9016000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 18 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1635/2617: t=9017000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 17 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1636/2617: t=9018000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 16 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1637/2617: t=9019000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 15 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1638/2617: t=9020000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 14 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1639/2617: t=9021000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 13 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1640/2617: t=9022000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 12 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1641/2617: t=9023000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 11 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1642/2617: t=9024000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 10 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1643/2617: t=9025000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 9 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1644/2617: t=9026000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 8 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1645/2617: t=9027000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 7 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1646/2617: t=9028000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 6 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1647/2617: t=9029000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 5 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1648/2617: t=9030000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 4 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1649/2617: t=9031000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 3 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1650/2617: t=9032000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 2 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1651/2617: t=9033000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 1 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1652/2617: t=9034000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 23 hours, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1653/2617: t=9035000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 59 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1654/2617: t=9036000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 58 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1655/2617: t=9037000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 57 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1656/2617: t=9038000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 56 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1657/2617: t=9039000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 55 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1658/2617: t=9040000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 54 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 1659/2617: t=9041000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 53 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1660/2617: t=9042000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 52 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1661/2617: t=9043000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 51 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1662/2617: t=9044000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 50 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1663/2617: t=9045000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 49 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1664/2617: t=9046000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 47 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1665/2617: t=9047000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 46 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1666/2617: t=9048000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 45 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1667/2617: t=9049000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 44 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1668/2617: t=9050000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 43 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1669/2617: t=9051000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 42 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1670/2617: t=9052000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 41 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1671/2617: t=9053000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 40 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1672/2617: t=9054000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 39 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1673/2617: t=9055000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 38 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1674/2617: t=9056000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 37 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1675/2617: t=9057000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 36 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1676/2617: t=9058000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 35 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1677/2617: t=9059000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 34 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1678/2617: t=9060000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 33 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1679/2617: t=9061000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 32 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1680/2617: t=9062000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 31 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1681/2617: t=9063000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 30 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1682/2617: t=9064000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 29 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1683/2617: t=9065000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 28 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1684/2617: t=9066000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 27 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1685/2617: t=9067000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 26 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1686/2617: t=9068000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 25 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1687/2617: t=9069000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 24 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1688/2617: t=9070000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 22 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1689/2617: t=9071000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 21 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1690/2617: t=9072000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 20 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1691/2617: t=9073000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 19 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1692/2617: t=9074000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 18 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1693/2617: t=9075000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 17 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1694/2617: t=9076000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 16 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1695/2617: t=9077000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 15 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1696/2617: t=9078000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 14 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1697/2617: t=9079000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 13 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1698/2617: t=9080000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 11 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1699/2617: t=9081000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 10 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1700/2617: t=9082000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 9 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1701/2617: t=9083000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 8 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1702/2617: t=9084000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 7 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1703/2617: t=9085000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 6 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1704/2617: t=9086000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 5 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1705/2617: t=9087000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 4 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1706/2617: t=9088000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 3 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1707/2617: t=9089000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 2 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1708/2617: t=9090000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 22 hours, 59 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1709/2617: t=9091000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 59 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1710/2617: t=9092000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 58 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1711/2617: t=9093000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 57 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1712/2617: t=9094000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 56 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1713/2617: t=9095000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 54 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1714/2617: t=9096000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 53 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1715/2617: t=9097000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 51 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1716/2617: t=9098000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 50 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1717/2617: t=9099000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 48 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1718/2617: t=9100000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 47 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1719/2617: t=9101000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 45 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1720/2617: t=9102000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 44 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1721/2617: t=9103000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 42 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1722/2617: t=9104000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 41 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1723/2617: t=9105000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 39 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1724/2617: t=9106000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 38 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1725/2617: t=9107000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 36 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1726/2617: t=9108000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 35 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1727/2617: t=9109000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 33 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1728/2617: t=9110000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 32 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1729/2617: t=9111000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 30 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1730/2617: t=9112000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 29 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1731/2617: t=9113000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 27 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1732/2617: t=9114000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 26 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1733/2617: t=9115000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 24 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1734/2617: t=9116000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 23 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1735/2617: t=9117000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 21 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1736/2617: t=9118000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 20 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1737/2617: t=9119000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 18 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1738/2617: t=9120000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 17 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1739/2617: t=9121000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 15 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1740/2617: t=9122000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 14 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1741/2617: t=9123000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 12 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1742/2617: t=9124000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 11 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1743/2617: t=9125000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 9 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1744/2617: t=9126000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 8 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1745/2617: t=9127000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 6 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1746/2617: t=9128000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 5 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1747/2617: t=9129000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 3 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1748/2617: t=9130000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 2 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1749/2617: t=9131000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 21 hours, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1750/2617: t=9132000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 59 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1751/2617: t=9133000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 57 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1752/2617: t=9134000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 56 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1753/2617: t=9135000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 54 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1754/2617: t=9136000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 53 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1755/2617: t=9137000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 51 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1756/2617: t=9138000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 50 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1757/2617: t=9139000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 48 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1758/2617: t=9140000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 47 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1759/2617: t=9141000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 45 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1760/2617: t=9142000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 44 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1761/2617: t=9143000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 42 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1762/2617: t=9144000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 41 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1763/2617: t=9145000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 39 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1764/2617: t=9146000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 38 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1765/2617: t=9147000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 36 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1766/2617: t=9148000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 35 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1767/2617: t=9149000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 33 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1768/2617: t=9150000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 32 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1769/2617: t=9151000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 30 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1770/2617: t=9152000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 29 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1771/2617: t=9153000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 27 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1772/2617: t=9154000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 26 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1773/2617: t=9155000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 24 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1774/2617: t=9156000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 23 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1775/2617: t=9157000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 21 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1776/2617: t=9158000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 20 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1777/2617: t=9159000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 18 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1778/2617: t=9160000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 17 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1779/2617: t=9161000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 15 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1780/2617: t=9162000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 14 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1781/2617: t=9163000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 12 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1782/2617: t=9164000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 11 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1783/2617: t=9165000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 9 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1784/2617: t=9166000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 8 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1785/2617: t=9167000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 7 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1786/2617: t=9168000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 5 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1787/2617: t=9169000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 4 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1788/2617: t=9170000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 2 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1789/2617: t=9171000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 20 hours, 1 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1790/2617: t=9172000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 59 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1791/2617: t=9173000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 58 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1792/2617: t=9174000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 56 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1793/2617: t=9175000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 55 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1794/2617: t=9176000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 53 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1795/2617: t=9177000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 52 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1796/2617: t=9178000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 50 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1797/2617: t=9179000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 49 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1798/2617: t=9180000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 47 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1799/2617: t=9181000.0 yr, dE/E0=1.16e-06, N=1756
  Estimated time remaining to complete simulation: 19 hours, 46 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1050
Remaining particles: 1755
Output 1800/2617: t=9181246.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 44 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1801/2617: t=9183000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 43 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1802/2617: t=9184000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 41 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1803/2617: t=9185000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 40 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1804/2617: t=9186000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 38 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1805/2617: t=9187000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 37 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1806/2617: t=9188000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 36 minutes
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1807/2617: t=9189000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 34 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1808/2617: t=9190000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 33 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1809/2617: t=9191000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 31 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1810/2617: t=9192000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 30 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1811/2617: t=9193000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 28 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1812/2617: t=9194000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 27 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1813/2617: t=9195000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 25 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1814/2617: t=9196000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 24 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1815/2617: t=9197000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 22 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1816/2617: t=9198000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 21 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1817/2617: t=9199000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 20 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1818/2617: t=9200000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 18 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1819/2617: t=9201000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 17 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1820/2617: t=9202000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 15 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1821/2617: t=9203000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 14 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1822/2617: t=9204000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 12 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1823/2617: t=9205000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 11 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1824/2617: t=9206000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 9 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1825/2617: t=9207000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 8 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1826/2617: t=9208000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 6 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1827/2617: t=9209000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 5 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1828/2617: t=9210000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 4 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1829/2617: t=9211000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 2 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1830/2617: t=9212000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 19 hours, 1 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1831/2617: t=9213000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 59 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1832/2617: t=9214000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 58 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1833/2617: t=9215000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 56 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1834/2617: t=9216000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 55 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1835/2617: t=9217000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 53 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1836/2617: t=9218000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 52 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1837/2617: t=9219000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 51 minutes
  Estimated time remaining to next output: 1 minutes, 27 seconds
Output 1838/2617: t=9220000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 49 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1839/2617: t=9221000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 48 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1840/2617: t=9222000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 46 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1841/2617: t=9223000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 45 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1842/2617: t=9224000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 43 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1843/2617: t=9225000.0 yr, dE/E0=1.16e-06, N=1755
  Estimated time remaining to complete simulation: 18 hours, 42 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 500
Remaining particles: 1754
Output 1844/2617: t=9225460.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 40 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1845/2617: t=9227000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 39 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1846/2617: t=9228000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 37 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1847/2617: t=9229000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 36 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1848/2617: t=9230000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 34 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1849/2617: t=9231000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 33 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1850/2617: t=9232000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 32 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1851/2617: t=9233000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 30 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1852/2617: t=9234000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 29 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1853/2617: t=9235000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 27 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1854/2617: t=9236000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 26 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1855/2617: t=9237000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 24 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1856/2617: t=9238000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 23 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1857/2617: t=9239000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 21 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1858/2617: t=9240000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 20 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1859/2617: t=9241000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 18 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1860/2617: t=9242000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 17 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1861/2617: t=9243000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 15 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1862/2617: t=9244000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 14 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1863/2617: t=9245000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 12 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1864/2617: t=9246000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 11 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1865/2617: t=9247000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 9 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1866/2617: t=9248000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 8 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1867/2617: t=9249000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 7 minutes
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1868/2617: t=9250000.0 yr, dE/E0=1.26e-06, N=1754
  Estimated time remaining to complete simulation: 18 hours, 5 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 196
Remaining particles: 1753
Output 1869/2617: t=9250849.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 18 hours, 3 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1870/2617: t=9252000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 18 hours, 2 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1871/2617: t=9253000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 18 hours, 1 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1872/2617: t=9254000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 59 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1873/2617: t=9255000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 58 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1874/2617: t=9256000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 56 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1875/2617: t=9257000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 55 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1876/2617: t=9258000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 53 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1877/2617: t=9259000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 52 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1878/2617: t=9260000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 50 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1879/2617: t=9261000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 49 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1880/2617: t=9262000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 47 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1881/2617: t=9263000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 46 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1882/2617: t=9264000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 44 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1883/2617: t=9265000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 43 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1884/2617: t=9266000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 41 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1885/2617: t=9267000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 40 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1886/2617: t=9268000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 38 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1887/2617: t=9269000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 37 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1888/2617: t=9270000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 35 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1889/2617: t=9271000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 34 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1890/2617: t=9272000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 32 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1891/2617: t=9273000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 31 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1892/2617: t=9274000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 29 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1893/2617: t=9275000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 28 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1894/2617: t=9276000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 26 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1895/2617: t=9277000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 25 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1896/2617: t=9278000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 23 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1897/2617: t=9279000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 22 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1898/2617: t=9280000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 20 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1899/2617: t=9281000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 19 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1900/2617: t=9282000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 17 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1901/2617: t=9283000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 16 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1902/2617: t=9284000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 14 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1903/2617: t=9285000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 13 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1904/2617: t=9286000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 11 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1905/2617: t=9287000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 10 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1906/2617: t=9288000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 9 minutes
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1907/2617: t=9289000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 7 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1908/2617: t=9290000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 6 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1909/2617: t=9291000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 4 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1910/2617: t=9292000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 3 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1911/2617: t=9293000.0 yr, dE/E0=1.54e-06, N=1753
  Estimated time remaining to complete simulation: 17 hours, 1 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1147
Remaining particles: 1752
Output 1912/2617: t=9293822.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 17 hours
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1913/2617: t=9295000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 58 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1914/2617: t=9296000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 57 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1915/2617: t=9297000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 55 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1916/2617: t=9298000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 54 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1917/2617: t=9299000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 52 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1918/2617: t=9300000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 51 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1919/2617: t=9301000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 49 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1920/2617: t=9302000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 48 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1921/2617: t=9303000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 46 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1922/2617: t=9304000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 45 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1923/2617: t=9305000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 43 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1924/2617: t=9306000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 42 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1925/2617: t=9307000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 40 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1926/2617: t=9308000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 39 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1927/2617: t=9309000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 37 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1928/2617: t=9310000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 36 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1929/2617: t=9311000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 34 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1930/2617: t=9312000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 33 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1931/2617: t=9313000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 31 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1932/2617: t=9314000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 30 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1933/2617: t=9315000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 28 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1934/2617: t=9316000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 27 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1935/2617: t=9317000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 26 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1936/2617: t=9318000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 24 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1937/2617: t=9319000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 23 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1938/2617: t=9320000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 21 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1939/2617: t=9321000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 20 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1940/2617: t=9322000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 18 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1941/2617: t=9323000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 17 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1942/2617: t=9324000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 15 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1943/2617: t=9325000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 14 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1944/2617: t=9326000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 12 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1945/2617: t=9327000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 11 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1946/2617: t=9328000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 9 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1947/2617: t=9329000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 8 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1948/2617: t=9330000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 6 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1949/2617: t=9331000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 5 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1950/2617: t=9332000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 3 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1951/2617: t=9333000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 2 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1952/2617: t=9334000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 16 hours, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1953/2617: t=9335000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 15 hours, 59 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1954/2617: t=9336000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 15 hours, 58 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1955/2617: t=9337000.0 yr, dE/E0=1.54e-06, N=1752
  Estimated time remaining to complete simulation: 15 hours, 56 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 535
Remaining particles: 1751
Output 1956/2617: t=9337309.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 54 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1957/2617: t=9339000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 53 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1958/2617: t=9340000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 52 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1959/2617: t=9341000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 50 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1960/2617: t=9342000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 49 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1961/2617: t=9343000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 47 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1962/2617: t=9344000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 46 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1963/2617: t=9345000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 44 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1964/2617: t=9346000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 43 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1965/2617: t=9347000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 41 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1966/2617: t=9348000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 40 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1967/2617: t=9349000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 38 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1968/2617: t=9350000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 37 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1969/2617: t=9351000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 36 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1970/2617: t=9352000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 34 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1971/2617: t=9353000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 33 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1972/2617: t=9354000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 31 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1973/2617: t=9355000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 30 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1974/2617: t=9356000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 28 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1975/2617: t=9357000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 27 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1976/2617: t=9358000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 25 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1977/2617: t=9359000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 24 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1978/2617: t=9360000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 22 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1979/2617: t=9361000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 21 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1980/2617: t=9362000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 19 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1981/2617: t=9363000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 18 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1982/2617: t=9364000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 17 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1983/2617: t=9365000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 15 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1984/2617: t=9366000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 14 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1985/2617: t=9367000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 12 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1986/2617: t=9368000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 11 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1987/2617: t=9369000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 9 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1988/2617: t=9370000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 8 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1989/2617: t=9371000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 6 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1990/2617: t=9372000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 5 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1991/2617: t=9373000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 3 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1992/2617: t=9374000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 2 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1993/2617: t=9375000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 15 hours, 1 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1994/2617: t=9376000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 59 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1995/2617: t=9377000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 58 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1996/2617: t=9378000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 56 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1997/2617: t=9379000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 55 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1998/2617: t=9380000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 53 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 1999/2617: t=9381000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 52 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2000/2617: t=9382000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 50 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2001/2617: t=9383000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 49 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2002/2617: t=9384000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 48 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2003/2617: t=9385000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 46 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2004/2617: t=9386000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 45 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2005/2617: t=9387000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 43 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2006/2617: t=9388000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 42 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2007/2617: t=9389000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 40 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2008/2617: t=9390000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 39 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2009/2617: t=9391000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 37 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2010/2617: t=9392000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 36 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2011/2617: t=9393000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 34 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2012/2617: t=9394000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 33 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2013/2617: t=9395000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 32 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2014/2617: t=9396000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 30 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2015/2617: t=9397000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 29 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2016/2617: t=9398000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 27 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2017/2617: t=9399000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 26 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2018/2617: t=9400000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 24 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2019/2617: t=9401000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 23 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2020/2617: t=9402000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 21 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2021/2617: t=9403000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 20 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2022/2617: t=9404000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 18 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2023/2617: t=9405000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 17 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2024/2617: t=9406000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 16 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2025/2617: t=9407000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 14 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2026/2617: t=9408000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 13 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2027/2617: t=9409000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 11 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2028/2617: t=9410000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 10 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2029/2617: t=9411000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 8 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2030/2617: t=9412000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 7 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2031/2617: t=9413000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 5 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2032/2617: t=9414000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 4 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2033/2617: t=9415000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 2 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2034/2617: t=9416000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 1 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2035/2617: t=9417000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 14 hours, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2036/2617: t=9418000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 58 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2037/2617: t=9419000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 57 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2038/2617: t=9420000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 55 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2039/2617: t=9421000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 54 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2040/2617: t=9422000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 52 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2041/2617: t=9423000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 51 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2042/2617: t=9424000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 49 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2043/2617: t=9425000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 48 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2044/2617: t=9426000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 46 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2045/2617: t=9427000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 45 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2046/2617: t=9428000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 43 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2047/2617: t=9429000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 42 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2048/2617: t=9430000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 40 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2049/2617: t=9431000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 39 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2050/2617: t=9432000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 38 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2051/2617: t=9433000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 36 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2052/2617: t=9434000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 35 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2053/2617: t=9435000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 33 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2054/2617: t=9436000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 32 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2055/2617: t=9437000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 30 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2056/2617: t=9438000.0 yr, dE/E0=1.63e-06, N=1751
  Estimated time remaining to complete simulation: 13 hours, 29 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 605
Remaining particles: 1750
Output 2057/2617: t=9438059.0 yr, dE/E0=1.70e-06, N=1750
  Estimated time remaining to complete simulation: 13 hours, 27 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2058/2617: t=9440000.0 yr, dE/E0=1.70e-06, N=1750
  Estimated time remaining to complete simulation: 13 hours, 26 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2059/2617: t=9441000.0 yr, dE/E0=1.70e-06, N=1750
  Estimated time remaining to complete simulation: 13 hours, 24 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 768
Remaining particles: 1749
Output 2060/2617: t=9441944.0 yr, dE/E0=1.77e-06, N=1749
  Estimated time remaining to complete simulation: 13 hours, 23 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2061/2617: t=9443000.0 yr, dE/E0=1.77e-06, N=1749
  Estimated time remaining to complete simulation: 13 hours, 21 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2062/2617: t=9444000.0 yr, dE/E0=1.77e-06, N=1749
  Estimated time remaining to complete simulation: 13 hours, 20 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 677
Remaining particles: 1748
Output 2063/2617: t=9444711.0 yr, dE/E0=1.85e-06, N=1748
  Estimated time remaining to complete simulation: 13 hours, 18 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2064/2617: t=9446000.0 yr, dE/E0=1.85e-06, N=1748
  Estimated time remaining to complete simulation: 13 hours, 17 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2065/2617: t=9447000.0 yr, dE/E0=1.85e-06, N=1748
  Estimated time remaining to complete simulation: 13 hours, 16 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 419
Remaining particles: 1747
Output 2066/2617: t=9447369.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 14 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2067/2617: t=9449000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 13 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2068/2617: t=9450000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 11 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2069/2617: t=9451000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 10 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2070/2617: t=9452000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 8 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2071/2617: t=9453000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 7 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2072/2617: t=9454000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 5 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2073/2617: t=9455000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 4 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2074/2617: t=9456000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 2 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2075/2617: t=9457000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 13 hours, 1 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2076/2617: t=9458000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 59 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2077/2617: t=9459000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 58 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2078/2617: t=9460000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 57 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2079/2617: t=9461000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 55 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2080/2617: t=9462000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 54 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2081/2617: t=9463000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 52 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2082/2617: t=9464000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 51 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2083/2617: t=9465000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 49 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2084/2617: t=9466000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 48 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2085/2617: t=9467000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 46 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2086/2617: t=9468000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 45 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2087/2617: t=9469000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 43 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2088/2617: t=9470000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 42 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2089/2617: t=9471000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 40 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2090/2617: t=9472000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 39 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2091/2617: t=9473000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 37 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2092/2617: t=9474000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 36 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2093/2617: t=9475000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 35 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2094/2617: t=9476000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 33 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2095/2617: t=9477000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 32 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2096/2617: t=9478000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 30 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2097/2617: t=9479000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 29 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2098/2617: t=9480000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 27 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2099/2617: t=9481000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 26 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2100/2617: t=9482000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 24 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2101/2617: t=9483000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 23 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2102/2617: t=9484000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 21 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2103/2617: t=9485000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 20 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2104/2617: t=9486000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 18 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2105/2617: t=9487000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 17 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2106/2617: t=9488000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 15 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2107/2617: t=9489000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 14 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2108/2617: t=9490000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 13 minutes
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2109/2617: t=9491000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 11 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2110/2617: t=9492000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 10 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2111/2617: t=9493000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 8 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2112/2617: t=9494000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 7 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2113/2617: t=9495000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 5 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2114/2617: t=9496000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 4 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2115/2617: t=9497000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 2 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2116/2617: t=9498000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 12 hours, 1 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2117/2617: t=9499000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 59 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2118/2617: t=9500000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 58 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2119/2617: t=9501000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 56 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2120/2617: t=9502000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 55 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2121/2617: t=9503000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 53 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2122/2617: t=9504000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 52 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2123/2617: t=9505000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 51 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2124/2617: t=9506000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 49 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2125/2617: t=9507000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 48 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2126/2617: t=9508000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 46 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2127/2617: t=9509000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 45 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2128/2617: t=9510000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 43 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2129/2617: t=9511000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 42 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2130/2617: t=9512000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 40 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2131/2617: t=9513000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 39 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2132/2617: t=9514000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 37 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2133/2617: t=9515000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 36 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2134/2617: t=9516000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 35 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2135/2617: t=9517000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 33 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2136/2617: t=9518000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 32 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2137/2617: t=9519000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 30 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2138/2617: t=9520000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 29 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2139/2617: t=9521000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 27 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2140/2617: t=9522000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 26 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2141/2617: t=9523000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 24 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2142/2617: t=9524000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 23 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2143/2617: t=9525000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 21 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2144/2617: t=9526000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 20 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2145/2617: t=9527000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 19 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2146/2617: t=9528000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 17 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2147/2617: t=9529000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 16 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2148/2617: t=9530000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 14 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2149/2617: t=9531000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 13 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2150/2617: t=9532000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 11 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2151/2617: t=9533000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 10 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2152/2617: t=9534000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 8 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2153/2617: t=9535000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 7 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2154/2617: t=9536000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 6 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2155/2617: t=9537000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 4 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2156/2617: t=9538000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 3 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2157/2617: t=9539000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 1 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2158/2617: t=9540000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 11 hours, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2159/2617: t=9541000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 58 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2160/2617: t=9542000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 57 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2161/2617: t=9543000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 55 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2162/2617: t=9544000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 54 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2163/2617: t=9545000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 53 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2164/2617: t=9546000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 51 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2165/2617: t=9547000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 50 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2166/2617: t=9548000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 48 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2167/2617: t=9549000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 47 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2168/2617: t=9550000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 45 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2169/2617: t=9551000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 44 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2170/2617: t=9552000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 42 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2171/2617: t=9553000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 41 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2172/2617: t=9554000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 40 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2173/2617: t=9555000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 38 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2174/2617: t=9556000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 37 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2175/2617: t=9557000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 35 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2176/2617: t=9558000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 34 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2177/2617: t=9559000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 32 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2178/2617: t=9560000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 31 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2179/2617: t=9561000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 29 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2180/2617: t=9562000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 28 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2181/2617: t=9563000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 27 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2182/2617: t=9564000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 25 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2183/2617: t=9565000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 24 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2184/2617: t=9566000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 22 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2185/2617: t=9567000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 21 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2186/2617: t=9568000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 19 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2187/2617: t=9569000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 18 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2188/2617: t=9570000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 16 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2189/2617: t=9571000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 15 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2190/2617: t=9572000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 13 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2191/2617: t=9573000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 12 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2192/2617: t=9574000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 11 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2193/2617: t=9575000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 9 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2194/2617: t=9576000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 8 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2195/2617: t=9577000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 6 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2196/2617: t=9578000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 5 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2197/2617: t=9579000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 3 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2198/2617: t=9580000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 2 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2199/2617: t=9581000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 10 hours, 51 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2200/2617: t=9582000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 59 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2201/2617: t=9583000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 57 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2202/2617: t=9584000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 56 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2203/2617: t=9585000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 55 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2204/2617: t=9586000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 53 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2205/2617: t=9587000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 52 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2206/2617: t=9588000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 50 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2207/2617: t=9589000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 49 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2208/2617: t=9590000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 47 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2209/2617: t=9591000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 46 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2210/2617: t=9592000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 44 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2211/2617: t=9593000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 43 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2212/2617: t=9594000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 41 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2213/2617: t=9595000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 40 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2214/2617: t=9596000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 38 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2215/2617: t=9597000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 37 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2216/2617: t=9598000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 36 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2217/2617: t=9599000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 34 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2218/2617: t=9600000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 33 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2219/2617: t=9601000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 31 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2220/2617: t=9602000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 30 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2221/2617: t=9603000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 28 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2222/2617: t=9604000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 27 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2223/2617: t=9605000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 25 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2224/2617: t=9606000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 24 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2225/2617: t=9607000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 22 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2226/2617: t=9608000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 21 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2227/2617: t=9609000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 20 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2228/2617: t=9610000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 18 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2229/2617: t=9611000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 17 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2230/2617: t=9612000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 15 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2231/2617: t=9613000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 14 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2232/2617: t=9614000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 12 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2233/2617: t=9615000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 11 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2234/2617: t=9616000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 9 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2235/2617: t=9617000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 8 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2236/2617: t=9618000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 6 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2237/2617: t=9619000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 5 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2238/2617: t=9620000.0 yr, dE/E0=1.98e-06, N=1747
  Estimated time remaining to complete simulation: 9 hours, 3 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1305
Remaining particles: 1746
Output 2239/2617: t=9620452.0 yr, dE/E0=1.98e-06, N=1746
  Estimated time remaining to complete simulation: 9 hours, 2 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1419
Remaining particles: 1745
Output 2240/2617: t=9621817.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 9 hours, 1 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2241/2617: t=9623000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 59 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2242/2617: t=9624000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 58 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2243/2617: t=9625000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 56 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2244/2617: t=9626000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 55 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2245/2617: t=9627000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 53 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2246/2617: t=9628000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 52 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2247/2617: t=9629000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 50 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2248/2617: t=9630000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 49 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2249/2617: t=9631000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 47 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2250/2617: t=9632000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 46 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2251/2617: t=9633000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 45 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2252/2617: t=9634000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 43 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2253/2617: t=9635000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 42 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2254/2617: t=9636000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 40 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2255/2617: t=9637000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 39 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2256/2617: t=9638000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 37 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2257/2617: t=9639000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 36 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2258/2617: t=9640000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 34 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2259/2617: t=9641000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 33 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2260/2617: t=9642000.0 yr, dE/E0=1.98e-06, N=1745
  Estimated time remaining to complete simulation: 8 hours, 31 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 979
Remaining particles: 1744
Output 2261/2617: t=9642326.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 30 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2262/2617: t=9644000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 29 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2263/2617: t=9645000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 27 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2264/2617: t=9646000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 26 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2265/2617: t=9647000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 24 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2266/2617: t=9648000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 23 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2267/2617: t=9649000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 21 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2268/2617: t=9650000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 20 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2269/2617: t=9651000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 18 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2270/2617: t=9652000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 17 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2271/2617: t=9653000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 16 minutes
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2272/2617: t=9654000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 14 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2273/2617: t=9655000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 13 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2274/2617: t=9656000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 11 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2275/2617: t=9657000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 10 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 2276/2617: t=9658000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 8 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2277/2617: t=9659000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 7 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2278/2617: t=9660000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 5 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2279/2617: t=9661000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 4 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2280/2617: t=9662000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 2 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2281/2617: t=9663000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 1 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2282/2617: t=9664000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 8 hours, 4 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2283/2617: t=9665000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 58 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2284/2617: t=9666000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 57 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2285/2617: t=9667000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 55 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2286/2617: t=9668000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 54 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2287/2617: t=9669000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 52 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2288/2617: t=9670000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 51 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2289/2617: t=9671000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 49 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2290/2617: t=9672000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 48 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2291/2617: t=9673000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 47 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2292/2617: t=9674000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 45 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2293/2617: t=9675000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 44 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2294/2617: t=9676000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 42 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2295/2617: t=9677000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 41 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2296/2617: t=9678000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 39 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2297/2617: t=9679000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 38 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2298/2617: t=9680000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 36 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2299/2617: t=9681000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 35 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2300/2617: t=9682000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 34 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2301/2617: t=9683000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 32 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2302/2617: t=9684000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 31 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2303/2617: t=9685000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 29 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2304/2617: t=9686000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 28 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2305/2617: t=9687000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 26 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2306/2617: t=9688000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 25 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2307/2617: t=9689000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 24 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2308/2617: t=9690000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 22 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2309/2617: t=9691000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 21 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2310/2617: t=9692000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 19 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2311/2617: t=9693000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 18 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2312/2617: t=9694000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 16 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2313/2617: t=9695000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 15 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2314/2617: t=9696000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 13 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2315/2617: t=9697000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 12 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2316/2617: t=9698000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 11 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2317/2617: t=9699000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 9 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2318/2617: t=9700000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 8 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2319/2617: t=9701000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 6 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2320/2617: t=9702000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 5 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2321/2617: t=9703000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 3 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2322/2617: t=9704000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 2 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2323/2617: t=9705000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 7 hours, 1 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2324/2617: t=9706000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 59 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2325/2617: t=9707000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 58 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2326/2617: t=9708000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 56 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2327/2617: t=9709000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 55 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2328/2617: t=9710000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 53 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2329/2617: t=9711000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 52 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2330/2617: t=9712000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 51 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2331/2617: t=9713000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 49 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2332/2617: t=9714000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 48 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2333/2617: t=9715000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 46 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2334/2617: t=9716000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 45 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2335/2617: t=9717000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 43 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2336/2617: t=9718000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 42 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2337/2617: t=9719000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 41 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2338/2617: t=9720000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 39 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2339/2617: t=9721000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 38 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2340/2617: t=9722000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 36 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2341/2617: t=9723000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 35 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2342/2617: t=9724000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 33 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2343/2617: t=9725000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 32 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2344/2617: t=9726000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 30 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2345/2617: t=9727000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 29 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2346/2617: t=9728000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 28 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2347/2617: t=9729000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 26 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2348/2617: t=9730000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 25 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2349/2617: t=9731000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 23 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2350/2617: t=9732000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 22 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2351/2617: t=9733000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 20 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2352/2617: t=9734000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 19 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2353/2617: t=9735000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 17 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2354/2617: t=9736000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 16 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2355/2617: t=9737000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 15 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2356/2617: t=9738000.0 yr, dE/E0=1.98e-06, N=1744
  Estimated time remaining to complete simulation: 6 hours, 13 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1174
Remaining particles: 1743
Output 2357/2617: t=9738369.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 12 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2358/2617: t=9740000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 10 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2359/2617: t=9741000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 9 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2360/2617: t=9742000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 7 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2361/2617: t=9743000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 6 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2362/2617: t=9744000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 5 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2363/2617: t=9745000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 3 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2364/2617: t=9746000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 2 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2365/2617: t=9747000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 6 hours, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2366/2617: t=9748000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 59 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2367/2617: t=9749000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 57 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2368/2617: t=9750000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 56 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2369/2617: t=9751000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 54 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2370/2617: t=9752000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 53 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2371/2617: t=9753000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 52 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2372/2617: t=9754000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 50 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2373/2617: t=9755000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 49 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2374/2617: t=9756000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 47 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2375/2617: t=9757000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 46 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2376/2617: t=9758000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 44 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2377/2617: t=9759000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 43 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2378/2617: t=9760000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 41 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2379/2617: t=9761000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 40 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2380/2617: t=9762000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 39 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2381/2617: t=9763000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 37 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2382/2617: t=9764000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 36 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2383/2617: t=9765000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 34 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2384/2617: t=9766000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 33 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2385/2617: t=9767000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 31 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2386/2617: t=9768000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 30 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2387/2617: t=9769000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 28 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2388/2617: t=9770000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 27 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2389/2617: t=9771000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 26 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2390/2617: t=9772000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 24 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2391/2617: t=9773000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 23 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2392/2617: t=9774000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 21 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2393/2617: t=9775000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 20 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2394/2617: t=9776000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 18 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2395/2617: t=9777000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 17 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2396/2617: t=9778000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 16 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2397/2617: t=9779000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 14 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2398/2617: t=9780000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 13 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2399/2617: t=9781000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 11 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2400/2617: t=9782000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 10 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2401/2617: t=9783000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 8 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2402/2617: t=9784000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 7 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2403/2617: t=9785000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 5 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2404/2617: t=9786000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 4 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2405/2617: t=9787000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 3 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2406/2617: t=9788000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 1 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2407/2617: t=9789000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 5 hours, 12 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2408/2617: t=9790000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 58 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2409/2617: t=9791000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 57 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2410/2617: t=9792000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 55 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2411/2617: t=9793000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 54 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2412/2617: t=9794000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 53 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2413/2617: t=9795000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 51 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2414/2617: t=9796000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 50 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2415/2617: t=9797000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 48 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2416/2617: t=9798000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 47 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2417/2617: t=9799000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 45 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2418/2617: t=9800000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 44 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2419/2617: t=9801000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 42 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2420/2617: t=9802000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 41 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2421/2617: t=9803000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 40 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2422/2617: t=9804000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 38 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2423/2617: t=9805000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 37 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2424/2617: t=9806000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 35 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2425/2617: t=9807000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 34 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2426/2617: t=9808000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 32 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2427/2617: t=9809000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 31 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2428/2617: t=9810000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 29 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2429/2617: t=9811000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 28 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2430/2617: t=9812000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 27 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2431/2617: t=9813000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 25 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2432/2617: t=9814000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 24 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2433/2617: t=9815000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 22 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2434/2617: t=9816000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 21 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2435/2617: t=9817000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 19 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2436/2617: t=9818000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 18 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2437/2617: t=9819000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 17 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2438/2617: t=9820000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 15 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2439/2617: t=9821000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 14 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2440/2617: t=9822000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 12 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2441/2617: t=9823000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 11 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2442/2617: t=9824000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 9 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2443/2617: t=9825000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 8 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2444/2617: t=9826000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 6 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2445/2617: t=9827000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 5 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2446/2617: t=9828000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 4 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2447/2617: t=9829000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 2 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2448/2617: t=9830000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 4 hours, 1 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2449/2617: t=9831000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 59 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2450/2617: t=9832000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 58 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2451/2617: t=9833000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 56 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2452/2617: t=9834000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 55 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2453/2617: t=9835000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 54 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2454/2617: t=9836000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 52 minutes, 39 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2455/2617: t=9837000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 51 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2456/2617: t=9838000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 49 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2457/2617: t=9839000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 48 minutes, 21 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2458/2617: t=9840000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 46 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2459/2617: t=9841000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 45 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2460/2617: t=9842000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 44 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2461/2617: t=9843000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 42 minutes, 36 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2462/2617: t=9844000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 41 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2463/2617: t=9845000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 39 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2464/2617: t=9846000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 38 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2465/2617: t=9847000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 36 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2466/2617: t=9848000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 35 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2467/2617: t=9849000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 34 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2468/2617: t=9850000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 32 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2469/2617: t=9851000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 31 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2470/2617: t=9852000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 29 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2471/2617: t=9853000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 28 minutes, 18 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2472/2617: t=9854000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 26 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2473/2617: t=9855000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 25 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2474/2617: t=9856000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 24 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2475/2617: t=9857000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 22 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2476/2617: t=9858000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 21 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2477/2617: t=9859000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 19 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2478/2617: t=9860000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 18 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2479/2617: t=9861000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 16 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2480/2617: t=9862000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 15 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2481/2617: t=9863000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 14 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2482/2617: t=9864000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 12 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2483/2617: t=9865000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 11 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2484/2617: t=9866000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 9 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2485/2617: t=9867000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 8 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2486/2617: t=9868000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 6 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2487/2617: t=9869000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 5 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2488/2617: t=9870000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 4 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2489/2617: t=9871000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 2 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2490/2617: t=9872000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 3 hours, 1 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2491/2617: t=9873000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 59 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2492/2617: t=9874000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 58 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2493/2617: t=9875000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 56 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2494/2617: t=9876000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 55 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2495/2617: t=9877000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 53 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2496/2617: t=9878000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 52 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2497/2617: t=9879000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 51 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2498/2617: t=9880000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 49 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2499/2617: t=9881000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 48 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2500/2617: t=9882000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 46 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2501/2617: t=9883000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 45 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2502/2617: t=9884000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 44 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2503/2617: t=9885000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 42 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2504/2617: t=9886000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 41 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2505/2617: t=9887000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 39 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2506/2617: t=9888000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 38 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2507/2617: t=9889000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 36 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2508/2617: t=9890000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 35 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2509/2617: t=9891000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 33 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2510/2617: t=9892000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 32 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2511/2617: t=9893000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 31 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2512/2617: t=9894000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 29 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2513/2617: t=9895000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 28 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2514/2617: t=9896000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 26 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2515/2617: t=9897000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 25 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2516/2617: t=9898000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 23 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2517/2617: t=9899000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 22 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2518/2617: t=9900000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 21 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2519/2617: t=9901000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 19 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2520/2617: t=9902000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 18 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2521/2617: t=9903000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 16 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2522/2617: t=9904000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 15 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2523/2617: t=9905000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 13 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2524/2617: t=9906000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 12 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2525/2617: t=9907000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 11 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2526/2617: t=9908000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 9 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2527/2617: t=9909000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 8 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2528/2617: t=9910000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 6 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2529/2617: t=9911000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 5 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2530/2617: t=9912000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 3 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2531/2617: t=9913000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 2 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2532/2617: t=9914000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 2 hours, 1 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2533/2617: t=9915000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 59 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2534/2617: t=9916000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 58 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2535/2617: t=9917000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 56 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2536/2617: t=9918000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 55 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2537/2617: t=9919000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 53 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2538/2617: t=9920000.0 yr, dE/E0=1.98e-06, N=1743
  Estimated time remaining to complete simulation: 1 hours, 52 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
A particle escaped (r>exit_max_distance).
Removing escaped particle at index 1579
Remaining particles: 1742
Output 2539/2617: t=9920846.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 51 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2540/2617: t=9922000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 49 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2541/2617: t=9923000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 48 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2542/2617: t=9924000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2543/2617: t=9925000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 45 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2544/2617: t=9926000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 43 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2545/2617: t=9927000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 42 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2546/2617: t=9928000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 41 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2547/2617: t=9929000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 39 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2548/2617: t=9930000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 38 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2549/2617: t=9931000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 36 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2550/2617: t=9932000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 35 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2551/2617: t=9933000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 33 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2552/2617: t=9934000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 32 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2553/2617: t=9935000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 31 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2554/2617: t=9936000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 29 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2555/2617: t=9937000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 28 minutes, 16 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2556/2617: t=9938000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 26 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2557/2617: t=9939000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 25 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2558/2617: t=9940000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 24 minutes
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2559/2617: t=9941000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 22 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2560/2617: t=9942000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 21 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2561/2617: t=9943000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 19 minutes, 43 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2562/2617: t=9944000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 18 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2563/2617: t=9945000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 16 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2564/2617: t=9946000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 15 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2565/2617: t=9947000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 14 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2566/2617: t=9948000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 12 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2567/2617: t=9949000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 11 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2568/2617: t=9950000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 9 minutes, 44 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2569/2617: t=9951000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 8 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2570/2617: t=9952000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 6 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2571/2617: t=9953000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 5 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2572/2617: t=9954000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 4 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2573/2617: t=9955000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 2 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2574/2617: t=9956000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 hours, 1 minutes, 11 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2575/2617: t=9957000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 59 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2576/2617: t=9958000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 58 minutes, 20 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2577/2617: t=9959000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 56 minutes, 55 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2578/2617: t=9960000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 55 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2579/2617: t=9961000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 54 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2580/2617: t=9962000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 52 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2581/2617: t=9963000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 51 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2582/2617: t=9964000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 49 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2583/2617: t=9965000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 48 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2584/2617: t=9966000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 46 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2585/2617: t=9967000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 45 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2586/2617: t=9968000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 44 minutes, 5 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2587/2617: t=9969000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 42 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2588/2617: t=9970000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 41 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2589/2617: t=9971000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 39 minutes, 49 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2590/2617: t=9972000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 38 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2591/2617: t=9973000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 36 minutes, 58 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2592/2617: t=9974000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 35 minutes, 33 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2593/2617: t=9975000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 34 minutes, 8 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2594/2617: t=9976000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 32 minutes, 42 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2595/2617: t=9977000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 31 minutes, 17 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2596/2617: t=9978000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 29 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2597/2617: t=9979000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 28 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2598/2617: t=9980000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 27 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2599/2617: t=9981000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 25 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2600/2617: t=9982000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 24 minutes, 10 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2601/2617: t=9983000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 22 minutes, 45 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2602/2617: t=9984000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 21 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2603/2617: t=9985000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 19 minutes, 54 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2604/2617: t=9986000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 18 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2605/2617: t=9987000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 17 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2606/2617: t=9988000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 15 minutes, 38 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2607/2617: t=9989000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 14 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2608/2617: t=9990000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 12 minutes, 47 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2609/2617: t=9991000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 11 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2610/2617: t=9992000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 9 minutes, 57 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2611/2617: t=9993000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 8 minutes, 31 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2612/2617: t=9994000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 7 minutes, 6 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2613/2617: t=9995000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 5 minutes, 41 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2614/2617: t=9996000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 4 minutes, 15 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2615/2617: t=9997000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 2 minutes, 50 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2616/2617: t=9998000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 1 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 2617/2617: t=9999000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: 0 seconds
Output 2618/2617: t=10000000.0 yr, dE/E0=1.98e-06, N=1742
  Estimated time remaining to complete simulation: -1 months, 4 weeks, 1 days, 23 hours, 58 minutes, 35 seconds

Simulation complete.
Total runtime: 2 days, 14 hours, 1 minutes, 51 seconds

Krivov & Booth (2018) self-stirring check (Eqs. 9-10):
  NOTE: a giant planet is present; the two-population self-stirring model assumes no external perturber, so C_e below is only indicative.
  Final time:                 t = 1.000000e+07 yr
  Rayleigh outlier cut:       e > 5 sigma = 1.5831e-01 (sigma = median(e)/sqrt(2 ln 2) = 3.1662e-02)
  Stirred-disk check:         median(e) = 3.7280e-02 vs 30 x disk.emax = 9.6000e-04 -> stirred, cut applied
  Excluded MPs:               20 -- MP_750 (e = 0.7540), MP_481 (e = 0.7421), MP_615 (e = 0.6959), MP_646 (e = 0.6395), MP_639 (e = 0.6043), MP_237 (e = 0.5782), MP_383 (e = 0.5576), MP_380 (e = 0.5253), MP_174 (e = 0.4837), MP_391 (e = 0.4208), MP_374 (e = 0.3169), MP_634 (e = 0.2762), MP_365 (e = 0.2131), MP_599 (e = 0.2053), MP_630 (e = 0.1982), MP_440 (e = 0.1851), MP_34 (e = 0.1616), MP_28 (e = 0.1610), MP_778 (e = 0.1587), MP_85 (e = 0.1585)
  KS test of kept e vs Rayleigh: D = 0.1144, p = 4.99e-09  (WARNING: p < 0.05, kept e deviates from a Rayleigh distribution)
  RMS eccentricity (752 of 772 MPs): 5.105106e-02  (all MPs: 8.896209e-02)
  Belt geometry:              a = 100, da = 10, a/da = 10
  Masses:                     M_max = 4.504445e-08 Msun, M_disc = 2.936009e-06 Msun
  Implied stirring timescale: T = 2.944496e+12 yr
  Effective stirring factor:  C_e = 256.8021  (all MPs, no cut: 2368.0963)
  WARNING: C_e = 256.8021 >= 40 (Ida & Makino 1993 canonical value) -- this run stirs at or above the analytic self-stirring rate.
Saved archive: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.bin
Number of snapshots saved: 10009
Archive time range: 0.000e+00 yr to 1.000e+07 yr
Particle-name check: OK (10009 snapshots)
Loaded snapshot table from archive.
role
test_particle           1000
massive_planetesimal     800
star                       1
giant_planet               1
Name: count, dtype: int64
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/survival_fraction_vs_time.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/mean_semimajor_axis_vs_time.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/mean_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/rms_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/rms_inclination_vs_time.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/data/orbits_initial_final.csv
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/a_vs_e_initial_final.png
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/a_vs_i_initial_final.png
Inner plotted edge = 95.04 AU
Outer plotted edge = 104.92 AU
Saved: outputs/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian/figures/xy_initial_final.png
All summary figures saved.
```
