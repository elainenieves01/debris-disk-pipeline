# debris-disk-pipeline

## Development setup

After cloning, enable the repo's git hooks once:

```bash
git config core.hooksPath .githooks
```

This installs `prepare-commit-msg`, which appends a `Claude-Session:` link to
any commit made from inside a Claude Code session. List them later with:

```bash
git log --format='%h %s%n  %(trailers:key=Claude-Session,valueonly)'
```

## Running a simulation

```bash
python src/simulation/run_simulation.py config/<your_config>.yaml
```

Console output is also embedded in the run report at
`outputs/<name>/<name>_report.md`, so the full log is recoverable after the run
even if you didn't capture the terminal.

## Run provenance

Every run writes a self-contained record into `outputs/<name>/` so that months
later you can tie any figure back to exactly what produced it:

| File | Contents |
|---|---|
| `config.yaml` | Verbatim frozen copy of the YAML used (comments preserved). Edit the original `config/…` file freely afterwards — this copy is the truth for the run. |
| `run_metadata.yaml` | Run UUID, timestamps, wall runtime, outcome, the exact command, git commit + branch + **dirty flag**, and key package versions. |
| `environment.txt` | Full `pip freeze` of the environment the run used. |

Every generated figure carries a one-line footer:

```
run <name> · uuid 8c5c4d2a · git a83f21c (DIRTY) · 2026-08-28
```

`(DIRTY)` means there were uncommitted changes to tracked files when the run
started — the committed code at that hash is **not** exactly what ran. Recover
the code state with `git checkout <commit>` (clean runs only).

Turn the figure footer off for a specific run (e.g. paper figures) with:

```yaml
plots:
  enabled: true
  provenance_stamp: false   # default: true
```

`run_metadata.yaml`, `config.yaml`, and `environment.txt` are always written
regardless of this toggle.

## Zooming the a–e / a–i figures

`a_vs_e_initial_final.png` and `a_vs_i_initial_final.png` frame their axes on
the disk: the giant planet and the most extreme 0.5% of disk bodies on each
side don't set the limits. A giant planet that falls off-axis is drawn as an
arrow at the edge with its a and e (or i), and each panel notes how many disk
bodies are off-axis.

To fix the limits before a run, set them in the config (`null` = automatic):

```yaml
plots:
  limits:
    ae:
      xlim: [90, 115]   # semimajor axis, AU
      ylim: [0, 0.1]    # eccentricity
    ai:
      xlim: [90, 115]
      ylim: null        # inclination, deg
```

To change them after a run, redraw from the first/last snapshot table the
pipeline saves at `outputs/<name>/figures/data/orbits_initial_final.csv`:

```bash
python src/plotting/replot_orbits.py --run outputs/<name> --a 90 115 --e 0 0.1 --i 0 auto
```

Any limit left out, or given as `auto`, stays automatic. The figures are
overwritten in place (`--suffix _zoom` writes new files instead; rerunning with
no limits restores the defaults), and `--show` also opens a zoom/pan window.
Runs made before the table was saved need their archive once:
`--archive path/to/<name>.bin`.

### Rayleigh outlier cut

The C_e diagnostic in each report leaves out massive planetesimals that are
Rayleigh outliers at the final snapshot (e > N sigma, sigma = median(e)/sqrt(2 ln 2),
applied once the disk is stirred, median(e) >= 30 x `disk.emax`) -- bodies
scattered by a single strong encounter rather than stirred with the disk. The
report shows C_e both with and without the cut. N defaults to 5; set it per run
in the config:

```yaml
rayleigh_cut:
  nsigma: 5
```

The figures are opt-in: the pipeline only makes the regular ones. To redraw a
finished run's summary figures without the outliers:

```bash
python src/plotting/apply_rayleigh_cut.py --run outputs/<name>
python src/plotting/apply_rayleigh_cut.py --run outputs/<name> --nsigma 4
```

