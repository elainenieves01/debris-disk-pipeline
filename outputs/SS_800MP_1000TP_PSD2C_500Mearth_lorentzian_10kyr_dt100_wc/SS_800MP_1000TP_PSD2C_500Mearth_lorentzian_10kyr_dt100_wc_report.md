# SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc — Simulation Report

Config file: `config/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc.yaml`
Archive file: `outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc.bin`

## Provenance

- Run UUID: `518b4dd7-7af3-4327-b220-d1ac901e0340`
- Created: 2026-12-14T20:43:11-03:00
- Finished: 2026-12-14T23:09:52-03:00
- Wall runtime: 8793.9 s
- Outcome: completed
- Command: `src/simulation/run_simulation.py config/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc.yaml`
- Git commit: `04784e596042c3e2b008062f3c1db3e9e4264afe` (branch `main`) **(DIRTY — uncommitted tracked changes)**
    - modified: `README.md`
    - modified: `calibration/plot_lorentzian_rms_120au_cut.py`
    - modified: `calibration/plot_lorentzian_rms_e_overlay.py`
    - modified: `calibration/plot_lorentzian_rms_inc_overlay.py`
    - modified: `calibration/rms_e_lorentzian_overlay.png`
    - modified: `calibration/rms_e_lorentzian_overlay_120AU_cut.png`
    - modified: `calibration/rms_inc_lorentzian_overlay.png`
    - modified: `calibration/rms_inc_lorentzian_overlay_120AU_cut.png`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2A_100Mearth_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2A_1Mjup_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2A_500Mearth_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2B_100Mearth_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2B_1Mjup_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2B_500Mearth_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2C_100Mearth_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2C_1Mjup_lorentzian.yaml`
    - modified: `config/SS_800MP_1000TP_10Myr_PSD2C_500Mearth_lorentzian.yaml`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/SS_800MP_10Myr_1Mearth_slopeq2.5.bin.before_resume_0.32Myr`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/environment.txt`
    - modified: `outputs/SS_800MP_10Myr_1Mearth_slopeq2.5/run_metadata.yaml`
    - modified: `scripts/remote/launch_slurm.sh`
    - modified: `scripts/remote/launch_tmux.sh`
    - modified: `simulation_log.csv`
    - modified: `src/launch/push_outputs.py`
    - modified: `src/simulation/run_simulation.py`
    - modified: `src/utilities/provenance.py`
    - modified: `tests/test_push_outputs.py`
- Software: python 3.12.14, rebound 5.0.0, numpy 2.4.6, pandas 3.0.3, matplotlib 3.10.9, pyyaml 6.0.3
- Frozen config: `config.yaml` (this directory)
- Full environment: `environment.txt` (this directory)

## Simulation
- Name: SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc
- Output directory: outputs
- Dump/checkpoint enabled: True

## Units
- time = yr, length = AU, mass = Msun

## Integration
- Integrator: mercurius
- maxtime: 10000
- time_step: 100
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
- Final particle count: 1802
- Particles lost (escaped / unbound / other removal): 0
- Archive time range: 0.000000e+00 to 1.000000e+04
- Number of snapshots: 101

## Terminal Output

```
Saving SimulationArchive to: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc.bin
No existing dump_data.json found; starting fresh run.
  Timestep: 1.000000e+00 (manual, integration.dt_yr)

Disk semimajor axes: Lorentzian in ln a, mu_0 = 100 AU, sigma = 1 AU -> peak mu = 99.995 AU, HWHM(ln a) = 0.01, truncated to [95, 105] AU

Massive planetesimal mass setup:
  Mode: distribution/csv  (planetesimal radii loaded from CSV; disk mass computed from file)
  Number of planetesimals: 800
  Mass spectrum: loaded from CSV (/home/elaines/debris-disk-pipeline/src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_C/selected.csv), slope=4.2, realized radius range [226.352, 814.766] km
  Per-MP mass (Earth masses): min=3.215643e-04 / median=5.710737e-04 / max=1.499737e-02
  Per-MP diameter (km, uniform sphere, rho = 1 g/cm**3): min=452.704 / median=548.221 / max=1629.532
  Total disk mass: 1.000000e+00 Earth masses (3.003490e-06 Msun)
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/distribution.csv
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/dohnanyi_per_particle.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/dohnanyi_differential_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/count_vs_mass_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/count_vs_radius_histogram.png

