# SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc — Simulation Report

Config file: `config/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc.yaml`
Archive file: `outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc.bin`

## Provenance

- Run UUID: `4caad17a-0266-41c5-8a1e-1eea7bd8331c`
- Created: 2026-12-14T19:56:06-03:00
- Finished: 2026-12-14T21:00:38-03:00
- Wall runtime: 3862.6 s
- Outcome: completed
- Command: `src/simulation/run_simulation.py config/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc.yaml`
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
    - modified: `src/launch/push_outputs.py`
    - modified: `src/simulation/run_simulation.py`
    - modified: `src/utilities/provenance.py`
    - modified: `tests/test_push_outputs.py`
- Software: python 3.12.14, rebound 5.0.0, numpy 2.4.6, pandas 3.0.3, matplotlib 3.10.9, pyyaml 6.0.3
- Frozen config: `config.yaml` (this directory)
- Full environment: `environment.txt` (this directory)

## Simulation
- Name: SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc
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
- Mass: 0.3145707 Mjup
- a: 77.132335 au, e: 0.0, inc: 0.0 deg
- omega: 0.0 deg, Omega random: True
- t_peri_jd: 2451545.0, orbital_period_days: 247425.776, epoch_jd: 2451545.0

## Disk
- a: [95, 105] au
- a distribution: Lorentzian in ln a, mu_0 = 100 au, sigma = 1 au
- e: [0.0, 3.2e-05]
- inc: [0.0, 3.2e-05] deg

## Massive Planetesimals
- N: 800
- Mass-assignment method (config): loaded from CSV (mode=csv): variable=radius, path=src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_A/selected.csv, slope=2.5 (radii/masses read verbatim from file; disk mass computed from file, not split by a power law)
- **Mass is NOT uniform** across the 800 massive planetesimals:
  - min / median / max: 2.201214e-09 / 3.539820e-09 / 6.368760e-09 Msun
  - min / median / max: 7.328854e-04 / 1.178569e-03 / 2.120454e-03 Earth masses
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
Saving SimulationArchive to: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc.bin
No existing dump_data.json found; starting fresh run.
  Timestep: 1.000000e+00 (manual, integration.dt_yr)

Disk semimajor axes: Lorentzian in ln a, mu_0 = 100 AU, sigma = 1 AU -> peak mu = 99.995 AU, HWHM(ln a) = 0.01, truncated to [95, 105] AU

Massive planetesimal mass setup:
  Mode: distribution/csv  (planetesimal radii loaded from CSV; disk mass computed from file)
  Number of planetesimals: 800
  Mass spectrum: loaded from CSV (/home/elaines/debris-disk-pipeline/src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_A/selected.csv), slope=2.5, realized radius range [698.048, 994.679] km
  Per-MP mass (Earth masses): min=7.328854e-04 / median=1.178569e-03 / max=2.120454e-03
  Per-MP diameter (km, uniform sphere, rho = 1 g/cm**3): min=1396.097 / median=1635.643 / max=1989.359
  Total disk mass: 1.000000e+00 Earth masses (3.003490e-06 Msun)
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/distribution.csv
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/dohnanyi_per_particle.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/dohnanyi_differential_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/count_vs_mass_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/count_vs_radius_histogram.png

Stirrer-coverage check (Krivov & Booth 2018: N x delta_af >= delta_a):
  Stirrers inside the belt [95, 105]: N = 800
  delta_af = 8 sqrt(3) h_M a_M:  mean = 1.477438e+00, sum over stirrers = 1.181950e+03
  Belt width delta_a = 1.000000e+01
  Coverage ratio (sum delta_af / delta_a) = 118.195
  OK: stirrer feeding zones span the belt.

Beginning the main integration
Output 1/101: t=0.0 yr, dE/E0=0.00e+00, N=1802
  Estimated time remaining to complete simulation: 10 seconds
  Estimated time remaining to next output: 0 seconds
Output 2/101: t=100.0 yr, dE/E0=1.13e-12, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 3 seconds
  Estimated time remaining to next output: 13 seconds
Output 3/101: t=200.0 yr, dE/E0=1.07e-12, N=1802
  Estimated time remaining to complete simulation: 30 minutes, 41 seconds
  Estimated time remaining to next output: 18 seconds
