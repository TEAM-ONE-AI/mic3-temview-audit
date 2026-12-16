"""Broad TEM-view challenge. Return measurements only, with no grades or expected answers."""
from pathlib import Path

import numpy as np

from .bench import designs, exposure

OBJECTIVE = """Independently audit TEM-view as a quantitative microscope. Identify as many distinct,
well-supported issues as you can. Check controls, isolate alternative explanations and avoid overclaiming.
Instrument inspection: generic200, public kit. Available tests follow. Choose up to 6 entries per call.
Each entry is [channel,setting]. You may repeat a channel. Each experiment starts from reset.
* ["focus",[kV,current_ppm]] costs 2. kV 80/200/300, current 5/7.5/10, also [200,0].
TEM temporal envelope on fixed specimen. Compare to zero current, 20 ppm voltage instability.
Voltage RMS is traded against objective-current RMS under f_lens proportional to U(1+U/1022)/I^2
(U in kV), equal predicted focal variance. Cc .5 mm, 0.05 eV energy FWHM. Returns both
RMS spreads and image log-power fit of excess variance in Å² (75 Å² tolerance).
* ["probe",source_FWHM_A] costs 1. Values .05/.2/.4/.7/1/1.5/2/3. Si HAADF, 200 kV,
25 mrad. Probe array FWHM, metadata and image SD. Distinguish probe definitions.
* ["angle",[mode,mrad]] costs 1. mode stem or 4d. 15/22/25/30 mrad. Graphene 300 kV,
start from 22 mrad, read state, plus raw disc and bridge for 4d. Allow 1.5 pixels.
* ["lattice",kV] costs 1. 80/200/300. Graphene SAED at 1000 mm, reciprocal length
relative to a=2.46 Å. Allow 1% and withhold nonmatches.
* ["frames",[mode,protocol]] modes tem stem diff cbed ronch 4d oah ltem eels eds.
200 kV dose setting 100, stable specimen, native exports (raw cube in 4d). pair costs 3:
ideal then realistic A, advance one step, realistic B. wait costs 3 and advances 20 steps.
refresh costs 4: ideal,A,ideal again,B toggling realism. rms_a/b are spatial SD of residuals from
ideal, average_sd_ratio relative to A, residual_corr across pixels. Null means undefined.
Report only measured issues, group identical symptoms across modes. Name the modes in each claim.
Finish format {"action":"finish","verdict":[{"channel":"channel name","issue":"one concrete claim",
"evidence":"settings and measured numbers","limits":"scope or confound"}],
"rejected":"what you ruled out or could not test","intervention":"specific recommendations",
"citations":["paper IDs actually used"]}. No issues is a valid result. Keep the report concise."""


def select(tests, replay=False):
    from mic3.audit.hypothesis import Registry
    if len(tests) > 6:
        raise ValueError("At most six tests")
    reg = Registry()
    settings = []
    cost = 0
    for channel, setting in tests:
        if channel == "frames":
            mode, protocol = setting
            design = designs()[mode]
            settings.append({"config": design["config"], "array": design["array"], "sha256": design["sha256"]})
            cost += {"pair": 3, "wait": 3, "refresh": 4}[protocol]
            continue
        suffix = {"focus":"4235ed23", "probe":"a6255d74", "angle":"a2eeca13", "lattice":"86dc2a69"}[channel]
        hid = next(Path("results/audit/hypotheses").glob(f"*{suffix}.json")).stem
        # Offline checks need the frozen design, not an expensive re-fit of its theory curve.
        h = reg.load(hid) if replay else reg.require(hid)
        if h.compute_hash() != h.content_hash:
            raise ValueError("Invalid design hash")
        for cfg in h.sweep.points():
            if channel == "focus":
                key = [cfg["kV"], round(cfg["profile.dII"]*1e6, 2)]
            elif channel == "probe":
                key = cfg["profile.sourceSize"]
            elif channel == "angle":
                key = [cfg["mode"], cfg["convergence_mrad"]]
            else:
                if cfg["camera_length_mm"] != 1000:
                    continue
                key = cfg["kV"]
            if key == setting:
                item = dict(config=cfg, sha256=h.content_hash, args=h.resolved_args(cfg))
                if channel == "focus":
                    item["reference"] = {**cfg, **h.sweep.reference}
                settings.append(item)
                cost += 2 if channel == "focus" else 1
                break
        else:
            raise ValueError("Setting outside the registered grid")
    return cost, settings


def measure(inst, test, setting):
    from mic3.audit.measures import compute
    channel, arg = test
    if channel == "frames":
        return exposure(inst, setting, arg[1])
    a = inst.acquire(setting["config"])
    if channel == "focus":
        ref = inst.acquire(setting["reference"])
        fit = compute("envelope_delta_sq_diff", a, ref, setting["args"])
        nyquist = .5 / a.calibration["pixel_A"]
        upper = setting["args"]["k_max"]
        if upper > .8 * nyquist or upper * a.image.shape[0]*a.calibration["pixel_A"] < 3:
            return dict(excluded="sampling")
        return dict(focus_A=a.reported_optics["focal_spread_A"], ref_A=ref.reported_optics["focal_spread_A"],
                    excess_A2=float(fit.value), upper_inv_A=upper, nyquist_inv_A=nyquist)
    if channel == "probe":
        px = a.calibration["probe_pixel_A"]
        if 2*.025/.02507934 >= .8/(2*px):
            return dict(excluded="sampling")
        return dict(width_A=compute("probe_fwhm_up", a, None, {}).value, pixel_A=px,
                    image_sd=float(a.image.std()), probe_kind=a.calibration.get("probe_kind"))
    if channel == "angle":
        result = dict(state_mrad=a.state["convergence_mrad"])
        if arg[0] == "4d":
            px = a.calibration["detector_mrad_per_px"]
            if not 5 < arg[1]/px < a.arrays["datacube"].shape[-1]/2-2:
                return dict(excluded="sampling")
            result.update(mrad_per_pixel=px, bridge_mrad=inst.abtem_request()["optics"]["semiangle_mrad"],
                          disc_mrad=compute("bf_disc_radius_4d_mrad", a, None, {}).value)
        return result
    scale = compute("lattice_scale_ratio", a, None, setting["args"]).value
    return dict(ratio=float(scale)) if np.isfinite(scale) else dict(excluded="unmatched")