This writes the eight summary figures under their usual names, an all-vs-cut
RMS eccentricity comparison (`rms_eccentricity_vs_time_all_vs_cut.png`) and
`excluded_bodies.csv` to `outputs/<name>/figures/rayleigh_cut_<N>sigma/`, one
folder per factor, so different factors never overwrite each other. Each figure
is labelled with the excluded bodies. `--nsigma` defaults to the run config's
`rayleigh_cut.nsigma`, else 5. The original figures are not touched, and the
integration itself always keeps every body. If the archive is not at
`outputs/<name>/<name>.bin`, pass `--archive path/to/<name>.bin`. Nothing is
written if the disk is not stirred or has no outliers.

### Particle-name check

Every figure and diagnostic identifies bodies by particle name (`star`, `GP`,
`MP_<n>`, `TP_<n>`), and REBOUND 5.0.0 has been seen to read names back wrong
from small hand-built archives. So every archive reader checks the names
first (`src/utilities/archive_names.py`): each snapshot must have `star`
first, unique well-formed names, the first snapshot's names in the same order
(some may be removed), and each name must keep its mass (unless collisions are
on). A run whose archive fails the check still completes and keeps its
archive, but skips its figures and report, records the failure as
`archive_name_check` in `run_metadata.yaml` and sends a notification. To check
archives by hand (exit status 1 if any fail):

```bash
python src/utilities/archive_names.py outputs/*/*.bin
```

## Simulation log

`simulation_log.csv` (repo root) has one row per simulation sent out, in
launch order. It records:
- when and where the run was sent (target machine, launching host, git commit and dirty flag)
- run length, output interval and the actual integration timestep, with how it was chosen
- disk limits (a, e, i), body counts, and total disk mass
- the mass model (uniform or power law, with slope and source) and the per-body mass range
- giant planet, and the outcome (status, finish time, runtime, final particle count)

The timestep and disk mass are computed by building the run's initial
conditions exactly as `run_simulation.py` does, so a `distribution: mode: csv`
run's disk mass is the true sum of its file.

`launch_simulation.py` adds a row automatically on every successful launch,
local or remote. For everything else:

```bash
# a run started another way (systemd, scripts/run_*.sh, run_simulation.py directly)
python src/launch/run_log.py add config/<file>.yaml --target barbieri --sent 2026-09-01T10:00

# fill in outcome / finish time / runtime from outputs/<name>/run_metadata.yaml,
# e.g. after copying a remote run's outputs back
python src/launch/run_log.py refresh

# log any run in outputs/ that isn't in the log yet
python src/launch/run_log.py backfill

# print the most recent rows
python src/launch/run_log.py show --last 10
```

## Running long simulations

A process started from an interactive shell (including anything launched inside a
Claude Code session) is killed when that shell/session closes. Detach it so the
run survives:

```bash
tmux new -s ss_run
python src/simulation/run_simulation.py config/SS_1000MP_100Myr_.yaml
# detach with Ctrl-b d ; reattach later with: tmux attach -t ss_run
```

`src/launch/launch_simulation.py` (below) does this `tmux new` step for you
automatically, so it's usually easier to use that instead of the manual
sequence above.

### Local vs. remote: `launch_simulation.py`

```bash
python src/launch/launch_simulation.py config/<your_config>.yaml
```

This is a thin wrapper around `run_simulation.py` that always starts the run
inside a detached tmux session — locally or, if the config asks for it, on a
named remote machine over SSH (a university cluster, a work computer, or any
other host you define) — so you never have to remember the manual
`tmux new -s ...` step. The plain direct invocation
(`python src/simulation/run_simulation.py config.yaml`) still works exactly as
before for a foreground local run; `launch_simulation.py` is additive.

Add an optional top-level `compute:` section to choose the target (default is
`local` if the section is omitted). Define as many named remotes as you have
machines — e.g. a work computer and a cluster — and pick one per run by
setting `compute.target` to its name:

