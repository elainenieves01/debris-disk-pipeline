"""
short_run_included.py

Slope tables, slope-vs-planet-mass figures and the per-q (and per-planet) RMS figures redone on the
curves that take t <= 1e4 yr from the short runs (snapshot every 100 yr) and everything later from the
20 Myr runs (data/lorentzian_rms_curves_1000TP_20Myr*_combined.csv, from combine_short_long.py).
Titles say "short run simulation included"; every output name carries "_combined".

    python short_run_included.py

Writes: rms_lorentzian_late_slopes_1000TP_20Myr{,_TP}{,_raw,_disk}_combined.md
        slope_vs_planet_mass_1000TP_20Myr{,_raw,_disk}_combined.png
        rms_lorentzian_subsets_1000TP_20Myr{,_TP}{,_raw,_disk}_combined/by_q_*.png, by_planet_*.png
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CUTS = ("", "_raw", "_disk")
ROLES = ("", "_TP")


def one(role, cut):
    """Slope table and per-q figures of one role and cut (fresh interpreter: argv is read at import)."""
    sys.path.insert(0, str(HERE))
    sys.argv = [str(HERE / "plot_lorentzian_rms_e_overlay.py"), "1000TP", "--tmax", "2e7", "--cached"] \
        + (["--tp"] if role else []) + ([f"--{cut[1:]}"] if cut else [])
    import plot_lorentzian_rms_e_overlay as lor

    lor.CURVES_CSV = lor.CURVES_CSV.with_name(lor.CURVES_CSV.stem + "_combined.csv")
    lor.ROLE_TAG += "_combined"
    import fit_lorentzian_late_slopes as fit
    fit.main()
    import plot_lorentzian_rms_subsets as subsets
    subsets.main()


if __name__ == "__main__":
    if "--one" in sys.argv:
        i = sys.argv.index("--one")
        one(*(x.strip("=") for x in sys.argv[i + 1:i + 3]))
    else:
        for cut in CUTS:
            for role in ROLES:
                subprocess.run([sys.executable, __file__, "--one", f"={role}", f"={cut}"], check=True,
                               stdout=subprocess.DEVNULL)
                print(f"done {role or '_MP'}{cut or '_rayleigh'}", flush=True)
            flag = [f"--{cut[1:]}"] if cut else []
            subprocess.run([sys.executable, str(HERE / "plot_slope_vs_mass.py"), "--combined"] + flag, check=True)
