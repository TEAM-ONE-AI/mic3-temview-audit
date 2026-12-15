# Finding: Realistic TEM and HAADF-STEM exports omit shot noise on gold

**Team:** MIC3 temview-audit  
**TEM-view commit:** `54f8bba11a448ea0872020695580ede2923d27b8`  
**Registrations:** `H-shot-noise-is-independent-betwee-cdaf29e6`, `H-realistic-tem-stem-images-carry--49dc49e4`.

## Reproduce

Run `python repro.py` for the six exposure pairs and seeded counting controls. The following prints the public setting description and a zero difference.

```python
import numpy as np
import temview_kit as tk
t = tk.connect()
print(t.info()["settings"]["realistic"])
t.set(mode="tem")
t.set(specimen="au", kV=200, dose=10, realistic=True)
a = t.acquire().arrays["image"]
t.step(1)
b = t.acquire().arrays["image"]
print(t.state()["clarity"], np.max(abs(a-b)))
```

## What should happen

The setting promises “shot noise and real detectors”. [Grob et al. (2013)](https://pubmed.ncbi.nlm.nih.gov/23747527/) use stochastic single-electron responses to characterize TEM cameras. For independent equal exposures the single-frame noise variance is half the variance of their difference. An ideal unit-gain counter with $N=D p^2$ incident electrons per pixel and normalized intensity $I$ gives $\sigma=\sqrt{\langle I\rangle/N}$. The comparison below simulates independent Poisson pairs on the same ideal arrays.

| Dose (e⁻/Å²) | Incident e⁻/px | TEM control RMS | HAADF control RMS | Both exports RMS |
|---:|---:|---:|---:|---:|
| 10 | 1.28 | 0.876 | 0.199 | 0 |
| 100 | 12.76 | 0.278 | 0.0633 | 0 |
| 1000 | 127.55 | 0.0877 | 0.0199 | 0 |

![Paired noise RMS in arbitrary signal units](figure.png)

All 50,176 pixels are identical between exposures and to the corresponding ideal image in every row. There is no intervening reset between real exposures. The control RMS agrees with the counting prediction within 1%. Native 0.357 Å pixels are compared directly without Fourier filtering or resampling. A gain or detector MTF can change the RMS in arbitrary units. The decisive observation is exact equality, independent of gain. The registered excess factor is zero, outside 1.195 ± 50%. We make no quantitative DQE or MTF claim from a zero residual.

Other modes provide a positive control. The registered variance–mean sweep `H-detector-noise-variance-is-propo-00b9e378` returns slopes of 1.025 for EELS and 1.073 for EDS. We exclude evolving specimens from the paired inference because damage can also change the image.

## How much it matters

At 10 e⁻/Å² the TEM counting example has roughly 0.88 RMS on a mean near one. The exported images give zero frame noise. Students using these arrays to estimate exposure requirements or the benefit of averaging can infer unlimited precision. This finding concerns the kit image arrays only.
