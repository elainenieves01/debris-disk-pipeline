"""--disk: keep only bodies with 85 <= a <= 130 AU (the planet is always kept).
No Rayleigh cut is involved. Shared by the plotting scripts."""
import sys

A_IN, A_OUT = 85.0, 130.0
DISK = "--disk" in sys.argv
TAG = "_disk" if DISK else ""
NOTE = f" - disk only, {A_IN:.0f} <= a <= {A_OUT:.0f} AU" if DISK else ""


def apply(df):
    if not DISK:
        return df
    return df[(df["role"] == "giant_planet") | df["a_AU"].between(A_IN, A_OUT)].copy()