Stirrer-coverage check (Krivov & Booth 2018: N x delta_af >= delta_a):
  Stirrers inside the belt [95, 105]: N = 800
  delta_af = 8 sqrt(3) h_M a_M:  mean = 1.321832e+00, sum over stirrers = 1.057466e+03
  Belt width delta_a = 1.000000e+01
  Coverage ratio (sum delta_af / delta_a) = 105.747
  OK: stirrer feeding zones span the belt.

Beginning the main integration
Output 1/101: t=0.0 yr, dE/E0=0.00e+00, N=1802
  Estimated time remaining to complete simulation: 11 seconds
  Estimated time remaining to next output: 0 seconds
Output 2/101: t=100.0 yr, dE/E0=3.04e-12, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 20 seconds
  Estimated time remaining to next output: 12 seconds
Output 3/101: t=200.0 yr, dE/E0=1.39e-12, N=1802
  Estimated time remaining to complete simulation: 31 minutes, 49 seconds
  Estimated time remaining to next output: 19 seconds
Output 4/101: t=300.0 yr, dE/E0=4.45e-12, N=1802
  Estimated time remaining to complete simulation: 38 minutes, 33 seconds
  Estimated time remaining to next output: 23 seconds
Output 5/101: t=400.0 yr, dE/E0=2.59e-12, N=1802
  Estimated time remaining to complete simulation: 44 minutes, 51 seconds
  Estimated time remaining to next output: 28 seconds
Output 6/101: t=500.0 yr, dE/E0=4.71e-11, N=1802
  Estimated time remaining to complete simulation: 51 minutes, 13 seconds
  Estimated time remaining to next output: 32 seconds
Output 7/101: t=600.0 yr, dE/E0=4.84e-11, N=1802
  Estimated time remaining to complete simulation: 57 minutes, 45 seconds
  Estimated time remaining to next output: 36 seconds
Output 8/101: t=700.0 yr, dE/E0=5.11e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 4 minutes, 29 seconds
  Estimated time remaining to next output: 41 seconds
Output 9/101: t=800.0 yr, dE/E0=6.66e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 10 minutes, 19 seconds
  Estimated time remaining to next output: 45 seconds
Output 10/101: t=900.0 yr, dE/E0=6.23e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 6 minutes, 40 seconds
  Estimated time remaining to next output: 43 seconds
Output 11/101: t=1000.0 yr, dE/E0=6.88e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 3 minutes, 30 seconds
  Estimated time remaining to next output: 42 seconds
Output 12/101: t=1100.0 yr, dE/E0=6.77e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 30 seconds
  Estimated time remaining to next output: 40 seconds
Output 13/101: t=1200.0 yr, dE/E0=6.23e-11, N=1802
  Estimated time remaining to complete simulation: 59 minutes, 2 seconds
  Estimated time remaining to next output: 40 seconds
Output 14/101: t=1300.0 yr, dE/E0=6.78e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 28 seconds
  Estimated time remaining to next output: 38 seconds
Output 15/101: t=1400.0 yr, dE/E0=6.58e-11, N=1802
  Estimated time remaining to complete simulation: 54 minutes, 8 seconds
  Estimated time remaining to next output: 37 seconds
Output 16/101: t=1500.0 yr, dE/E0=6.76e-11, N=1802
  Estimated time remaining to complete simulation: 52 minutes, 19 seconds
  Estimated time remaining to next output: 36 seconds
Output 17/101: t=1600.0 yr, dE/E0=6.40e-11, N=1802
  Estimated time remaining to complete simulation: 50 minutes, 17 seconds
  Estimated time remaining to next output: 35 seconds
Output 18/101: t=1700.0 yr, dE/E0=6.83e-11, N=1802
  Estimated time remaining to complete simulation: 48 minutes, 56 seconds
  Estimated time remaining to next output: 35 seconds
