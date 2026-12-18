"""RMS e / RMS inc overlays with power-law fits, slope tables and slope-vs-planet-mass figure, redone on
subsets of the bodies chosen by stirring outcome (curves from make_stirred_curves.py):
  stirred      only stirred bodies                         data/lorentzian_rms_curves_1000TP_20Myr{,_TP}_stirred.csv
  unscattered  stirred + unstirred (scattered left out)    data/lorentzian_rms_curves_1000TP_20Myr{,_TP}_unscattered.csv
The existing plotting scripts run unchanged; every output name carries "_stirred" / "_unscattered".

    python stirred_only.py [stirred|unscattered]     (both if omitted)
Writes: rms_{e,inc}_lorentzian_overlay_1000TP_20Myr{,_TP}_<subset>{,_fit1e6}.png
        rms_lorentzian_late_slopes_1000TP_20Myr{,_TP}_<subset>.md
        slope_vs_planet_mass_1000TP_20Myr_<subset>.png
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def one(subset, role, fit_min):
    sys.path.insert(0, str(HERE))
    sys.argv = [str(HERE / "plot_lorentzian_rms_e_overlay.py"), "1000TP", "--tmax", "2e7", "--cached",
                "--fit-min", fit_min] + (["--tp"] if role else [])
    import plot_lorentzian_rms_e_overlay as e_overlay

    e_overlay.CURVES_CSV = e_overlay.CURVES_CSV.with_name(e_overlay.CURVES_CSV.stem + f"_{subset}.csv")
    e_overlay.ROLE_TAG += f"_{subset}"
    e_overlay.ROLE_LABEL += {"stirred": " (stirred bodies only)", "unscattered": " (stirred + unstirred bodies, scattered excluded)"}[subset]
    e_overlay.main()
    import plot_lorentzian_rms_inc_overlay as inc_overlay

    inc_overlay.main()
    if fit_min == "1e5":
        import fit_lorentzian_late_slopes as fit

        fit.main()


if __name__ == "__main__":
    if "--one" in sys.argv:
        i = sys.argv.index("--one")
        one(*(x.strip("=") for x in sys.argv[i + 1:i + 4]))
    else:
        wanted = [a for a in sys.argv[1:] if a in ("stirred", "unscattered")] or ["stirred", "unscattered"]
        for subset in wanted:
            for role in ("", "_TP"):
                for fit_min in ("1e5", "1e6"):
                    subprocess.run([sys.executable, __file__, "--one", f"={subset}", f"={role}", f"={fit_min}"], check=True)
                    print(f"done {subset} {role or '_MP'} fit from {fit_min}", flush=True)
            subprocess.run([sys.executable, str(HERE / "plot_slope_vs_mass.py"), f"--{subset}"], check=True)