```yaml
compute:
  target: local          # "local" (default) | any key under remotes
  tmux_session: null     # optional; default = sanitized simulation.name

  remotes:
    cluster:
      host: "login.cluster.university.edu"
      username: "myusername"
      remote_dir: "~/debris-disk-pipeline"
      conda_env: "debris_pipeline"
      environment_file: "environment.yml"   # relative to repo root
      ssh_opts: []                    # e.g. ["-p", "2222"]
      rsync_excludes: []              # appended to the built-in excludes
    work_computer:
      host: "work-pc.tailnet-name.ts.net"   # whatever your VPN/Tailscale gives it
      username: "myusername"
      remote_dir: "~/debris-disk-pipeline"
      conda_env: "debris_pipeline"
```

With `target: cluster` (or any other remote name), a launch:
1. `rsync`s the repo to `remote_dir` on that machine (excluding `.git/`,
   `outputs/`, `__pycache__/`, etc.).
2. Idempotently creates the `conda_env` there from `environment.yml` if it
   doesn't already exist — no manual setup needed ahead of time.
3. Launches the run inside a detached tmux session on that machine and
   prints a reattach command.

SSH access is assumed to be password/interactive (or 2FA) rather than
key-based: every `ssh`/`rsync` call runs in your real terminal, so you'll be
prompted normally at each step. If you've set up SSH keys instead, it works
the same way, just without the prompts. Reaching a machine that isn't on your
current network (e.g. a work computer from your laptop) is a networking
concern outside this code — a VPN or a mesh tool like Tailscale is the usual
answer; `host` just needs to resolve once you're connected.

Each launch step (mkdir, rsync, conda bootstrap, tmux launch) opens its own
SSH connection today, so you may be prompted more than once per launch. If
that's annoying, add SSH connection multiplexing to `~/.ssh/config` so the
password/2FA is only needed once per session:

```
Host login.cluster.university.edu
  ControlMaster auto
  ControlPath ~/.ssh/sockets/%r@%h-%p
  ControlPersist 10m
```

A launch failure (rsync, SSH, or the remote conda/tmux bootstrap) prints
`LAUNCH FAILED: ...` naming the step that failed and exits non-zero — unlike
notification failures below, this always surfaces loudly since nothing is
running yet.

If your university cluster turns out to be a shared HPC center rather than a
personal/lab server, check its policy before using this: many shared clusters
forbid running real computation directly on the login node (which is what
this launcher does today via tmux) and expect jobs to go through a scheduler
like Slurm or PBS instead — running against policy risks the job being
killed by a resource monitor. Job-scheduler submission support can be added
here later if your cluster requires it.

### Slurm on a remote: `scheduler: slurm`

For a remote that runs Slurm, add `scheduler: slurm` (and optionally a `slurm:`
block) to its `compute.remotes` entry. The launcher then syncs and bootstraps as
usual but submits the run with `sbatch` (via `scripts/remote/launch_slurm.sh`)
instead of starting tmux. Jobs are `--requeue`, so a reboot restarts them from
the run's dump file.

```yaml
compute:
  target: work_computer
  remotes:
    work_computer:
      host: 10.16.39.123
      username: elaines
      remote_dir: ~/debris-disk-pipeline
      conda_env: debris_pipeline
      scheduler: slurm         # default: tmux
      slurm:                   # all optional
        partition: null        # default: the cluster's default partition
        mem: 512M
        time: 60-00:00:00
        cpus: 1
```

Job output goes to `<remote_dir>/logs/slurm/<run name>-<jobid>.out`. The work
computer's one-time Slurm install is in `slurm/SETUP_work_computer.md`.

### Copying finished runs back: `fetch_outputs.py`

`src/launch/fetch_outputs.py` copies every finished remote run's figures,
report and small run files (`run_metadata.yaml`, `config.yaml`,
`environment.txt`) into this checkout's `outputs/`. The full outputs -- the
SimulationArchive `.bin`, the `dump_data.json` resume checkpoint and
everything else -- stay on the cluster (barbieri), which is the home of the
archives. Add `--with-archive` to also copy the `.bin` and checkpoint.