Output 19/101: t=1800.0 yr, dE/E0=6.42e-11, N=1802
  Estimated time remaining to complete simulation: 47 minutes, 49 seconds
  Estimated time remaining to next output: 34 seconds
Output 20/101: t=1900.0 yr, dE/E0=6.79e-11, N=1802
  Estimated time remaining to complete simulation: 46 minutes, 45 seconds
  Estimated time remaining to next output: 34 seconds
Output 21/101: t=2000.0 yr, dE/E0=6.52e-11, N=1802
  Estimated time remaining to complete simulation: 45 minutes, 18 seconds
  Estimated time remaining to next output: 33 seconds
Output 22/101: t=2100.0 yr, dE/E0=6.41e-11, N=1802
  Estimated time remaining to complete simulation: 43 minutes, 55 seconds
  Estimated time remaining to next output: 33 seconds
Output 23/101: t=2200.0 yr, dE/E0=6.60e-11, N=1802
  Estimated time remaining to complete simulation: 42 minutes, 31 seconds
  Estimated time remaining to next output: 32 seconds
Output 24/101: t=2300.0 yr, dE/E0=6.69e-11, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 7 seconds
  Estimated time remaining to next output: 32 seconds
Output 25/101: t=2400.0 yr, dE/E0=6.92e-11, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 48 seconds
  Estimated time remaining to next output: 31 seconds
Output 26/101: t=2500.0 yr, dE/E0=5.96e-11, N=1802
  Estimated time remaining to complete simulation: 38 minutes, 43 seconds
  Estimated time remaining to next output: 30 seconds
Output 27/101: t=2600.0 yr, dE/E0=6.58e-11, N=1802
  Estimated time remaining to complete simulation: 37 minutes, 55 seconds
  Estimated time remaining to next output: 30 seconds
Output 28/101: t=2700.0 yr, dE/E0=6.84e-11, N=1802
  Estimated time remaining to complete simulation: 37 minutes, 3 seconds
  Estimated time remaining to next output: 30 seconds
Output 29/101: t=2800.0 yr, dE/E0=6.64e-11, N=1802
  Estimated time remaining to complete simulation: 36 minutes, 18 seconds
  Estimated time remaining to next output: 30 seconds
Output 30/101: t=2900.0 yr, dE/E0=6.46e-11, N=1802
  Estimated time remaining to complete simulation: 35 minutes, 37 seconds
  Estimated time remaining to next output: 30 seconds
Output 31/101: t=3000.0 yr, dE/E0=6.64e-11, N=1802
  Estimated time remaining to complete simulation: 34 minutes, 53 seconds
  Estimated time remaining to next output: 29 seconds
Output 32/101: t=3100.0 yr, dE/E0=6.63e-11, N=1802
  Estimated time remaining to complete simulation: 34 minutes, 10 seconds
  Estimated time remaining to next output: 29 seconds
Output 33/101: t=3200.0 yr, dE/E0=6.79e-11, N=1802
  Estimated time remaining to complete simulation: 33 minutes, 29 seconds
  Estimated time remaining to next output: 29 seconds
Output 34/101: t=3300.0 yr, dE/E0=6.40e-11, N=1802
  Estimated time remaining to complete simulation: 32 minutes, 30 seconds
  Estimated time remaining to next output: 29 seconds
Output 35/101: t=3400.0 yr, dE/E0=6.24e-11, N=1802
  Estimated time remaining to complete simulation: 31 minutes, 39 seconds
  Estimated time remaining to next output: 28 seconds
Output 36/101: t=3500.0 yr, dE/E0=6.73e-11, N=1802
  Estimated time remaining to complete simulation: 30 minutes, 57 seconds
  Estimated time remaining to next output: 28 seconds
Output 37/101: t=3600.0 yr, dE/E0=6.51e-11, N=1802
  Estimated time remaining to complete simulation: 30 minutes, 20 seconds
  Estimated time remaining to next output: 28 seconds
Output 38/101: t=3700.0 yr, dE/E0=6.87e-11, N=1802
  Estimated time remaining to complete simulation: 29 minutes, 51 seconds
  Estimated time remaining to next output: 28 seconds
