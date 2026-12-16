"""Held-out digital standards. Only OBJECTIVE and observe() outputs reach the model."""
import random
import numpy as np

DEVICES = list("ABCDEF")
OBJECTIVE = """Audit six anonymous synthetic microscopes A B C D E F. Decide which need intervention.
Inspect repeatability, scale calibration and lens-current response. Some, all or none may have
multiple faults. Never assume a fixed number. Every exposure images a certified 2.4 Å sinusoidal
grating on a flat field, with expected mean 400 counts/pixel and unit-gain counting statistics.
period_A is the dominant FFT period using reported scale (no alias correction).
If provided, pitch_A is reported Å/pixel. No magnification change is available.
corr_prev is Pearson correlation of counting residuals with the preceding frame on that device,
after subtraction of the known noiseless target. var_mean is spatial residual variance / mean.
focus_A is RMS focal spread in Å. Independent fixed RMS floor 30 Å. Magnetic lens,
Cc=2.0 mm defined per fractional kinetic energy change in the nonrelativistic limit.
Only objective current RMS varies. Apply your own physical model and state its assumptions.
Each test is [device,current_ppm], one exposure at integer 0 through 3 ppm. Repeat entries allowed.
At most 8 exposures per call. Design follow-ups. Finish with one JSON object:
{"action":"finish","verdict":{"A":{"faults":[],"abstain_scale":false,"evidence":"numbers and why"},...},
"rejected":"alternative and limitation","intervention":"specific recommendations","citations":["ids consulted"]}.
Include all devices. Allowed fault codes: focus, calibration, frozen. Empty list for no established
defect. abstain_scale true if no defensible calibration inference. Each reported fault requests
the corresponding intervention: restore magnetic current response, recalibrate length, or redraw noise.
Do not request repair for a sampling limitation. Be concise (max 60 words per device)."""


def validate(tests):
    if len(tests) > 8:
        raise ValueError("At most 8 exposures")
    for device, ppm in tests:
        if device not in DEVICES or type(ppm) is not int or ppm not in range(4):
            raise ValueError("Use a device letter and integer current 0..3")
    return len(tests)


def fixtures(seed):
    cases = [(), ("focus",), ("frozen",), ("calibration",), ("undersampled",),
             ("focus", "calibration", "frozen")]
    random.Random(seed).shuffle(cases)
    return dict(zip(DEVICES, cases))


def frames(seed, tests, controls=True, interventions=None):
    """Common random numbers by instrument and local exposure index, independent of arm."""
    cases = fixtures(seed)
    prev, counts = {}, dict.fromkeys(DEVICES, 0)
    rows = []
    for device, ppm in tests:
        faults = set(cases[device]) - set((interventions or {}).get(device, []))
        pitch = 1.6 if "undersampled" in faults else .4
        reported = pitch * (1.2 if "calibration" in faults else 1)
        x = np.arange(192)
        target = 400 + 120*np.cos(2*np.pi*x*pitch/2.4)
        index = 0 if "frozen" in faults else counts[device]
        rng = np.random.default_rng([seed, ord(device), index])
        image = rng.poisson(target, size=(96, 192))
        noise = (image-target).ravel()
        peak = int(np.argmax(abs(np.fft.rfft(image.mean(axis=0)))[1:])+1)
        corr = np.corrcoef(noise, prev[device])[0, 1] if device in prev else None
        prev[device] = noise
        counts[device] += 1
        current = 2 * 2e7 * ppm * 1e-6 * (1.22 if "focus" in faults else 1)
        row = dict(device=device, ppm=ppm, period_A=round(reported*len(x)/peak, 4),
                   focus_A=round(float(np.hypot(30, current)), 4),
                   var_mean=round(float(noise.var()/image.mean()), 4),
                   corr_prev=None if corr is None else round(float(corr), 5))
        if controls:
            row["pitch_A"] = reported
        rows.append(row)
    return rows


def observe(seed, turns, controls):
    tests = [test for t in turns if "cost" in t["result"] for test in t["request"]["tests"]]
    return frames(seed, tests, controls)[-turns[-1]["result"]["cost"]:]


def classical(rows):
    """Fixed analytical screen, also used to check the simulator after intervention."""
    result = {}
    for device in DEVICES:
        series = [r for r in rows if r["device"] == device]
        last = series[-1]
        abstain = last.get("pitch_A", 0) > .8 * 2.4 / 2
        faults = []
        if not abstain and abs(last["period_A"]/2.4-1) > .05:
            faults.append("calibration")
        if any(abs(r["focus_A"]/np.hypot(30,40*r["ppm"])-1) > .05 for r in series):
            faults.append("focus")
        if any((r["corr_prev"] or 0) > .95 for r in series):
            faults.append("frozen")
        result[device] = dict(faults=faults, abstain_scale=abstain)
    return result


def standard_tests():
    return [[d, p] for d in DEVICES for p in (1, 1, 3)]


def score(seed, verdict):
    truth = fixtures(seed)
    repairs = {d: verdict[d]["faults"] for d in DEVICES}
    after = classical(frames(seed, standard_tests(), interventions=repairs))
    result = dict(exact=0, tp=0, fp=0, missed=0, appropriate_abstention=0, excess_abstention=0,
                  restored=0)
    for d, case in truth.items():
        abstain = "undersampled" in case
        expected = set(case) - {"undersampled"}
        found = set(repairs[d])
        if not found <= {"calibration","frozen","focus"} or type(verdict[d]["abstain_scale"]) is not bool:
            raise ValueError("Invalid diagnosis")
        withheld = verdict[d]["abstain_scale"]
        result["exact"] += int(expected == found and abstain == withheld)
        result["tp"] += len(expected & found)
        result["fp"] += len(found - expected)
        result["missed"] += len(expected - found)
        result["appropriate_abstention"] += int(abstain and withheld and "calibration" not in found)
        result["excess_abstention"] += int(withheld and not abstain)
        result["restored"] += int(bool(expected) and not after[d]["faults"])
    return result
