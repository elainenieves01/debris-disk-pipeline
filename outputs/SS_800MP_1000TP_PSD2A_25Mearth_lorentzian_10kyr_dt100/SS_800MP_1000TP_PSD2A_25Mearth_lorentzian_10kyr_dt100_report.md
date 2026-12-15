# SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100 — Simulation Report

Config file: `config/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100.yaml`
Archive file: `outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100.bin`

## Provenance

- Run UUID: `d9a4d098-b2a8-41a2-8b67-49123db5f55d`
- Created: 2026-12-14T16:21:36+00:00
- Finished: 2026-12-14T19:56:07+00:00
- Wall runtime: 12858.7 s
- Outcome: completed
- Command: `src/simulation/run_simulation.py config/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100.yaml`
- Git: not available (run from a non-repo checkout)
- Software: python 3.12.14, rebound 5.0.0, numpy 2.4.6, pandas 3.0.3, matplotlib 3.10.9, pyyaml 6.0.3
- Frozen config: `config.yaml` (this directory)
- Full environment: `environment.txt` (this directory)

## Simulation
- Name: SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100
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
- Mass: 0.07864268 Mjup
- a: 82.913392 au, e: 0.0, inc: 0.0 deg
- omega: 0.0 deg, Omega random: True
- t_peri_jd: 2451545.0, orbital_period_days: 275757.447, epoch_jd: 2451545.0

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
- Final particle count: 1800
- Particles lost (escaped / unbound / other removal): 2
- Archive time range: 0.000000e+00 to 1.000000e+04
- Number of snapshots: 101

## Terminal Output