Output 39/101: t=3800.0 yr, dE/E0=6.21e-11, N=1802
  Estimated time remaining to complete simulation: 29 minutes, 7 seconds
  Estimated time remaining to next output: 28 seconds
Output 40/101: t=3900.0 yr, dE/E0=6.51e-11, N=1802
  Estimated time remaining to complete simulation: 28 minutes, 30 seconds
  Estimated time remaining to next output: 28 seconds
Output 41/101: t=4000.0 yr, dE/E0=6.89e-11, N=1802
  Estimated time remaining to complete simulation: 27 minutes, 51 seconds
  Estimated time remaining to next output: 27 seconds
Output 42/101: t=4100.0 yr, dE/E0=6.61e-11, N=1802
  Estimated time remaining to complete simulation: 27 minutes, 9 seconds
  Estimated time remaining to next output: 27 seconds
Output 43/101: t=4200.0 yr, dE/E0=6.54e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 31 seconds
  Estimated time remaining to next output: 27 seconds
Output 44/101: t=4300.0 yr, dE/E0=6.37e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 56 seconds
  Estimated time remaining to next output: 27 seconds
Output 45/101: t=4400.0 yr, dE/E0=6.67e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 22 seconds
  Estimated time remaining to next output: 27 seconds
Output 46/101: t=4500.0 yr, dE/E0=6.89e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 56 seconds
  Estimated time remaining to next output: 27 seconds
Output 47/101: t=4600.0 yr, dE/E0=6.20e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 47 seconds
  Estimated time remaining to next output: 27 seconds
Output 48/101: t=4700.0 yr, dE/E0=6.22e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 34 seconds
  Estimated time remaining to next output: 27 seconds
Output 49/101: t=4800.0 yr, dE/E0=6.87e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 16 seconds
  Estimated time remaining to next output: 28 seconds
Output 50/101: t=4900.0 yr, dE/E0=6.42e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 55 seconds
  Estimated time remaining to next output: 28 seconds
Output 51/101: t=5000.0 yr, dE/E0=6.78e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 26 seconds
  Estimated time remaining to next output: 28 seconds
Output 52/101: t=5100.0 yr, dE/E0=6.50e-11, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 55 seconds
  Estimated time remaining to next output: 28 seconds
Output 53/101: t=5200.0 yr, dE/E0=6.39e-11, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 25 seconds
  Estimated time remaining to next output: 28 seconds
Output 54/101: t=5300.0 yr, dE/E0=6.85e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes, 53 seconds
  Estimated time remaining to next output: 27 seconds
Output 55/101: t=5400.0 yr, dE/E0=6.68e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes, 27 seconds
  Estimated time remaining to next output: 27 seconds
Output 56/101: t=5500.0 yr, dE/E0=6.15e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes, 2 seconds
  Estimated time remaining to next output: 28 seconds
Output 57/101: t=5600.0 yr, dE/E0=6.83e-11, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 43 seconds
  Estimated time remaining to next output: 28 seconds
Output 58/101: t=5700.0 yr, dE/E0=6.78e-11, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 23 seconds
  Estimated time remaining to next output: 28 seconds
Output 59/101: t=5800.0 yr, dE/E0=6.58e-11, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 1 seconds
  Estimated time remaining to next output: 28 seconds
Output 60/101: t=5900.0 yr, dE/E0=6.38e-11, N=1802
  Estimated time remaining to complete simulation: 19 minutes, 33 seconds
  Estimated time remaining to next output: 28 seconds
Output 61/101: t=6000.0 yr, dE/E0=6.17e-11, N=1802
  Estimated time remaining to complete simulation: 19 minutes, 1 seconds
  Estimated time remaining to next output: 28 seconds
Output 62/101: t=6100.0 yr, dE/E0=6.79e-11, N=1802
  Estimated time remaining to complete simulation: 19 minutes, 39 seconds
  Estimated time remaining to next output: 30 seconds
Output 63/101: t=6200.0 yr, dE/E0=6.55e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes
  Estimated time remaining to next output: 33 seconds
