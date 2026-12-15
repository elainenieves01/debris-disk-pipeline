"""
fit_lorentzian_late_slopes.py

Power-law slopes p (y = A t^p) of the massive-planetesimal RMS e and RMS inc of every
completed Lorentzian PSD2 run, fitted for t >= 1e5 yr and t >= 1e6 yr.

Same curves as plot_lorentzian_rms_{e,inc}_overlay.py, but each .bin is read once for
both quantities, runs are read in parallel, and the curves are saved so that refitting
with another cutoff needs no archive.

    python fit_lorentzian_late_slopes.py 1000TP          # read archives (on the cluster)
    python fit_lorentzian_late_slopes.py 1000TP --cached # refit from the saved curves
    python fit_lorentzian_late_slopes.py 1000TP --runs RUN [RUN ...]
        # read only these runs (any outcome) and add them to / replace them in the saved curves;
        # snapshots after t = 1e7 yr are dropped, so a run already extended past 10 Myr is
        # recorded as its 10 Myr self
    python fit_lorentzian_late_slopes.py 1000TP --tmax 2e7 --tp
        # test particles instead of massive planetesimals (same cut rule, on their own e)
    python fit_lorentzian_late_slopes.py 1000TP --tmax 2e7
        # the 20 Myr record instead: only runs whose archive reaches 2e7 yr, saved to
        # their own files ("_20Myr" added), so the 10 Myr record is left as it is

Writes: calibration/data/lorentzian_rms_curves<suffix>.csv
        calibration/rms_lorentzian_late_slopes<suffix>.md
"""

import sys
from multiprocessing import Pool
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

CUTOFFS = (1e5, 1e6)
T_MAX = float(sys.argv[sys.argv.index("--tmax") + 1]) if "--tmax" in sys.argv else 1e7
# each archive needs a few GB of RAM (about twice that for 20 Myr) while it is parsed
# --tp: test particles instead of massive planetesimals (own cache and slope table, "_TP" added)
ROLE = "test_particle" if "--tp" in sys.argv else "massive_planetesimal"
WORKERS = int(sys.argv[sys.argv.index("--workers") + 1]) if "--workers" in sys.argv else 8


def read_run(run):
    """RMS e / RMS inc curves of one run, as of t = T_MAX at the latest.

    The archive is cut at T_MAX *before* the Rayleigh outlier cut, which is decided from
    the last snapshot, so a run that has since been extended is treated exactly as it was
    at 10 Myr. For runs that end at 10 Myr this equals what the overlay scripts compute.
    """
    from plot_all_rms_inc_overlay import clean
    from summary_figures import build_snapshot_table, get_times, rms_eccentricity_rayleigh_cut
    from config_utils import read_config
    from rayleigh_cut import cut_nsigma_from_config, rayleigh_outlier_cut
    import plot_all_rms_e_overlay as base

    run_dir = base.OUTPUTS / run
    df = build_snapshot_table(run_dir / f"{run}.bin")
    df = df[df["time_yr"] <= T_MAX]
    config = read_config(str(run_dir / "config.yaml"))
    # The Rayleigh outlier cut, decided at the last snapshot from the eccentricities of the
    # chosen bodies themselves (massive planetesimals or test particles), and applied to both
    # RMS e and RMS inc at every snapshot. For massive planetesimals this is exactly
    # summary_figures.rms_eccentricity_rayleigh_cut (the same cut as the C_e diagnostic).
    role_df = df[df["role"] == ROLE]
    last = role_df[role_df["snapshot"] == role_df["snapshot"].max()]
    keep = rayleigh_outlier_cut(last["e"].to_numpy(), float(config["disk"]["emax"]),
                                cut_nsigma_from_config(config))["keep"]
    excluded = set(last["name"].to_numpy()[~keep])
    mp = role_df[~role_df["name"].isin(excluded)]
    snapshots = sorted(df["snapshot"].unique())
    ecc = (mp.groupby("snapshot")["e"]
           .apply(lambda x: np.sqrt(np.mean(x ** 2))).reindex(snapshots).to_numpy())
    if ROLE == "massive_planetesimal":  # guard: must match the pipeline's own cut curve
        _, _, ecc_ref, _ = rms_eccentricity_rayleigh_cut(
            df, float(config["disk"]["emax"]), cut_nsigma_from_config(config))
        assert np.allclose(ecc, ecc_ref, equal_nan=True), run
    inc = (mp.groupby("snapshot")["inc_deg"]
           .apply(lambda x: np.sqrt(np.mean(x ** 2))).reindex(snapshots).to_numpy())
    t = get_times(df)
    if t[-1] < T_MAX - 1500:
        print(f"skip {run}: archive ends at t = {t[-1]:.6g} yr, before {T_MAX:.3g}", flush=True)
        return None
    parts = []
    for name, y in (("rms_e", ecc), ("rms_inc_deg", inc)):
        tc, yc = clean(t, y)
        parts.append(pd.DataFrame({"run": run, "quantity": name, "time_yr": tc, "value": yc}))
    print(f"read {run}: last t = {t[-1]:.6g} yr", flush=True)
    return pd.concat(parts)