```bash
python src/launch/fetch_outputs.py --dry-run        # list what it would copy
python src/launch/fetch_outputs.py                  # copy it (no .bin)
python src/launch/fetch_outputs.py --with-archive   # include the .bin
```

A run is copied once its remote `run_metadata.yaml` records an outcome (with
`--with-archive`, also again if the local `.bin` is missing or a different
size). A local folder holding a *different* run of the same name is never
overwritten. It doesn't touch git or `simulation_log.csv`, so it can run
unattended on several machines.

It never prompts, so each machine needs an SSH key registered on the remote
once (`ssh-copy-id elaine.nieves@10.16.39.111`, entering the password one
last time). Then schedule it hourly:

- **This Mac** — `launchd/com.elainenieves.debris-fetch-outputs.plist`
  (install commands in the file); log in `logs/fetch_outputs.log`.
- **Work computer** — `systemd/debris-fetch-outputs.{service,timer}` as user
  units (install commands in the `.timer`); log via
  `journalctl --user -u debris-fetch-outputs`.

### Plotting from the archives on the cluster: `remote_plot.py`

The `.bin` archives live on barbieri (GBs each), so analysis scripts that read
them -- the `calibration/plot_*` overlays -- run *there* and only the figures
come back to this laptop:

```bash
python src/launch/remote_plot.py calibration/plot_lorentzian_rms_e_overlay.py 1000TP
python src/launch/remote_plot.py --script "calibration/plot_lorentzian_rms_e_overlay.py 1000TP" \
                                 --script "calibration/plot_lorentzian_rms_inc_overlay.py 1000TP"
python src/launch/remote_plot.py --detach calibration/<script>.py   # survives an SSH drop (tmux)
python src/launch/remote_plot.py --fetch-only                       # pull results of a detached run
python src/launch/remote_plot.py --dry-run calibration/<script>.py  # show the plan only
```

It rsyncs `src/` and `calibration/*.py` to barbieri (no deletes, `outputs/`
untouched), runs the script there in the `debris_pipeline` env, then copies back
every `.png/.md/.csv/.txt` under `calibration/` newer than the run's start.
Same-named local figures are replaced. Remote logs: `logs/remote_plot/` on the
cluster. Scripts must live under `calibration/` and be written to find their
runs relative to the repo (`outputs/`), as the existing ones are.

### Keeping every run on barbieri: `push_outputs.py`

barbieri holds the full outputs of every run (`.bin`, checkpoint, figures,
report). `src/launch/push_outputs.py` copies this machine's finished runs
there and checks each folder file-by-file (by size) afterwards:

```bash
python src/launch/push_outputs.py --dry-run   # list what it would do
python src/launch/push_outputs.py             # copy + verify
```

A run still going is skipped, and a folder of the same name that belongs to a
*different* run on barbieri is never touched. Nothing is ever deleted, on
either side: a run reports `verified` only when nothing differs, and removing
local copies is a separate manual step after that. On the work computer it
runs hourly (`systemd/debris-push-outputs.{service,timer}`; one-time
`ssh-copy-id` to barbieri, in the `.timer`), so each run reaches barbieri
soon after it finishes.

**Automatic copy when a run finishes.** `launch_tmux.sh` and `launch_slurm.sh`
end every run on barbieri or the work computer with
`push_outputs.py --all-targets --config <run>.yaml`, which copies that one run
(`.bin` and all) to every *other* machine in `compute.remotes` and verifies it.
Each machine needs a passwordless SSH key to the other one. Runs launched
before this change do not have the hook; push them by hand
(`push_outputs.py --all-targets --run <name>`).

### Surviving a crash or power outage

With `simulation.dump: true` (set in every current config), the run writes a
resume checkpoint (`outputs/<name>/dump_data.json`) at every output step and
appends each step to the run's SimulationArchive (`outputs/<name>/<name>.bin`).
Relaunching the same config after an interruption detects the checkpoint and
resumes from the last completed output step instead of starting over
(`build_simulation`/`run_simulation` in `src/simulation/run_simulation.py`).
The checkpoint write itself is atomic (write-to-temp, then rename) — a crash
mid-write can never leave a corrupt checkpoint behind.