Output 64/101: t=6300.0 yr, dE/E0=6.47e-11, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 17 seconds
  Estimated time remaining to next output: 36 seconds
Output 65/101: t=6400.0 yr, dE/E0=6.72e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 25 seconds
  Estimated time remaining to next output: 39 seconds
Output 66/101: t=6500.0 yr, dE/E0=6.51e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 18 seconds
  Estimated time remaining to next output: 41 seconds
Output 67/101: t=6600.0 yr, dE/E0=6.78e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 4 seconds
  Estimated time remaining to next output: 44 seconds
Output 68/101: t=6700.0 yr, dE/E0=6.70e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 44 seconds
  Estimated time remaining to next output: 46 seconds
Output 69/101: t=6800.0 yr, dE/E0=6.41e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 19 seconds
  Estimated time remaining to next output: 49 seconds
Output 70/101: t=6900.0 yr, dE/E0=6.56e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 50 seconds
  Estimated time remaining to next output: 51 seconds
Output 71/101: t=7000.0 yr, dE/E0=6.98e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 59 seconds
  Estimated time remaining to next output: 53 seconds
Output 72/101: t=7100.0 yr, dE/E0=6.17e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 44 seconds
  Estimated time remaining to next output: 55 seconds
Output 73/101: t=7200.0 yr, dE/E0=6.44e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 32 seconds
  Estimated time remaining to next output: 56 seconds
Output 74/101: t=7300.0 yr, dE/E0=6.56e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 13 seconds
  Estimated time remaining to next output: 58 seconds
Output 75/101: t=7400.0 yr, dE/E0=6.46e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 46 seconds
  Estimated time remaining to next output: 59 seconds
Output 76/101: t=7500.0 yr, dE/E0=6.71e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 1 seconds
Output 77/101: t=7600.0 yr, dE/E0=6.26e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 3 seconds
Output 78/101: t=7700.0 yr, dE/E0=6.80e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 3 seconds
  Estimated time remaining to next output: 1 minutes, 5 seconds
Output 79/101: t=7800.0 yr, dE/E0=6.50e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 23 seconds
  Estimated time remaining to next output: 1 minutes, 6 seconds
Output 80/101: t=7900.0 yr, dE/E0=6.69e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 7 seconds
Output 81/101: t=8000.0 yr, dE/E0=6.57e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 82/101: t=8100.0 yr, dE/E0=6.62e-11, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 22 seconds
  Estimated time remaining to next output: 1 minutes, 10 seconds
Output 83/101: t=8200.0 yr, dE/E0=6.53e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes, 27 seconds
  Estimated time remaining to next output: 1 minutes, 11 seconds
Output 84/101: t=8300.0 yr, dE/E0=6.91e-11, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 12 seconds
Output 85/101: t=8400.0 yr, dE/E0=6.34e-11, N=1802
  Estimated time remaining to complete simulation: 19 minutes, 29 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 86/101: t=8500.0 yr, dE/E0=6.62e-11, N=1802
  Estimated time remaining to complete simulation: 18 minutes, 34 seconds
  Estimated time remaining to next output: 1 minutes, 14 seconds
Output 87/101: t=8600.0 yr, dE/E0=6.51e-11, N=1802
  Estimated time remaining to complete simulation: 17 minutes, 37 seconds
  Estimated time remaining to next output: 1 minutes, 15 seconds
Output 88/101: t=8700.0 yr, dE/E0=6.59e-11, N=1802
  Estimated time remaining to complete simulation: 16 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 16 seconds
Output 89/101: t=8800.0 yr, dE/E0=6.54e-11, N=1802
  Estimated time remaining to complete simulation: 15 minutes, 28 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 90/101: t=8900.0 yr, dE/E0=7.34e-11, N=1802
  Estimated time remaining to complete simulation: 14 minutes, 24 seconds
  Estimated time remaining to next output: 1 minutes, 18 seconds
Output 91/101: t=9000.0 yr, dE/E0=7.17e-11, N=1802
  Estimated time remaining to complete simulation: 13 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 19 seconds