def slope(t, y, t_min):
    late = t >= t_min
    return np.polyfit(np.log10(t[late]), np.log10(y[late]), 1)[0]


def main():
    import plot_lorentzian_rms_e_overlay as lor  # reads the run-set argument from argv[1]

    cache = lor.CURVES_CSV
    if "--cached" in sys.argv:
        curves = pd.read_csv(cache)
    elif "--runs" in sys.argv:
        runs = [a for a in sys.argv[sys.argv.index("--runs") + 1:] if not a.startswith("--")]
        with Pool(min(WORKERS, len(runs)), maxtasksperchild=1) as pool:
            new = pd.concat([c for c in pool.map(read_run, runs, chunksize=1) if c is not None])
        old = pd.read_csv(cache) if cache.exists() else new.iloc[:0]
        curves = pd.concat([old[~old["run"].isin(runs)], new])
        curves.to_csv(cache, index=False)
    else:
        with Pool(WORKERS, maxtasksperchild=1) as pool:
            curves = pd.concat([c for c in pool.map(read_run, lor.completed_runs(), chunksize=1) if c is not None])
        cache.parent.mkdir(exist_ok=True)
        curves.to_csv(cache, index=False)

    order = list(lor.PLANET_STYLES)
    key = lambda r: (r.split("_")[lor.IDX], order.index(r.split("_")[lor.IDX + 1]))  # noqa: E731
    lines = [f"# Late-time power-law slopes p (y = A t^p), {lor.ROLE_LABEL}, record to {T_MAX / 1e6:.0f} Myr", "",
             "| PSD | planet | RMS e, t>=1e5 | RMS e, t>=1e6 | RMS inc, t>=1e5 | RMS inc, t>=1e6 |",
             "|---|---|---|---|---|---|"]
    for run in sorted(curves["run"].unique(), key=key):
        psd, planet = run.split("_")[lor.IDX:lor.IDX + 2]
        cells = []
        for quantity in ("rms_e", "rms_inc_deg"):
            c = curves[(curves["run"] == run) & (curves["quantity"] == quantity)]
            t, y = c["time_yr"].to_numpy(), c["value"].to_numpy()
            cells += [f"{slope(t, y, t_min):.3f}" for t_min in CUTOFFS]
        lines.append(f"| {psd} | {planet} | " + " | ".join(cells) + " |")
    text = "\n".join(lines) + "\n"
    out = lor.base.OUT_DIR / f"rms_lorentzian_late_slopes{lor.SUFFIX}{lor.TMAX_TAG}{lor.ROLE_TAG}.md"
    out.write_text(text)
    print(text)
    print(f"saved {out}")


if __name__ == "__main__":
    main()