Output 4/101: t=300.0 yr, dE/E0=6.62e-13, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 57 seconds
  Estimated time remaining to next output: 24 seconds
Output 5/101: t=400.0 yr, dE/E0=8.73e-13, N=1802
  Estimated time remaining to complete simulation: 45 minutes, 53 seconds
  Estimated time remaining to next output: 28 seconds
Output 6/101: t=500.0 yr, dE/E0=7.77e-13, N=1802
  Estimated time remaining to complete simulation: 49 minutes, 31 seconds
  Estimated time remaining to next output: 31 seconds
Output 7/101: t=600.0 yr, dE/E0=4.03e-13, N=1802
  Estimated time remaining to complete simulation: 49 minutes, 15 seconds
  Estimated time remaining to next output: 31 seconds
Output 8/101: t=700.0 yr, dE/E0=2.16e-13, N=1802
  Estimated time remaining to complete simulation: 48 minutes, 28 seconds
  Estimated time remaining to next output: 31 seconds
Output 9/101: t=800.0 yr, dE/E0=1.59e-12, N=1802
  Estimated time remaining to complete simulation: 47 minutes, 35 seconds
  Estimated time remaining to next output: 31 seconds
Output 10/101: t=900.0 yr, dE/E0=1.01e-13, N=1802
  Estimated time remaining to complete simulation: 46 minutes, 52 seconds
  Estimated time remaining to next output: 30 seconds
Output 11/101: t=1000.0 yr, dE/E0=7.16e-13, N=1802
  Estimated time remaining to complete simulation: 46 minutes, 5 seconds
  Estimated time remaining to next output: 30 seconds
Output 12/101: t=1100.0 yr, dE/E0=2.48e-12, N=1802
  Estimated time remaining to complete simulation: 45 minutes, 11 seconds
  Estimated time remaining to next output: 30 seconds
Output 13/101: t=1200.0 yr, dE/E0=5.67e-13, N=1802
  Estimated time remaining to complete simulation: 45 minutes, 5 seconds
  Estimated time remaining to next output: 30 seconds
Output 14/101: t=1300.0 yr, dE/E0=5.39e-13, N=1802
  Estimated time remaining to complete simulation: 45 minutes, 10 seconds
  Estimated time remaining to next output: 31 seconds
Output 15/101: t=1400.0 yr, dE/E0=1.56e-12, N=1802
  Estimated time remaining to complete simulation: 44 minutes, 42 seconds
  Estimated time remaining to next output: 31 seconds
Output 16/101: t=1500.0 yr, dE/E0=5.08e-13, N=1802
  Estimated time remaining to complete simulation: 44 minutes, 31 seconds
  Estimated time remaining to next output: 31 seconds
Output 17/101: t=1600.0 yr, dE/E0=6.02e-13, N=1802
  Estimated time remaining to complete simulation: 43 minutes, 35 seconds
  Estimated time remaining to next output: 31 seconds
Output 18/101: t=1700.0 yr, dE/E0=1.75e-14, N=1802
  Estimated time remaining to complete simulation: 43 minutes, 17 seconds
  Estimated time remaining to next output: 31 seconds
Output 19/101: t=1800.0 yr, dE/E0=1.05e-12, N=1802
  Estimated time remaining to complete simulation: 43 minutes, 4 seconds
  Estimated time remaining to next output: 31 seconds
Output 20/101: t=1900.0 yr, dE/E0=1.32e-12, N=1802
  Estimated time remaining to complete simulation: 42 minutes, 27 seconds
  Estimated time remaining to next output: 31 seconds
Output 21/101: t=2000.0 yr, dE/E0=2.27e-12, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 32 seconds
  Estimated time remaining to next output: 31 seconds
Output 22/101: t=2100.0 yr, dE/E0=3.39e-13, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 9 seconds
  Estimated time remaining to next output: 31 seconds
Output 23/101: t=2200.0 yr, dE/E0=4.15e-13, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 41 seconds
  Estimated time remaining to next output: 31 seconds
Output 24/101: t=2300.0 yr, dE/E0=5.25e-15, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 12 seconds
  Estimated time remaining to next output: 31 seconds