```
Saving SimulationArchive to: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100.bin
No existing dump_data.json found; starting fresh run.
  Timestep: 1.000000e+00 (manual, integration.dt_yr)

Disk semimajor axes: Lorentzian in ln a, mu_0 = 100 AU, sigma = 1 AU -> peak mu = 99.995 AU, HWHM(ln a) = 0.01, truncated to [95, 105] AU

Massive planetesimal mass setup:
  Mode: distribution/csv  (planetesimal radii loaded from CSV; disk mass computed from file)
  Number of planetesimals: 800
  Mass spectrum: loaded from CSV (/hadoop_data/home/elaine.nieves/debris-disk-pipeline/src/mass_models/Plantesimal_Size_Dist_2_1Mearth/model_A/selected.csv), slope=2.5, realized radius range [698.048, 994.679] km
  Per-MP mass (Earth masses): min=7.328854e-04 / median=1.178569e-03 / max=2.120454e-03
  Per-MP diameter (km, uniform sphere, rho = 1 g/cm**3): min=1396.097 / median=1635.643 / max=1989.359
  Total disk mass: 1.000000e+00 Earth masses (3.003490e-06 Msun)
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/distribution.csv
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/dohnanyi_per_particle.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/dohnanyi_differential_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/count_vs_mass_histogram.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/count_vs_radius_histogram.png

Stirrer-coverage check (Krivov & Booth 2018: N x delta_af >= delta_a):
  Stirrers inside the belt [95, 105]: N = 800
  delta_af = 8 sqrt(3) h_M a_M:  mean = 1.477438e+00, sum over stirrers = 1.181950e+03
  Belt width delta_a = 1.000000e+01
  Coverage ratio (sum delta_af / delta_a) = 118.195
  OK: stirrer feeding zones span the belt.

Beginning the main integration
Output 1/101: t=0.0 yr, dE/E0=0.00e+00, N=1802
  Estimated time remaining to complete simulation: 23 seconds
  Estimated time remaining to next output: 0 seconds
Output 2/101: t=100.0 yr, dE/E0=1.88e-12, N=1802
  Estimated time remaining to complete simulation: 32 minutes, 28 seconds
  Estimated time remaining to next output: 19 seconds
Output 3/101: t=200.0 yr, dE/E0=2.03e-13, N=1802
  Estimated time remaining to complete simulation: 44 minutes, 35 seconds
  Estimated time remaining to next output: 27 seconds
Output 4/101: t=300.0 yr, dE/E0=2.06e-12, N=1802
  Estimated time remaining to complete simulation: 59 minutes, 19 seconds
  Estimated time remaining to next output: 36 seconds
Output 5/101: t=400.0 yr, dE/E0=2.04e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 8 minutes, 6 seconds
  Estimated time remaining to next output: 42 seconds
Output 6/101: t=500.0 yr, dE/E0=2.37e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 11 minutes, 53 seconds
  Estimated time remaining to next output: 45 seconds
Output 7/101: t=600.0 yr, dE/E0=1.34e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 12 minutes, 14 seconds
  Estimated time remaining to next output: 46 seconds
Output 8/101: t=700.0 yr, dE/E0=2.92e-13, N=1802
  Estimated time remaining to complete simulation: 1 hours, 10 minutes, 28 seconds
  Estimated time remaining to next output: 45 seconds
Output 9/101: t=800.0 yr, dE/E0=2.06e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 8 minutes, 46 seconds
  Estimated time remaining to next output: 44 seconds
Output 10/101: t=900.0 yr, dE/E0=3.72e-13, N=1802
  Estimated time remaining to complete simulation: 1 hours, 7 minutes, 54 seconds
  Estimated time remaining to next output: 44 seconds
Output 11/101: t=1000.0 yr, dE/E0=1.86e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 6 minutes, 3 seconds
  Estimated time remaining to next output: 44 seconds
Output 12/101: t=1100.0 yr, dE/E0=1.90e-12, N=1802
  Estimated time remaining to complete simulation: 1 hours, 4 minutes, 27 seconds
  Estimated time remaining to next output: 43 seconds
Output 13/101: t=1200.0 yr, dE/E0=6.21e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 4 minutes, 1 seconds
  Estimated time remaining to next output: 43 seconds
Output 14/101: t=1300.0 yr, dE/E0=6.01e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 3 minutes, 58 seconds
  Estimated time remaining to next output: 44 seconds
Output 15/101: t=1400.0 yr, dE/E0=6.18e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 2 minutes, 25 seconds
  Estimated time remaining to next output: 43 seconds
Output 16/101: t=1500.0 yr, dE/E0=5.89e-11, N=1802
  Estimated time remaining to complete simulation: 1 hours, 1 minutes, 22 seconds
  Estimated time remaining to next output: 43 seconds
Output 17/101: t=1600.0 yr, dE/E0=6.33e-11, N=1802
  Estimated time remaining to complete simulation: 59 minutes, 53 seconds
  Estimated time remaining to next output: 42 seconds
Output 18/101: t=1700.0 yr, dE/E0=6.14e-11, N=1802
  Estimated time remaining to complete simulation: 59 minutes, 46 seconds
  Estimated time remaining to next output: 43 seconds
Output 19/101: t=1800.0 yr, dE/E0=5.95e-11, N=1802
  Estimated time remaining to complete simulation: 59 minutes, 49 seconds
  Estimated time remaining to next output: 43 seconds
Output 20/101: t=1900.0 yr, dE/E0=6.05e-11, N=1802
  Estimated time remaining to complete simulation: 58 minutes, 49 seconds
  Estimated time remaining to next output: 43 seconds
Output 21/101: t=2000.0 yr, dE/E0=6.12e-11, N=1802
  Estimated time remaining to complete simulation: 58 minutes, 6 seconds
  Estimated time remaining to next output: 43 seconds
Output 22/101: t=2100.0 yr, dE/E0=5.79e-11, N=1802
  Estimated time remaining to complete simulation: 57 minutes, 15 seconds
  Estimated time remaining to next output: 43 seconds
Output 23/101: t=2200.0 yr, dE/E0=6.18e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 28 seconds
  Estimated time remaining to next output: 43 seconds
Output 24/101: t=2300.0 yr, dE/E0=6.32e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 17 seconds
  Estimated time remaining to next output: 43 seconds
Output 25/101: t=2400.0 yr, dE/E0=5.90e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 28 seconds
  Estimated time remaining to next output: 44 seconds
Output 26/101: t=2500.0 yr, dE/E0=6.07e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 27 seconds
  Estimated time remaining to next output: 45 seconds
Output 27/101: t=2600.0 yr, dE/E0=6.21e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 20 seconds
  Estimated time remaining to next output: 45 seconds
Output 28/101: t=2700.0 yr, dE/E0=6.01e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 15 seconds
  Estimated time remaining to next output: 46 seconds
Output 29/101: t=2800.0 yr, dE/E0=5.94e-11, N=1802
  Estimated time remaining to complete simulation: 56 minutes, 38 seconds
  Estimated time remaining to next output: 47 seconds
Massive planetesimal was removed at index 619 for unbound orbit (e=1417.696802)
Remaining particles: 1801
Massive planetesimal was removed at index 588 for unbound orbit (e=1422.718470)
Remaining particles: 1800
Output 30/101: t=2900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 56 minutes, 8 seconds
  Estimated time remaining to next output: 47 seconds
Output 31/101: t=3000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 6 minutes, 9 seconds
  Estimated time remaining to next output: 56 seconds
Output 32/101: t=3100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 14 minutes, 7 seconds
  Estimated time remaining to next output: 1 minutes, 4 seconds
Output 33/101: t=3200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 18 minutes, 53 seconds
  Estimated time remaining to next output: 1 minutes, 9 seconds
Output 34/101: t=3300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 22 minutes, 1 seconds
  Estimated time remaining to next output: 1 minutes, 13 seconds
Output 35/101: t=3400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 24 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 17 seconds
Output 36/101: t=3500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 28 minutes, 25 seconds
  Estimated time remaining to next output: 1 minutes, 21 seconds
Output 37/101: t=3600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 32 minutes, 40 seconds
  Estimated time remaining to next output: 1 minutes, 26 seconds
Output 38/101: t=3700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 36 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 31 seconds
Output 39/101: t=3800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 44 minutes, 4 seconds
  Estimated time remaining to next output: 1 minutes, 40 seconds
Output 40/101: t=3900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 44 minutes, 19 seconds
  Estimated time remaining to next output: 1 minutes, 42 seconds
Output 41/101: t=4000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 45 minutes, 52 seconds
  Estimated time remaining to next output: 1 minutes, 45 seconds
Output 42/101: t=4100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 32 seconds
  Estimated time remaining to next output: 1 minutes, 48 seconds
Output 43/101: t=4200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 47 minutes, 9 seconds
  Estimated time remaining to next output: 1 minutes, 50 seconds
Output 44/101: t=4300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 52 seconds
Output 45/101: t=4400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 47 minutes, 12 seconds
  Estimated time remaining to next output: 1 minutes, 54 seconds
Output 46/101: t=4500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 59 seconds
  Estimated time remaining to next output: 1 minutes, 56 seconds
Output 47/101: t=4600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 48 seconds
  Estimated time remaining to next output: 1 minutes, 58 seconds
Output 48/101: t=4700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 43 seconds
  Estimated time remaining to next output: 2 minutes
Output 49/101: t=4800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 46 minutes, 20 seconds
  Estimated time remaining to next output: 2 minutes, 2 seconds
Output 50/101: t=4900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 44 minutes, 55 seconds
  Estimated time remaining to next output: 2 minutes, 3 seconds
Output 51/101: t=5000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 44 minutes, 5 seconds
  Estimated time remaining to next output: 2 minutes, 4 seconds
Output 52/101: t=5100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 42 minutes, 26 seconds
  Estimated time remaining to next output: 2 minutes, 5 seconds
Output 53/101: t=5200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 40 minutes, 18 seconds
  Estimated time remaining to next output: 2 minutes, 5 seconds
Output 54/101: t=5300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 38 minutes, 23 seconds
  Estimated time remaining to next output: 2 minutes, 5 seconds
Output 55/101: t=5400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 36 minutes, 20 seconds
  Estimated time remaining to next output: 2 minutes, 5 seconds
Output 56/101: t=5500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 34 minutes, 33 seconds
  Estimated time remaining to next output: 2 minutes, 6 seconds
Output 57/101: t=5600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 33 minutes, 16 seconds
  Estimated time remaining to next output: 2 minutes, 7 seconds
Output 58/101: t=5700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 32 minutes, 49 seconds
  Estimated time remaining to next output: 2 minutes, 9 seconds
Output 59/101: t=5800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 31 minutes, 28 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 60/101: t=5900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 29 minutes, 20 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 61/101: t=6000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 26 minutes, 55 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 62/101: t=6100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 24 minutes, 39 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 63/101: t=6200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 22 minutes, 30 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 64/101: t=6300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 20 minutes, 33 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 65/101: t=6400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 18 minutes, 22 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 66/101: t=6500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 16 minutes, 17 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 67/101: t=6600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 14 minutes, 7 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 68/101: t=6700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 12 minutes, 2 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 69/101: t=6800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 10 minutes, 1 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 70/101: t=6900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 7 minutes, 55 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 71/101: t=7000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 5 minutes, 47 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 72/101: t=7100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 3 minutes, 32 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 73/101: t=7200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 1 hours, 1 minutes, 24 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 74/101: t=7300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 59 minutes, 13 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 75/101: t=7400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 56 minutes, 55 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 76/101: t=7500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 54 minutes, 43 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 77/101: t=7600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 52 minutes, 38 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 78/101: t=7700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 50 minutes, 39 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 79/101: t=7800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 48 minutes, 33 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 80/101: t=7900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 46 minutes, 20 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 81/101: t=8000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 44 minutes, 10 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 82/101: t=8100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 42 minutes
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 83/101: t=8200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 39 minutes, 50 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 84/101: t=8300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 37 minutes, 34 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 85/101: t=8400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 35 minutes, 24 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 86/101: t=8500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 33 minutes, 23 seconds
  Estimated time remaining to next output: 2 minutes, 13 seconds
Output 87/101: t=8600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 31 minutes, 16 seconds
  Estimated time remaining to next output: 2 minutes, 14 seconds
Output 88/101: t=8700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 29 minutes
  Estimated time remaining to next output: 2 minutes, 13 seconds
Output 89/101: t=8800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 26 minutes, 40 seconds
  Estimated time remaining to next output: 2 minutes, 13 seconds
Output 90/101: t=8900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 24 minutes, 21 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 91/101: t=9000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 22 minutes, 3 seconds
  Estimated time remaining to next output: 2 minutes, 12 seconds
Output 92/101: t=9100.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 19 minutes, 45 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 93/101: t=9200.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 17 minutes, 29 seconds
  Estimated time remaining to next output: 2 minutes, 11 seconds
Output 94/101: t=9300.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 15 minutes, 15 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 95/101: t=9400.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 13 minutes, 2 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 96/101: t=9500.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 10 minutes, 50 seconds
  Estimated time remaining to next output: 2 minutes, 10 seconds
Output 97/101: t=9600.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 8 minutes, 38 seconds
  Estimated time remaining to next output: 2 minutes, 9 seconds
Output 98/101: t=9700.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 6 minutes, 27 seconds
  Estimated time remaining to next output: 2 minutes, 9 seconds
Output 99/101: t=9800.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 4 minutes, 17 seconds
  Estimated time remaining to next output: 2 minutes, 8 seconds
Output 100/101: t=9900.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 2 minutes, 7 seconds
  Estimated time remaining to next output: 2 minutes, 7 seconds
Output 101/101: t=10000.0 yr, dE/E0=5.81e-05, N=1800
  Estimated time remaining to complete simulation: 0 seconds

Simulation complete.
Total runtime: 3 hours, 34 minutes, 18 seconds

Krivov & Booth (2018) self-stirring check (Eqs. 9-10):
  NOTE: a giant planet is present; the two-population self-stirring model assumes no external perturber, so C_e below is only indicative.
  Final time:                 t = 1.000000e+04 yr
  Rayleigh outlier cut:       e > 5 sigma = 4.1195e-02 (sigma = median(e)/sqrt(2 ln 2) = 8.2389e-03)
  Stirred-disk check:         median(e) = 9.7006e-03 vs 30 x disk.emax = 9.6000e-04 -> stirred, cut applied
  Excluded MPs:               0
  KS test of kept e vs Rayleigh: D = 0.1088, p = 1.1e-08  (WARNING: p < 0.05, kept e deviates from a Rayleigh distribution)
  RMS eccentricity (798 of 798 MPs): 1.166035e-02  (all MPs: 1.166035e-02)
  Belt geometry:              a = 100, da = 10, a/da = 10
  Masses:                     M_max = 6.368760e-09 Msun, M_disc = 2.998042e-06 Msun
  Implied stirring timescale: T = 1.081892e+12 yr
  Effective stirring factor:  C_e = 4840.9599  (all MPs, no cut: 4840.9599)
  WARNING: C_e = 4840.9599 >= 40 (Ida & Makino 1993 canonical value) -- this run stirs at or above the analytic self-stirring rate.
Saved archive: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100.bin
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
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/survival_fraction_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/mean_semimajor_axis_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/mean_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/rms_eccentricity_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/rms_inclination_vs_time.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/data/orbits_initial_final.csv
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/a_vs_e_initial_final.png
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/a_vs_i_initial_final.png
Inner plotted edge = 95.04 AU
Outer plotted edge = 104.92 AU
Saved: outputs/SS_800MP_1000TP_PSD2A_25Mearth_lorentzian_10kyr_dt100/figures/xy_initial_final.png
All summary figures saved.
```