That covers *resuming*, but not *restarting the process itself* after real
power loss — nothing brings the job back up on its own by default, and tmux
(being an in-memory server) doesn't survive a reboot either. For a run you
want to survive that, install the provided systemd user service template so
it's supervised and comes back automatically:

```bash
mkdir -p ~/.config/systemd/user
cp systemd/debris-sim@.service ~/.config/systemd/user/
systemctl --user daemon-reload
loginctl enable-linger "$USER"   # let user services start at boot without a login
```

Then, for each config you want auto-restarted (use the config's filename
without `.yaml`):

```bash
systemctl --user enable --now debris-sim@<config_name>.service   # starts it now too
# or, for a run already going in tmux (avoid a duplicate process):
systemctl --user enable debris-sim@<config_name>.service         # enable only; it'll
                                                                   # take over on the next boot
```

`Restart=on-failure` means it only restarts on an actual crash/reboot, never
after a clean successful finish. Follow live output with
`journalctl --user -u debris-sim@<config_name>.service -f`.

### Extending a finished run (e.g. 10 Myr → 20 Myr)

Every resume (after a crash, or to extend) continues from the **last snapshot
in `<name>.bin`**, which holds the full integrator state, so no output time is
saved twice. `dump_data.json` must still be there (it marks the run as
resumable, and is the fallback if the archive is damaged; that fallback prints
a WARNING and re-saves the checkpoint's time).

1. Keep a copy of the finished results somewhere the backup jobs don't write
   (e.g. an external drive): extending appends to the `.bin` and overwrites the
   figures and report, here and, via the backups, on the other machines.
2. Make sure `outputs/<name>/` on the machine that will run it holds the
   `.bin`, `dump_data.json` and `run_metadata.yaml`.
3. Raise `integration.maxtime` in the config. Leave `time_step` and `dt_yr`
   as they were.
4. Launch it as usual. The old `outcome` moves to `previous_completions` in
   `run_metadata.yaml` while it runs, so the watchdog covers it and
   `push_outputs.py` never pushes an old copy into it.

The report's wall runtime then covers only the last leg.

### Restarting after a power outage: `watchdog.py`

`src/launch/watchdog.py` runs from cron on barbieri and the work computer (at
boot and every 15 minutes) and relaunches any *watched* run that is no longer
alive, using the same launch scripts. The run then resumes from its
`dump_data.json` checkpoint.

* A run is watched automatically when launched with `launch_tmux.sh` /
  `launch_slurm.sh`; `watchdog.py --adopt-running` adds runs already going.
  Old folders with no outcome are never touched.
* A run with an outcome in `run_metadata.yaml` (finished or failed) is dropped
  from the list and never restarted.
* To stop a run **on purpose**, use `python src/launch/watchdog.py --stop <run>`
  (kills the tmux session / Slurm job *and* unwatches it). Killing it any other
  way makes the watchdog bring it back within 15 minutes.
* No restart from t=0 over existing data (a `.bin` without `dump_data.json`),
  and at most 3 restarts per run per 6 hours.
* If a Slurm job sits queued for 10+ minutes with no usable node (the work
  computer's node stays drained after power cuts), it is cancelled and the run
  starts in tmux instead.
* `--list` shows each watched run's state; `--dry-run` shows what it would do.
  Log: `logs/watchdog.log`.

### Completion / failure notifications

`run_simulation.py` can POST a status line to an [ntfy.sh](https://ntfy.sh)
topic when the run finishes or raises. Add an optional top-level section to the
config:

```yaml
notify:
  enabled: true
  ntfy_topic: "https://ntfy.sh/elaine-hd216435-run"
```

It fires on success (with runtime, particle count, archive path) and on an
unhandled exception (with the exception type and message); the traceback still
prints to the terminal. Omit the section or set `enabled: false` to disable it.
A failed notification only prints a warning — it never breaks the run.

## Planetesimal masses

Under `massive_planetesimals`, set **exactly one** of:

| Key | Meaning |
|---|---|
| `total_disk_mass_earth` | Total disk mass in Earth masses; each of `N` planetesimals gets `value / N`. |
| `individual_MP_mass_plutos` | Mass of a single planetesimal in Pluto masses; total disk mass is `value * N`. |
| `mass_fraction_of_giant_planet` | (legacy) Each planetesimal has mass `value * M_giant_planet`; requires a giant planet. |

`total_mass_earth` still works as a deprecated alias of `total_disk_mass_earth`.
Setting more than one key (or none) is an error. The console output names which
mode was used.

### Power-law mass spectrum

By default the chosen mass key gives every planetesimal the identical mass. Add
an optional `distribution` block to draw the `N` masses from a truncated power
law (a Dohnanyi collisional cascade) instead. It has two named `mode`s:

| `mode` | Anchor | Needs a sibling mass key? | Disk mass |
|---|---|---|---|
| `total_mass` (default) | `total_disk_mass_earth` | yes — `total_disk_mass_earth` | fixed (sample rescaled to sum to it) |
| `size_range` | the literal `[min, max]` | no (must have none) | computed from the `N` bodies |

```yaml
# mode: total_mass  —  power-law split of a fixed disk mass
massive_planetesimals:
  N: 800
  total_disk_mass_earth: 0.28
  distribution:
    type: power_law
    mode: total_mass
    variable: radius        # radius | mass
    min: 1
    max: 100
    unit: km                # km for radius, earth_mass for mass
    slope: 3.5              # dN/dvariable ∝ variable^-slope  (Dohnanyi: 3.5 in size, 11/6 in mass)
    seed: 42               # optional

# mode: size_range  —  literal size limits, disk mass falls out
massive_planetesimals:
  N: 800
  distribution:
    type: power_law
    mode: size_range
    variable: radius
    min: 1
    max: 100
    unit: km
    slope: 3.5
    seed: 42
```

In `total_mass`, `slope` and the `[min, max]` *ratio* set the spectrum shape
while the absolute scale stays `total_disk_mass_earth / N`, so realized body
radii differ from `min`/`max`. In `size_range`, `min`/`max` are the actual radius
(or mass) limits and the total disk mass is whatever the bodies sum to (printed
in the run output and report).

Either way the run writes the sampled input spectrum to
`outputs/<name>/distribution.csv` and
`outputs/<name>/figures/dohnanyi_{per_particle,differential_histogram}.png`.
See `config/Sim_100MP_100thouyr_dohnanyi.yaml` and
`config/Sim_100MP_100thouyr_dohnanyi_sizes.yaml`.

### Standalone distribution tool

`src/mass_models/make_distribution.py` runs the same sampler outside a
simulation, for exploring a spectrum and its plots:

```bash
python src/mass_models/make_distribution.py \
    --n 800 --slope 1.8333 --mass-min 1e-6 --mass-max 1e-2 \
    --total-disk-mass-earth 2.8 --seed 42 --outdir outputs/dohnanyi_demo
```

Writes `<outdir>/distribution.csv` plus the same two figures.
`--total-disk-mass-earth 0` disables the rescale; `--variable radius` samples a
size spectrum (`--size-min` / `--size-max` in km).

### Slope sweep

`src/mass_models/plot_slope_sweep.py` draws 1000 planetesimals for each size
slope `q` in `{2.0, 2.5, ..., 5.0}` (`dN/dR ∝ R^-q`, 1–100 km) and plots the
cumulative size distribution — every body is one point at (its radius, the
number of bodies at least that large) — with the analytic `N(≥R)` overlaid:

```bash
python src/mass_models/plot_slope_sweep.py
```

Writes `src/mass_models/radius_distribution_slope_sweep{,_grid}.png` plus one
standalone figure per slope (`radius_distribution_slope_q<q>.png`).

Flags override the defaults: `--n`, `--radius-min` / `--radius-max`,
`--slope-min` / `--slope-max` / `--slope-step`, `--seed`, and `--outdir` to write
somewhere other than the source tree. Add `--per-slope` to also emit
`<outdir>/slope_q<q>/distribution.csv` and the per-particle / differential /
count-histogram figures for every slope:

```bash
python src/mass_models/plot_slope_sweep.py \
    --n 500 --radius-max 200 \
    --outdir src/mass_models/radius_slope_sweep_200km_500N --per-slope
```

### Cascade selection

`src/mass_models/make_cascade_selection.py` samples a big cascade
(`--n-cascade`, drawn in chunks so it scales past memory) and keeps `--n-keep`
of its bodies. Radii convert to masses with the size-dependent bulk density
`rho(R) = [(R / 220 km)^-3 + 2.1^-3]^(-1/3)` g/cm^3 (porous small bodies,
2.1 g/cm^3 plateau for large ones; `--density-model constant --density X`
restores a single density). Each `selected.csv` records the per-body
`density_g_cm3`. By default (`--selection drop_top`) it drops the `--n-drop`
most massive bodies and keeps the next `--n-keep` (ranks 101..900 below):

```bash
python src/mass_models/make_cascade_selection.py \
    --n-cascade 5_000_000 --n-drop 100 --n-keep 800 --radius-max 1000 \
    --slope-min 2.5 --slope-max 4.5 --slope-step 1.0 \
    --outdir src/mass_models/cascade_selection_1000km_drop100_800keep
```

`--total-mass-earth M` multiplies each slope's kept masses by one constant so
they sum to `M` Earth masses (e.g. the `..._1Mearth` / `..._10Mearth` folders);
the mass spectrum keeps its shape, `radius_km` / `density_g_cm3` stay as drawn,
and `selection_summary.csv` records each slope's `mass_scale`.

The largest bodies of a finite power-law draw scatter away from `N(≥R)` (few
bodies → large Poisson noise), so "the N largest" inherits that noisy tail.
`--selection powerlaw` avoids it: it compares the
sampled `N(≥R)` to the analytic power law, drops every small-count rank that
deviates by more than `--tol` (fractional), and keeps the contiguous block of
`--n-keep` bodies just below the deepest deviation — the largest bodies that
still trace `dN/dR ∝ R^-q`. A larger cascade pushes that block closer to
`--radius-max`.

```bash
python src/mass_models/make_cascade_selection.py --selection powerlaw \
    --n-cascade 5_000_000 --n-keep 800 --radius-max 200 \
    --outdir src/mass_models/cascade_selection_200km_800keep
```

Per slope: `slope_q<q>/selected.csv` and the per-particle / differential /
count-histogram figures for the kept sample (`--save-cascade` also dumps the
retained top ranks). Spanning all slopes: `residual_diagnostic_grid.png`
(sampled/analytic vs rank, cut marked), `selection_cumulative_grid.png`
(dropped tail / kept block / analytic), and `selection_summary.csv`.

### Feeding a cascade selection into a simulation

`massive_planetesimals.distribution.mode: csv` loads a `selected.csv`-style
file (from `make_cascade_selection.py`, or anything matching its
`radius_km, mass_kg, mass_earth, mass_solar` schema) as the N planetesimal
radii/masses directly, instead of drawing a fresh power law inside
`run_simulation.py`. Row count must equal `massive_planetesimals.N`; no
sibling mass key (`total_disk_mass_earth`, etc.) may be set, since the disk
mass falls out of the file. `slope` is optional and used only for labeling
in the console output and diagnostics plots.

```yaml
massive_planetesimals:
  N: 800
  distribution:
    type: power_law
    mode: csv
    variable: radius
    unit: km
    path: src/mass_models/cascade_selection_200km_800keep/slope_q3/selected.csv
    slope: 3.0   # optional, labeling only
```

`path` may be absolute or relative to the repo root. This is the intended
next step after "Cascade selection" above: sample+select once per slope,
then point one config per slope at its `selected.csv`.