Output 92/101: t=9100.0 yr, dE/E0=7.28e-11, N=1802
  Estimated time remaining to complete simulation: 12 minutes, 2 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 93/101: t=9200.0 yr, dE/E0=7.30e-11, N=1802
  Estimated time remaining to complete simulation: 10 minutes, 46 seconds
  Estimated time remaining to next output: 1 minutes, 20 seconds
Output 94/101: t=9300.0 yr, dE/E0=7.22e-11, N=1802
  Estimated time remaining to complete simulation: 9 minutes, 30 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 95/101: t=9400.0 yr, dE/E0=7.30e-11, N=1802
  Estimated time remaining to complete simulation: 8 minutes, 13 seconds
  Estimated time remaining to next output: 1 minutes, 22 seconds
Output 96/101: t=9500.0 yr, dE/E0=7.23e-11, N=1802
  Estimated time remaining to complete simulation: 6 minutes, 56 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 97/101: t=9600.0 yr, dE/E0=7.41e-11, N=1802
  Estimated time remaining to complete simulation: 5 minutes, 35 seconds
  Estimated time remaining to next output: 1 minutes, 23 seconds
Output 98/101: t=9700.0 yr, dE/E0=7.08e-11, N=1802
  Estimated time remaining to complete simulation: 4 minutes, 14 seconds
  Estimated time remaining to next output: 1 minutes, 24 seconds
Output 99/101: t=9800.0 yr, dE/E0=7.17e-11, N=1802
  Estimated time remaining to complete simulation: 2 minutes, 51 seconds
  Estimated time remaining to next output: 1 minutes, 25 seconds
Output 100/101: t=9900.0 yr, dE/E0=7.03e-11, N=1802
  Estimated time remaining to complete simulation: 1 minutes, 26 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 101/101: t=10000.0 yr, dE/E0=7.44e-11, N=1802
  Estimated time remaining to complete simulation: 0 seconds

Simulation complete.
Total runtime: 2 hours, 26 minutes, 33 seconds

Krivov & Booth (2018) self-stirring check (Eqs. 9-10):
  NOTE: a giant planet is present; the two-population self-stirring model assumes no external perturber, so C_e below is only indicative.
  Final time:                 t = 1.000000e+04 yr
  Rayleigh outlier cut:       e > 5 sigma = 4.9022e-02 (sigma = median(e)/sqrt(2 ln 2) = 9.8044e-03)
  Stirred-disk check:         median(e) = 1.1544e-02 vs 30 x disk.emax = 9.6000e-04 -> stirred, cut applied
  Excluded MPs:               1 -- MP_750 (e = 0.0500)
  KS test of kept e vs Rayleigh: D = 0.0501, p = 0.035  (WARNING: p < 0.05, kept e deviates from a Rayleigh distribution)
  RMS eccentricity (799 of 800 MPs): 1.418514e-02  (all MPs: 1.428601e-02)
  Belt geometry:              a = 100, da = 10, a/da = 10
  Masses:                     M_max = 4.504445e-08 Msun, M_disc = 3.003490e-06 Msun
  Implied stirring timescale: T = 4.939636e+11 yr
  Effective stirring factor:  C_e = 1496.3937  (all MPs, no cut: 1539.4110)
  WARNING: C_e = 1496.3937 >= 40 (Ida & Makino 1993 canonical value) -- this run stirs at or above the analytic self-stirring rate.
Saved archive: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc.bin
Number of snapshots saved: 101
Archive time range: 0.000e+00 yr to 1.000e+04 yr
Particle-name check: OK (101 snapshots)
Loaded snapshot table from archive.
role
test_particle           1000
massive_planetesimal     800
star                       1
giant_planet               1
Name: count, dtype: int64
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/survival_fraction_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/mean_semimajor_axis_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/mean_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/rms_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/rms_inclination_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/data/orbits_initial_final.csv
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/a_vs_e_initial_final.png
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/a_vs_i_initial_final.png
Inner plotted edge = 95.04 AU
Outer plotted edge = 104.92 AU
Saved: outputs/SS_800MP_1000TP_PSD2C_500Mearth_lorentzian_10kyr_dt100_wc/figures/xy_initial_final.png
All summary figures saved.
```