Output 25/101: t=2400.0 yr, dE/E0=1.25e-12, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 37 seconds
  Estimated time remaining to next output: 31 seconds
Output 26/101: t=2500.0 yr, dE/E0=8.19e-13, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 53 seconds
  Estimated time remaining to next output: 31 seconds
Output 27/101: t=2600.0 yr, dE/E0=8.44e-13, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 45 seconds
  Estimated time remaining to next output: 32 seconds
Output 28/101: t=2700.0 yr, dE/E0=1.94e-12, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 8 seconds
  Estimated time remaining to next output: 32 seconds
Output 29/101: t=2800.0 yr, dE/E0=2.19e-12, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 30 seconds
  Estimated time remaining to next output: 33 seconds
Output 30/101: t=2900.0 yr, dE/E0=2.89e-11, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 44 seconds
  Estimated time remaining to next output: 34 seconds
Output 31/101: t=3000.0 yr, dE/E0=2.87e-11, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 57 seconds
  Estimated time remaining to next output: 35 seconds
Output 32/101: t=3100.0 yr, dE/E0=2.91e-11, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 3 seconds
  Estimated time remaining to next output: 35 seconds
Output 33/101: t=3200.0 yr, dE/E0=2.60e-11, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 29 seconds
  Estimated time remaining to next output: 36 seconds
Output 34/101: t=3300.0 yr, dE/E0=1.11e-10, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 40 seconds
  Estimated time remaining to next output: 37 seconds
Output 35/101: t=3400.0 yr, dE/E0=9.88e-11, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 38 seconds
  Estimated time remaining to next output: 37 seconds
Output 36/101: t=3500.0 yr, dE/E0=9.93e-11, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 14 seconds
  Estimated time remaining to next output: 38 seconds
Output 37/101: t=3600.0 yr, dE/E0=1.03e-10, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 51 seconds
  Estimated time remaining to next output: 38 seconds
Output 38/101: t=3700.0 yr, dE/E0=1.02e-10, N=1802
  Estimated time remaining to complete simulation: 41 minutes, 10 seconds
  Estimated time remaining to next output: 39 seconds
Output 39/101: t=3800.0 yr, dE/E0=9.95e-11, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 32 seconds
  Estimated time remaining to next output: 39 seconds
Output 40/101: t=3900.0 yr, dE/E0=1.03e-10, N=1802
  Estimated time remaining to complete simulation: 40 minutes, 19 seconds
  Estimated time remaining to next output: 39 seconds
Output 41/101: t=4000.0 yr, dE/E0=1.02e-10, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 52 seconds
  Estimated time remaining to next output: 39 seconds
Output 42/101: t=4100.0 yr, dE/E0=1.00e-10, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 56 seconds
  Estimated time remaining to next output: 40 seconds
Output 43/101: t=4200.0 yr, dE/E0=9.76e-11, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 57 seconds
  Estimated time remaining to next output: 41 seconds
Output 44/101: t=4300.0 yr, dE/E0=1.04e-10, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 36 seconds
  Estimated time remaining to next output: 41 seconds
Output 45/101: t=4400.0 yr, dE/E0=1.01e-10, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 22 seconds
  Estimated time remaining to next output: 42 seconds
Output 46/101: t=4500.0 yr, dE/E0=1.01e-10, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 8 seconds
  Estimated time remaining to next output: 42 seconds
Output 47/101: t=4600.0 yr, dE/E0=7.74e-11, N=1802
  Estimated time remaining to complete simulation: 39 minutes, 8 seconds
  Estimated time remaining to next output: 43 seconds
Output 48/101: t=4700.0 yr, dE/E0=7.57e-11, N=1802
  Estimated time remaining to complete simulation: 38 minutes, 50 seconds
  Estimated time remaining to next output: 43 seconds
Output 49/101: t=4800.0 yr, dE/E0=7.75e-11, N=1802
  Estimated time remaining to complete simulation: 38 minutes, 38 seconds
  Estimated time remaining to next output: 44 seconds
Output 50/101: t=4900.0 yr, dE/E0=7.30e-11, N=1802
  Estimated time remaining to complete simulation: 38 minutes, 12 seconds
  Estimated time remaining to next output: 44 seconds
