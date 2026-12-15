"""Standalone black-box replay. Pass --write to regenerate data.json and figure.png."""
from contextlib import redirect_stdout
import json
import math
import os
from pathlib import Path
import sys

import numpy as np
from scipy import ndimage, signal

HERE = Path(__file__).resolve().parent
vendor = HERE.parents[1] / "data/vendor"
kit = Path(os.environ.get("TEMVIEW_KIT", vendor / "TEM-view-hackathon-2026/kit"))
if kit.is_dir():
    sys.path.insert(0, str(kit))
if (vendor / "TEM-view").is_dir():
    os.environ.setdefault("TEMVIEW_ROOT", str(vendor / "TEM-view"))
with redirect_stdout(sys.stderr):
    import temview_kit as tk


def save(rows):
    print(json.dumps(rows, indent=2, allow_nan=False))
    if "--write" not in sys.argv:
        return
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    (HERE / "data.json").write_text(json.dumps(rows, indent=2, allow_nan=False) + "\n")
    fig, ax = plt.subplots(figsize=(7.4, 4.2), layout="constrained")
    ax.grid(alpha=.2)
    plot(ax, rows)
    ax.legend(frameon=False)
    fig.savefig(HERE / "figure.png", dpi=180)


def plot(ax, rows):
    for mode, color in [("tem", "#285493"), ("stem", "#c94823")]:
        pts = [p for p in rows if p["mode"] == mode]
        ax.plot([p["dose"] for p in pts], [p["poisson_rms"] for p in pts], "o-", color=color,
                label=f"{mode.upper()} counting control")
    ax.plot([10, 100, 1000], [0]*3, "ks--", label="Both exports")
    ax.set(xscale="log", xlabel="Dose (e⁻/Å²)", ylabel="Single-frame noise RMS (normalized a.u.)",
           title="Gold at 200 kV • paired exposures")


def rms(a, b):
    return float(np.std(a.astype(float) - b)/np.sqrt(2))


# The kit announces its automatic first-run patch on stdout.
with redirect_stdout(sys.stderr):
    tem = tk.connect()
tem.use_preset("generic200")
rng = np.random.default_rng(39)
rows = []
for mode in ["tem", "stem"]:
    tem.set(mode=mode)
    for dose in [10, 100, 1000]:
        tem.set(specimen="au", kV=200, detector="haadf", dose=dose, realistic=True)
        assert tem.state()["clarity"] == "real" and tem.state()["dose"] == dose
        shot = tem.acquire()
        a = shot.arrays["image"]
        tem.step(1)
        b = tem.acquire().arrays["image"]
        tem.set(realistic=False)
        ideal = tem.acquire().arrays["image"]
        px = shot.meta["calibration"]["pixel_A"]
        ne = dose*px**2
        # Illustrative unit-gain control on the exact same object and pixel grid.
        counts = rng.poisson(np.maximum(ideal.astype(float), 0)*ne, (2, *a.shape))
        control = rms(*counts)/ne
        expected = math.sqrt(float(ideal.mean())/ne)
        rows.append(dict(mode=mode, dose=dose, pixel_A=px, pixels=a.size, incident_e_per_pixel=ne,
                         measured_rms=rms(a, b), ideal_max_difference=float(abs(a-ideal).max()),
                         poisson_rms=control, expected_rms=expected))
        assert np.array_equal(a, b) and np.array_equal(a, ideal)
        assert abs(control/expected - 1) < .05
save(rows)