Output 51/101: t=5000.0 yr, dE/E0=7.70e-11, N=1802
  Estimated time remaining to complete simulation: 37 minutes, 45 seconds
  Estimated time remaining to next output: 45 seconds
Output 52/101: t=5100.0 yr, dE/E0=7.78e-11, N=1802
  Estimated time remaining to complete simulation: 37 minutes, 11 seconds
  Estimated time remaining to next output: 45 seconds
Output 53/101: t=5200.0 yr, dE/E0=7.66e-11, N=1802
  Estimated time remaining to complete simulation: 36 minutes, 47 seconds
  Estimated time remaining to next output: 45 seconds
Output 54/101: t=5300.0 yr, dE/E0=7.81e-11, N=1802
  Estimated time remaining to complete simulation: 36 minutes, 18 seconds
  Estimated time remaining to next output: 46 seconds
Output 55/101: t=5400.0 yr, dE/E0=7.51e-11, N=1802
  Estimated time remaining to complete simulation: 35 minutes, 41 seconds
  Estimated time remaining to next output: 46 seconds
Output 56/101: t=5500.0 yr, dE/E0=7.49e-11, N=1802
  Estimated time remaining to complete simulation: 35 minutes, 4 seconds
  Estimated time remaining to next output: 46 seconds
Output 57/101: t=5600.0 yr, dE/E0=7.64e-11, N=1802
  Estimated time remaining to complete simulation: 34 minutes, 35 seconds
  Estimated time remaining to next output: 47 seconds
Output 58/101: t=5700.0 yr, dE/E0=7.74e-11, N=1802
  Estimated time remaining to complete simulation: 33 minutes, 56 seconds
  Estimated time remaining to next output: 47 seconds
Output 59/101: t=5800.0 yr, dE/E0=7.59e-11, N=1802
  Estimated time remaining to complete simulation: 33 minutes, 13 seconds
  Estimated time remaining to next output: 47 seconds
Output 60/101: t=5900.0 yr, dE/E0=7.50e-11, N=1802
  Estimated time remaining to complete simulation: 32 minutes, 24 seconds
  Estimated time remaining to next output: 47 seconds
Output 61/101: t=6000.0 yr, dE/E0=7.79e-11, N=1802
  Estimated time remaining to complete simulation: 31 minutes, 36 seconds
  Estimated time remaining to next output: 47 seconds
Output 62/101: t=6100.0 yr, dE/E0=7.66e-11, N=1802
  Estimated time remaining to complete simulation: 30 minutes, 40 seconds
  Estimated time remaining to next output: 47 seconds
Output 63/101: t=6200.0 yr, dE/E0=7.66e-11, N=1802
  Estimated time remaining to complete simulation: 29 minutes, 54 seconds
  Estimated time remaining to next output: 47 seconds
Output 64/101: t=6300.0 yr, dE/E0=7.64e-11, N=1802
  Estimated time remaining to complete simulation: 29 minutes, 5 seconds
  Estimated time remaining to next output: 47 seconds
Output 65/101: t=6400.0 yr, dE/E0=7.64e-11, N=1802
  Estimated time remaining to complete simulation: 28 minutes, 15 seconds
  Estimated time remaining to next output: 47 seconds
Output 66/101: t=6500.0 yr, dE/E0=7.80e-11, N=1802
  Estimated time remaining to complete simulation: 27 minutes, 25 seconds
  Estimated time remaining to next output: 47 seconds
Output 67/101: t=6600.0 yr, dE/E0=7.58e-11, N=1802
  Estimated time remaining to complete simulation: 26 minutes, 33 seconds
  Estimated time remaining to next output: 46 seconds
Output 68/101: t=6700.0 yr, dE/E0=7.67e-11, N=1802
  Estimated time remaining to complete simulation: 25 minutes, 39 seconds
  Estimated time remaining to next output: 46 seconds
Output 69/101: t=6800.0 yr, dE/E0=7.60e-11, N=1802
  Estimated time remaining to complete simulation: 24 minutes, 48 seconds
  Estimated time remaining to next output: 46 seconds
Output 70/101: t=6900.0 yr, dE/E0=7.54e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 57 seconds
  Estimated time remaining to next output: 46 seconds
Output 71/101: t=7000.0 yr, dE/E0=7.68e-11, N=1802
  Estimated time remaining to complete simulation: 23 minutes, 2 seconds
  Estimated time remaining to next output: 46 seconds
Output 72/101: t=7100.0 yr, dE/E0=7.56e-11, N=1802
  Estimated time remaining to complete simulation: 22 minutes, 10 seconds
  Estimated time remaining to next output: 45 seconds
Output 73/101: t=7200.0 yr, dE/E0=7.67e-11, N=1802
  Estimated time remaining to complete simulation: 21 minutes, 17 seconds
  Estimated time remaining to next output: 45 seconds
Output 74/101: t=7300.0 yr, dE/E0=7.66e-11, N=1802
  Estimated time remaining to complete simulation: 20 minutes, 25 seconds
  Estimated time remaining to next output: 45 seconds
Output 75/101: t=7400.0 yr, dE/E0=7.70e-11, N=1802
  Estimated time remaining to complete simulation: 19 minutes, 32 seconds
  Estimated time remaining to next output: 45 seconds
Output 76/101: t=7500.0 yr, dE/E0=7.65e-11, N=1802
  Estimated time remaining to complete simulation: 18 minutes, 41 seconds
  Estimated time remaining to next output: 44 seconds
Output 77/101: t=7600.0 yr, dE/E0=7.54e-11, N=1802
  Estimated time remaining to complete simulation: 17 minutes, 49 seconds
  Estimated time remaining to next output: 44 seconds
Output 78/101: t=7700.0 yr, dE/E0=7.66e-11, N=1802
  Estimated time remaining to complete simulation: 16 minutes, 59 seconds
  Estimated time remaining to next output: 44 seconds
Output 79/101: t=7800.0 yr, dE/E0=7.65e-11, N=1802
  Estimated time remaining to complete simulation: 16 minutes, 9 seconds
  Estimated time remaining to next output: 44 seconds
Output 80/101: t=7900.0 yr, dE/E0=7.71e-11, N=1802
  Estimated time remaining to complete simulation: 15 minutes, 20 seconds
  Estimated time remaining to next output: 43 seconds
Output 81/101: t=8000.0 yr, dE/E0=7.60e-11, N=1802
  Estimated time remaining to complete simulation: 14 minutes, 30 seconds
  Estimated time remaining to next output: 43 seconds
Output 82/101: t=8100.0 yr, dE/E0=7.50e-11, N=1802
  Estimated time remaining to complete simulation: 13 minutes, 41 seconds
  Estimated time remaining to next output: 43 seconds
Output 83/101: t=8200.0 yr, dE/E0=7.85e-11, N=1802
  Estimated time remaining to complete simulation: 12 minutes, 53 seconds
  Estimated time remaining to next output: 42 seconds
Output 84/101: t=8300.0 yr, dE/E0=7.68e-11, N=1802
  Estimated time remaining to complete simulation: 12 minutes, 5 seconds
  Estimated time remaining to next output: 42 seconds
Output 85/101: t=8400.0 yr, dE/E0=7.49e-11, N=1802
  Estimated time remaining to complete simulation: 11 minutes, 17 seconds
  Estimated time remaining to next output: 42 seconds
Output 86/101: t=8500.0 yr, dE/E0=7.73e-11, N=1802
  Estimated time remaining to complete simulation: 10 minutes, 31 seconds
  Estimated time remaining to next output: 42 seconds
Output 87/101: t=8600.0 yr, dE/E0=7.65e-11, N=1802
  Estimated time remaining to complete simulation: 9 minutes, 46 seconds
  Estimated time remaining to next output: 41 seconds
Output 88/101: t=8700.0 yr, dE/E0=7.47e-11, N=1802
  Estimated time remaining to complete simulation: 9 minutes
  Estimated time remaining to next output: 41 seconds
Output 89/101: t=8800.0 yr, dE/E0=7.69e-11, N=1802
  Estimated time remaining to complete simulation: 8 minutes, 15 seconds
  Estimated time remaining to next output: 41 seconds
Output 90/101: t=8900.0 yr, dE/E0=7.74e-11, N=1802
  Estimated time remaining to complete simulation: 7 minutes, 31 seconds
  Estimated time remaining to next output: 41 seconds
Output 91/101: t=9000.0 yr, dE/E0=7.51e-11, N=1802
  Estimated time remaining to complete simulation: 6 minutes, 47 seconds
  Estimated time remaining to next output: 40 seconds
Output 92/101: t=9100.0 yr, dE/E0=7.82e-11, N=1802
  Estimated time remaining to complete simulation: 6 minutes, 5 seconds
  Estimated time remaining to next output: 40 seconds
Output 93/101: t=9200.0 yr, dE/E0=7.53e-11, N=1802
  Estimated time remaining to complete simulation: 5 minutes, 22 seconds
  Estimated time remaining to next output: 40 seconds
Output 94/101: t=9300.0 yr, dE/E0=7.56e-11, N=1802
  Estimated time remaining to complete simulation: 4 minutes, 40 seconds
  Estimated time remaining to next output: 40 seconds
Output 95/101: t=9400.0 yr, dE/E0=7.64e-11, N=1802
  Estimated time remaining to complete simulation: 3 minutes, 58 seconds
  Estimated time remaining to next output: 39 seconds
Output 96/101: t=9500.0 yr, dE/E0=7.88e-11, N=1802
  Estimated time remaining to complete simulation: 3 minutes, 17 seconds
  Estimated time remaining to next output: 39 seconds
Output 97/101: t=9600.0 yr, dE/E0=7.53e-11, N=1802
  Estimated time remaining to complete simulation: 2 minutes, 37 seconds
  Estimated time remaining to next output: 39 seconds
Output 98/101: t=9700.0 yr, dE/E0=7.50e-11, N=1802
  Estimated time remaining to complete simulation: 1 minutes, 57 seconds
  Estimated time remaining to next output: 39 seconds
Output 99/101: t=9800.0 yr, dE/E0=7.80e-11, N=1802
  Estimated time remaining to complete simulation: 1 minutes, 17 seconds
  Estimated time remaining to next output: 38 seconds
Output 100/101: t=9900.0 yr, dE/E0=7.43e-11, N=1802
  Estimated time remaining to complete simulation: 38 seconds
  Estimated time remaining to next output: 38 seconds
Output 101/101: t=10000.0 yr, dE/E0=7.72e-11, N=1802
  Estimated time remaining to complete simulation: 0 seconds

Simulation complete.
Total runtime: 1 hours, 4 minutes, 22 seconds

Krivov & Booth (2018) self-stirring check (Eqs. 9-10):
  NOTE: a giant planet is present; the two-population self-stirring model assumes no external perturber, so C_e below is only indicative.
  Final time:                 t = 1.000000e+04 yr
  Rayleigh outlier cut:       e > 5 sigma = 1.2170e-01 (sigma = median(e)/sqrt(2 ln 2) = 2.4341e-02)
  Stirred-disk check:         median(e) = 2.8659e-02 vs 30 x disk.emax = 9.6000e-04 -> stirred, cut applied
  Excluded MPs:               0
  KS test of kept e vs Rayleigh: D = 0.1367, p = 1.69e-13  (WARNING: p < 0.05, kept e deviates from a Rayleigh distribution)
  RMS eccentricity (800 of 800 MPs): 3.235442e-02  (all MPs: 3.235442e-02)
  Belt geometry:              a = 100, da = 10, a/da = 10
  Masses:                     M_max = 6.368760e-09 Msun, M_disc = 3.003490e-06 Msun
  Implied stirring timescale: T = 1.825138e+10 yr
  Effective stirring factor:  C_e = 286438.5486  (all MPs, no cut: 286438.5486)
  WARNING: C_e = 286438.5486 >= 40 (Ida & Makino 1993 canonical value) -- this run stirs at or above the analytic self-stirring rate.
Saved archive: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc.bin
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
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/survival_fraction_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/mean_semimajor_axis_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/mean_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/rms_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/rms_inclination_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/data/orbits_initial_final.csv
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/a_vs_e_initial_final.png
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/a_vs_i_initial_final.png
Inner plotted edge = 95.04 AU
Outer plotted edge = 104.92 AU
Saved: outputs/SS_800MP_1000TP_PSD2A_100Mearth_lorentzian_10kyr_dt100_wc/figures/xy_initial_final.png
All summary figures saved.
```
