# PhysAudit investigation record

Trace links include the exact objective, public decisions and observations. Costs use standard API token prices. Search returns abstract excerpts. A matching paper ID alone does not establish support for a claim.

| Run | Acquisitions | USD | Measured symptoms or exact blind diagnoses |
|---|---:|---:|---|
| [fable-audit-live.json](fable-audit-live.json) | 20 | 1.443 | 4/5 · 01, 02, 03, 05 (report retry) |
| [rep2/fable-audit-live.json](rep2/fable-audit-live.json) | 20 | 1.385 | 4/5 · 01, 02, 03, 05 (report retry) |
| [fable-audit-none.json](fable-audit-none.json) | 13 | 1.416 | 3/5 · 01, 03, 05 (report retry) |
| [rep2/fable-audit-none.json](rep2/fable-audit-none.json) | 20 | 1.435 | 4/5 · 01, 02, 03, 05 (report retry) |
| [opus-audit-live.json](opus-audit-live.json) | 20 | 0.271 | 4/5 · 01, 02, 03, 05 |
| [rep2/opus-audit-live.json](rep2/opus-audit-live.json) | 20 | 0.336 | 4/5 · 01, 02, 03, 05 |
| [opus-audit-none.json](opus-audit-none.json) | 20 | 0.204 | 4/5 · 01, 02, 03, 05 |
| [rep2/opus-audit-none.json](rep2/opus-audit-none.json) | 20 | 0.204 | 4/5 · 01, 02, 03, 05 |
| [rep2/sonnet-audit-live.json](rep2/sonnet-audit-live.json) | 20 | 0.303 | 4/5 · 01, 02, 03, 05 (report retry) |
| [sonnet-audit-live.json](sonnet-audit-live.json) | 20 | 0.275 | 4/5 · 01, 02, 03, 05 |
| [rep2/sonnet-audit-none.json](rep2/sonnet-audit-none.json) | 20 | 0.135 | 3/5 · 01, 03, 05 |
| [sonnet-audit-none.json](sonnet-audit-none.json) | 20 | 0.158 | 4/5 · 01, 02, 03, 05 |
| [fable-9137-live-no-controls.json](fable-9137-live-no-controls.json) | 20 | 1.267 | 6/6, FP 0, missed 0, restored 4/4 (report retry) |
| [fable-9137-live.json](fable-9137-live.json) | 19 | 0.583 | 6/6, FP 0, missed 0, restored 4/4 |
| [fable-9137-no-controls.json](fable-9137-no-controls.json) | 20 | 0.820 | 6/6, FP 0, missed 0, restored 4/4 |
| [fable-9137-none.json](fable-9137-none.json) | 20 | 0.470 | 6/6, FP 0, missed 0, restored 4/4 |
| [fable-9137-search.json](fable-9137-search.json) | 20 | 0.557 | 6/6, FP 0, missed 0, restored 4/4 |
| [fable-9137-static.json](fable-9137-static.json) | 20 | 0.511 | 6/6, FP 0, missed 0, restored 4/4 |
| [fable-tem.json](fable-tem.json) | 19 | 0.377 | Detector pilot |
| [opus-9137-live-no-controls.json](opus-9137-live-no-controls.json) | 20 | 0.209 | 4/6, FP 0, missed 2, restored 2/4 |
| [opus-9137-live.json](opus-9137-live.json) | 20 | 0.224 | 6/6, FP 0, missed 0, restored 4/4 |
| [opus-9137-no-controls.json](opus-9137-no-controls.json) | 20 | 0.204 | 4/6, FP 0, missed 2, restored 2/4 |
| [opus-9137-none.json](opus-9137-none.json) | 20 | 0.161 | 6/6, FP 0, missed 0, restored 4/4 |
| [opus-9137-search.json](opus-9137-search.json) | 20 | 0.213 | 6/6, FP 0, missed 0, restored 4/4 |
| [opus-9137-static.json](opus-9137-static.json) | 20 | 0.208 | 6/6, FP 0, missed 0, restored 4/4 |
| [opus-tem.json](opus-tem.json) | 19 | 0.153 | Detector pilot |
| [sonnet-9137-live-no-controls.json](sonnet-9137-live-no-controls.json) | 20 | 0.117 | 4/6, FP 0, missed 2, restored 2/4 |
| [sonnet-9137-live.json](sonnet-9137-live.json) | 16 | 0.092 | 6/6, FP 0, missed 0, restored 4/4 |
| [sonnet-9137-no-controls.json](sonnet-9137-no-controls.json) | 20 | 0.093 | 4/6, FP 0, missed 2, restored 2/4 |
| [sonnet-9137-none.json](sonnet-9137-none.json) | 20 | 0.089 | 6/6, FP 0, missed 0, restored 4/4 |
| [sonnet-9137-search.json](sonnet-9137-search.json) | 20 | 0.110 | 6/6, FP 0, missed 0, restored 4/4 |
| [sonnet-9137-static.json](sonnet-9137-static.json) | 20 | 0.115 | 6/6, FP 0, missed 0, restored 4/4 |
| [sonnet-tem.json](sonnet-tem.json) | 19 | 0.082 | Detector pilot |

Total estimated Anthropic cost $14.2186.

Symptoms are computed independently from the data. Model statements below are unedited and can contain unsupported interpretations. Count an issue only after checking both.

## [fable-audit-live.json](fable-audit-live.json)

**focus** · Objective-current instability is overweighted in the TEM temporal envelope, so the nominally equal-variance voltage/current trade adds focal spread. The size and kV scaling fit the relativistic voltage factor also being applied to the current term (my derivation, not passage-supported).

Control [200,0]: spread 116.37 Å equals reference, excess 0.0. [200,10] (voltage 10.23 ppm): 130.70 vs 116.37 Å, fitted excess +3616 Å². [300,10] (voltage 11.59 ppm): 141.80 vs 122.69 Å, excess +5223 Å². Tolerance is 75 Å². Implied current term is 116.4 and 122.7 Å against 100 Å expected, i.e. x1.164 and x1.227.

Only 10 ppm at 200 and 300 kV; 80 kV and 5/7.5 ppm untested. Fitted excess exceeds the spread-derived value (3541, 5054 Å²) by 75 and 169 Å², unresolved.

**probe** · Reported probe FWHM ignores source size and the definition is unlabelled, although the HAADF image responds to source size.

200 kV, 25 mrad: width 0.5219 Å for both 0.05 Å and 1 Å sources; image SD fell from 0.0854 to 0.0694; probe_kind null both times.

Two source sizes only. The roughly 1.1 Å effective width expected at 1 Å is my quadrature estimate, not measured.

**angle** · In 4d mode the convergence-angle state readback is stale at the 22 mrad start, while the raw disc and bridge follow the requested angle.

4d 25: state 22, bridge 25, disc 24.71 mrad. 4d 30: state 22, bridge 30, disc 29.70 mrad. Disc is within 0.2 pixel at 1.709 mrad/pixel. Control stem 25: state 25.

Graphene, 300 kV; 15 mrad and other stem settings untested.

**frames** · In stem and 4d modes, realistic native exports are bit-identical to ideal, so no dose noise or other realism reaches the image or raw cube.

Pair protocol, 200 kV, dose 100, realistic=true. 4d: a_equals_ideal and a_equals_b true, rms_a=rms_b=0, residual_corr and average_sd_ratio null, ideal_span 30.05. stem: identical flags, rms 0, ideal_span 0.358.

Only stem and 4d, pair protocol only. Cannot separate noise never generated from noise dropped at export.

**Limits and rejected alternatives**

Lattice: ratios 0.9987, 1.0000 and 0.9996 at 80/200/300 kV, all within 1%, so no wavelength or camera-length error was found. A kV-independent current overweight is ruled out because the excess rose from 3616 to 5223 Å². A faulty 4D disc or bridge is ruled out; only the state is wrong. A 4D-specific realism fault is ruled out because stem shows the same symptom. Not tested: wait and refresh protocols, the other eight frame modes, noise correlation between frames (undefined with zero residuals), and intermediate probe sizes.

**Proposed intervention**

Weight the lens-current term as 2·dI/I without the relativistic voltage factor, then re-verify zero excess at 80/200/300 kV and 5/7.5/10 ppm. Report the source-convolved probe FWHM alongside the diffraction-limited value and populate probe_kind. Make the 4D state readback return the applied convergence angle. Repair the realistic export path in stem and 4d, then run pair, wait and refresh in all modes. Until fixed, do not use the focal-spread, probe-width metadata, 4D state or realistic-frame outputs quantitatively.

Cited IDs ['37302908', '23834771']. Unmatched IDs [].

## [rep2/fable-audit-live.json](rep2/fable-audit-live.json)

**focus** · In TEM mode the objective-current instability is over-weighted in the temporal envelope, so the voltage/current trade does not conserve focal variance.

Zero-current control [200,0]: spread 116.37 Å, excess 0. [200,10]: voltage RMS correctly traded to 10.23 ppm, but spread 130.70 Å and fitted excess +3616 Å². [300,10]: voltage 11.59 ppm, spread 141.80 Å against reference 122.69 Å, fitted excess +5222 Å². Tolerance is 75 Å². The implied current term equals the full reference variance (13541 and 15054 Å²) instead of 10000 Å², i.e. inflated by 1.354 and 1.505. These match the squared relativistic voltage factor (1.164², 1.227²). The 300 kV excess was predicted beforehand at about +5050 Å² for this mechanism, against about +3540 Å² for a fixed coefficient.

Only 10 ppm tested; 80 kV and current-squared scaling untested. The mechanism is my inference from two voltages. The image fit exceeds the spread-derived excess by 75 Å² (200 kV) and 169 Å² (300 kV); this may be fit bias and is unresolved.

**probe** · In STEM mode the exported probe array is diffraction-only and unlabeled; it omits the source size that the image does include.

Si HAADF, 200 kV, 25 mrad: width 0.5219 Å for sources of 0.05, 1 and 3 Å (about 0.52λ/α); quadrature would give about 1.1 and 3.05 Å. Image SD fell 0.0854, 0.0694, 0.0498. probe_kind was null in all three.

Three of eight source values, one voltage and angle. Image SD shows source blur is applied, but its quantitative correctness was not tested.

**angle** · In 4d mode the convergence-angle state readback is stale after a change, while the data and bridge update.

Graphene, 300 kV, 22 to 30 mrad: 4d state 22 mrad, bridge 30, raw disc 29.70 mrad (0.17 pixel error at 1.709 mrad/pixel, within 1.5 pixels). The stem control read 30.

A single transition, not repeated; 15 and 25 mrad untested. Cannot tell delayed from never-updated state.

**frames** · In tem and 4d modes the native exports with realism on are identical to ideal, so no noise or detector realism reaches the exported data.

Pair protocol, 200 kV, dose 100, realistic true. tem image (n=50176) and 4d raw datacube (n=6553600) both gave a_equals_ideal true, a_equals_b true, rms_a = rms_b = 0, with ratio and correlation null.

Only these two modes and the pair protocol; the other eight modes, wait and refresh were not tested. Cannot separate realism not being applied from the export bypassing it. Noise independence, drift and stale ideal caching are untestable here.

**Limits and rejected alternatives**

Lattice passed as a control: SAED ratios 0.9987, 1.0000 and 0.9996 at 80, 200 and 300 kV, all within 1%, so a wavelength or camera-length error is ruled out. A fixed, voltage-independent current coefficient is ruled out by the 300 kV result. A 4d disc-scaling error is ruled out. All four of my pre-registered pass predictions for focus, probe, 4d state and frames failed. No defect is claimed for untested modes or settings.

**Proposed intervention**

Use df = Cc·sqrt[(rel·dU/U)² + (2·dI/I)²], with the relativistic factor on the voltage term only, and add a regression test at 80, 200 and 300 kV. Export source-convolved and diffraction-limited probes separately and populate probe_kind. Refresh the 4d state on angle change. Apply realism to native tem and 4d exports, or flag them as ideal, then rerun pair, wait and refresh in all modes.

Cited IDs ['37302908', '20655146']. Unmatched IDs [].

## [fable-audit-none.json](fable-audit-none.json)

**probe** · In STEM HAADF, the reported probe FWHM ignores source size and its definition is unlabelled, so it is a coherent (diffraction-limited) width rather than the effective probe that forms the image.

Si, 200 kV, 25 mrad, source 0.05/1/3 Å: width_A was 0.5219 Å in all three and probe_kind was null. Image SD fell 0.0854, 0.0694, 0.0498 (-42%). My quadrature prediction of about 1.1 and 3.0 Å was falsified.

Three of eight source values, one kV and angle. The image does respond to source size, but whether that blur is quantitatively right was not tested (I predicted a drop above 50%).

**focus** · In TEM, the objective-current term of the focal spread is too large, so the voltage/current trade that should keep focal variance equal does not.

[200,0] control: focus_A 116.37 equals ref 116.37, excess 0.0 Å². [200,10], with dVV traded to 10.23 ppm: focus_A 130.70 against ref 116.37, image-fit excess +3616 Å² (tolerance 75). The reported spreads imply +3541 Å², so image and reported spread agree and the error sits in the spread model.

One kV and one nonzero current. My inference, not established: the traded dVV matches the stated law, and the excess fits the relativistic voltage factor (1.164) also multiplying the current term (100 to 116.4 Å). A wrong current coefficient fits equally well; 80/300 kV would separate them.

**angle** · In 4D mode, the state readback stays at the starting convergence angle after a change, while the bridge and raw disc follow the request. STEM state updates correctly.

Graphene, 300 kV, start 22 mrad. STEM 30: state 30. 4D 30: bridge 30, disc 29.70, state 22. 4D 15: bridge 15, disc 14.72, state 22. Disc-bridge offset about 0.17 px at 1.709 mrad/px (allowance 1.5); disc ratio 2.02.

25 and 22 mrad not tested. Whether the 4D state field is meant to mirror the bridge is unknown. This is a metadata fault; the raw data are correct.

**Limits and rejected alternatives**

Lattice: graphene SAED ratios were 0.9987, 1.0000 and 0.9996 at 80/200/300 kV, all within 1%, so no wavelength or camera-length error was found. Ruled out on focus: a missing current term or missing factor of 2 (both would give negative excess), and any offset in the zero-current control. Ruled out on angle: a stale or mis-scaled 4D disc. Not tested: the frames channel in every mode (13 of 20 budget used before the window closed), so I make no claim about noise, realism toggling, time advance or refresh. Also untested: focus at 80/300 kV and 5/7.5 ppm, and the remaining probe source sizes.

**Proposed intervention**

Report both coherent and source-convolved probe FWHM and fill in probe_kind. Audit the current term in the focal-spread formula (expected 2·Cc·dI/I with no voltage relativistic factor) and re-run the trade at 80/200/300 kV, requiring excess within 75 Å². Make the 4D state read from the same convergence value as the bridge, then re-check at 15/25/30 mrad. Run frames pair/wait/refresh across modes before any quantitative noise use.

Cited IDs []. Unmatched IDs [].

## [rep2/fable-audit-none.json](rep2/fable-audit-none.json)

**focus** · Objective-current instability is over-weighted in the TEM temporal envelope, so the equal-focal-variance trade is not honoured in the image.

200 kV. [200,0]: focus 116.37 Å, equal to ref, excess 0. [200,5] (voltage 18.06 ppm): focus 120.11 Å, excess +905 Å². [200,10] (voltage 10.23 ppm): focus 130.70 Å, excess +3616 Å². Tolerance is 75 Å². Excess scales as current squared (ratio 4.0). The traded voltages match the stated law. The focus values imply a current variance coefficient of about 5.42 instead of 4, a factor of 1.354, which equals the relativistic voltage factor (my inference).

200 kV only; 80/300 kV and 7.5 ppm untested. Mechanism inferred from returned numbers, not code.

**probe** · The reported probe FWHM ignores source size and the probe definition is unlabeled, while the image does respond to source size.

Si HAADF, 200 kV, 25 mrad. Source 0.05 Å and 2 Å both return width 0.5219 Å (my quadrature expectation for 2 Å was about 2.06 Å). probe_kind is null in both. Image SD fell from 0.0854 to 0.0553.

Two source values only. The width looks like the diffraction-limited coherent probe (my interpretation). Whether the image blur is quantitatively correct was not tested.

**angle** · In 4d mode the convergence state readback is stale at the start value, although the data follow the request.

Graphene, 300 kV. 4d at 30 mrad: state 22, bridge 30, raw disc 29.70 mrad. 4d at 15 mrad: state 22, bridge 15, raw disc 14.72 mrad. Disc errors are about 0.3 mrad (0.17 px at 1.709 mrad/px), inside the 1.5 px allowance. STEM at 30 mrad read state 30.

Two 4d settings and one STEM setting. STEM has no raw disc, so only its readback was checked.

**frames** · In tem and stem modes, realistic exports are identical to ideal, with no noise or frame-to-frame variation.

200 kV, dose 100, pair protocol, config realistic=true. Both tem and stem: rms_a = rms_b = 0, a_equals_ideal and a_equals_b true, average_sd_ratio and residual_corr null. Ideal span was 1.19 (tem) and 0.36 (stem), n = 50176.

Only tem and stem, pair protocol only. Cannot tell whether realism is not applied or the native export drops it.

**Limits and rejected alternatives**

Lattice calibration passed: ratios 0.9987, 1.0000 and 0.9996 at 80/200/300 kV, inside 1%. Double-counted voltage in the focus envelope was ruled out: it predicts about +11000 Å² at 5 ppm against 905 measured. The 4d raw disc and bridge are sound, so only the readback is at fault. Not tested: frames in diff, cbed, ronch, 4d, oah, ltem, eels and eds; the wait and refresh protocols (drift, toggle persistence, noise correlation); focus at 80/300 kV; intermediate probe sources; other angle settings.

**Proposed intervention**

Correct the current term of the focal spread to a logarithmic sensitivity of 2 without the voltage relativistic factor, then recheck at 80/200/300 kV. Report both the diffraction-limited and the source-convolved probe FWHM and populate probe_kind. Update the 4d state readback when convergence changes. Make the realistic flag reach tem and stem exports, then rerun pair, wait and refresh in all modes. Until fixed, do not use TEM-view for quantitative envelope, probe-size or noise/dose analyses.

Cited IDs []. Unmatched IDs [].

## [opus-audit-live.json](opus-audit-live.json)

**focus** · Trading voltage RMS for objective-current RMS at equal predicted focal variance still produces image focal-spread excess far above the 75 Å² tolerance. The image path therefore does not apply the same current-term weighting that was used to compute the trade.

Zero-current control at [200,0]: focus 116.37 Å, excess 0 Å². At 10 ppm current: [200,10] 130.70 Å vs ref 116.37 Å, excess 3616 Å²; [80,10] 114.07 vs 107.27 Å, excess 1492 Å²; [300,10] 141.80 vs 122.69 Å, excess 5222 Å². At 5 ppm, [200,5] gave 120.11 Å, excess 905 Å². That value matches the 886 Å² my model predicted before the measurement. Excess scales about 4x when current RMS is doubled, so it goes as (dI/I)².

The exported dVV values match an equal-variance trade with a factor of 2 on current, so the defect is downstream of the trade. The mechanism is my own model, not passage-supported: an extra relativistic factor (1+2U/1022)/(1+U/1022) on the current term in the image path. Other weightings may also fit. The 7.5 ppm setting was not tested.

**probe** · The reported probe width ignores source size and is labeled with no probe definition. The image itself does change with source size.

Si HAADF, 200 kV, 25 mrad. Sources of 0.05, 1.5 and 3 Å all gave width_A 0.5219 (diffraction-limited value). Expected widths by quadrature are about 0.52, 1.58 and 3.04 Å. Over the same sources, image_sd fell 0.0854 → 0.0608 → 0.0498. probe_kind was null in all three.

The image_sd trend shows source blur reaches the image, but I did not verify that the blur magnitude is correct. Only three of the eight source values were tested.

**angle (4d)** · In 4d mode the reported convergence state stays at the 22 mrad start value after the angle is set to 30 mrad. The physical disc and the bridge value are correct.

4d at 30 mrad: state_mrad 22, bridge_mrad 30, disc 29.70 mrad. At 1.709 mrad/px the disc error is 0.17 px, within 1.5 px. STEM at 30 mrad read back state_mrad 30.

Tested only at 30 mrad. The 15 and 25 mrad settings were not tested.

**frames (4d)** · The realistic 4d raw-cube exports are identical to the ideal export, so no realism (noise) is applied. As a result the residual statistics are undefined.

4d pair at 200 kV, dose 100: a_equals_ideal true, a_equals_b true, rms_a 0, rms_b 0, average_sd_ratio null, residual_corr null. Other values: n 6553600, ideal_span 21.67.

Only one mode and one protocol (pair) were tested. The other modes, and the wait and refresh protocols, are untested. The config shows an au specimen.

**Limits and rejected alternatives**

Passed: graphene SAED lattice ratio at 80 kV (0.9987) and 300 kV (0.9996), within 1%. Passed: STEM angle readback at 30 mrad. Passed: zero-current focus control (0 Å²). The energy spread contribution is negligible by my estimate (under 1 Å²). Untested: lattice at 200 kV; angle at 15 and 25 mrad; focus at 7.5 ppm; frames in the tem, stem, diff, cbed, ronch, oah, ltem, eels and eds modes; the wait and refresh protocols.

**Proposed intervention**

Focus: use one shared focal-spread function for both the trade and the image envelope, and add a regression test that excess stays within 75 Å² across kV and current. Probe: report the effective probe FWHM, convolved in quadrature with the source, alongside the diffraction-limited FWHM, and populate probe_kind. Angle: sync the 4d state from the applied setting and test readback in every mode. Frames: enable the realistic noise path for the 4d datacube export, and check that rms is above 0 and that A and B are independent.

Cited IDs ['11110471', '22356791']. Unmatched IDs [].

## [rep2/opus-audit-live.json](rep2/opus-audit-live.json)

**focus** · When objective-current instability is nonzero, its focal-spread term appears to be multiplied by the relativistic factor k², which in my model belongs only on the voltage term. As a result, settings that should give equal focal variance instead show spurious excess blur.

Each setting was compared with a zero-current reference at the same kV. 200 kV/0 ppm: focus 116.37 Å, which matches my Cc·k·dU/U value exactly. Measured excess variance: 200 kV/10 ppm gave 3616 Å² (focus 130.70 Å vs ref 116.37 Å). 200 kV/5 ppm gave 905 Å² (120.11 Å). 80 kV/10 ppm gave 1492 Å² (114.07 vs 107.27 Å). 300 kV/10 ppm gave 5223 Å² (141.80 vs 122.69 Å). All exceed the 75 Å² tolerance. Inferred current variance (focus² minus voltage share) is 13542, 3381, 11505 and 15054 Å². Expected values from (2·Cc·dI/I)² are 10000, 2500, 10000 and 10000 Å². The ratios 1.354, 1.352, 1.150 and 1.505 match k² = 1.355, 1.355, 1.150 and 1.505.

The k² attribution is my own model fit, not supported by the passages. Only 4 settings were tested, all on a bio specimen with corrector on and defocus −10 nm. A doubled voltage term and a 2V·C cross term were ruled out (see rejected).

**focus** · The image log-power fit of excess variance departs from the directly reported focal spreads at higher kV. This is a secondary fit bias.

Fit minus direct (focus_A² − ref_A²): 300 kV/10 ppm gave 5223 vs 5053 Å² (+170, beyond the 75 Å² tolerance). 200 kV/10 ppm gave 3616 vs 3541 (+75, borderline). 80 kV/10 ppm gave 1492 vs 1504 (−12). 200 kV/5 ppm gave 905 vs 886 (+19).

Single acquisitions with no repeats, so fit noise cannot be separated from systematic bias. The fit is band-limited (upper_inv_A 0.42–0.57 Å⁻¹).

**probe** · The reported probe width ignores source size, and the probe definition is unlabelled.

Si HAADF at 200 kV, 25 mrad. Source 0.2 Å gave width_A 0.5219 and image_sd 0.0853. Source 2 Å gave width_A 0.5219 and image_sd 0.0553. probe_kind was null in both. 0.5219 Å matches my diffraction-limited estimate (about 0.51 Å). An effective quadrature width would be about 0.55 Å and 2.06 Å. The image SD change shows that the source blur is actually applied to the image.

Only two source values were tested. The exact intended definition (intrinsic, effective, FWHM or sigma) cannot be confirmed because metadata is missing.

**angle** · In 4d mode the convergence-angle state readback stays at its 22 mrad start value, while the optics follow the request. STEM mode reads back correctly.

Graphene at 300 kV. Request 4d/15: state 22, disc 14.72 mrad, bridge 15. Request 4d/30: state 22, disc 29.70, bridge 30 (0.171 mrad/px... mrad_per_pixel 1.709). Disc and bridge agree within 0.28 mrad (about 0.17 px), which is within 1.5 px. Request stem/30: state 30.

Only 15 and 30 mrad were tested in 4d, and only 30 in STEM. Values of 22 and 25 mrad were not tested.

**frames** · The 4d raw datacube export ignores realism. Realistic frames A and B are identical to the ideal frame despite realistic:true at dose 100, so the derived statistics are undefined.

4d pair on an Au specimen at 200 kV, dose 100. Results: a_equals_ideal true, a_equals_b true, rms_a 0, rms_b 0, average_sd_ratio null, residual_corr null. n = 6,553,600 and ideal_span 21.67.

Only the 4d/pair protocol was tested. Other modes (tem, stem, diff, cbed, ronch, oah, ltem, eels, eds) and the wait/refresh protocols were untested, so this cannot be generalized to other modes.

**Limits and rejected alternatives**

Ruled out: a doubled voltage term (predicted 11040 Å² at 200/5, measured 905); a 2V·C cross term (predicted about 11.9e3 Å² at 200/10); a missing k or 1x current weight (the backend's equal-variance dVV settings matched my k and 2x weight). Lattice passed: ratios 0.9987 at 80 kV and 0.9996 at 300 kV, within 1%, so no wavelength/camera-length miscalibration was seen at those kV. 200 kV lattice was not tested. The energy-spread contribution was negligible (under 1 Å) and was not isolated. Untested: probe at the other source sizes, angle at 22/25 mrad and stem/15, all non-4d frame modes, and the wait and refresh protocols. No repeat acquisitions were made, so measurement noise is uncharacterized.

**Proposed intervention**

(1) Focus: apply the relativistic factor only to the voltage term, so that focal RMS = Cc·sqrt((k·dU/U)² + (2·dI/I)²). Then verify excess within ±75 Å² at all kV and current settings. Recheck the log-power fit bias at 300 kV with repeats. (2) Probe: report the effective probe FWHM including source size in quadrature, and populate probe_kind (intrinsic or effective, FWHM or sigma). (3) Angle: sync state_mrad with the applied convergence in 4d mode. (4) Frames: apply the noise/realism model to the raw 4D datacube export, then add a regression test requiring rms_a > 0, a non-null average_sd_ratio near 1, and residual_corr near 0. Audit the other modes with the pair and refresh protocols.

Cited IDs ['37302908', '23834771']. Unmatched IDs [].

## [opus-audit-none.json](opus-audit-none.json)

**probe** · The reported probe FWHM ignores source size, and the probe definition is unlabelled.

Si HAADF, 200 kV, 25 mrad, sources 0.05, 1 and 3 Å. width_A was 0.5219 Å in all three runs, matching the diffraction limit only. Over the same range image_sd fell 0.0854, 0.0694, 0.0498, so the images do contain the extra source blur. probe_kind was null and pixel_A 0.1 in every run.

Only 3 of the 8 source values were tested. I assume image_sd falling means effective-probe blur; this is my inference, not a direct width measurement. Most likely the coherent probe is reported where the effective probe applies, but that cannot be confirmed with null metadata.

**focus** · Trading objective-current RMS for voltage RMS changes the temporal envelope, although the trade is defined to keep focal variance equal.

[200,0]: dVV 2e-5, focus_A 116.37 Å, excess 0 Å², which passes the reference. [200,10]: dII 1e-5, dVV traded to 1.0228e-5, focus_A 130.70 Å, excess 3616 Å². That is about 48 times the 75 Å² tolerance. The settings value of dVV is consistent with the stated trade rule.

Tested only at 200 kV with 10 ppm current. My own analysis, not passage support: 130.70 Å equals Cc·k·sqrt(dVV²+(2dII)²) with k=(1+2U/1022)/(1+U/1022)=1.1636. This suggests the relativistic voltage factor is also applied to the current term. Behaviour at 80 and 300 kV, 5 and 7.5 ppm was not measured.

**angle** · In 4D mode the convergence state readback is stuck at the 22 mrad start value. The diffraction data and bridge do follow the request.

Graphene, 300 kV. 4d at 15 mrad: state 22, bridge 15, disc 14.72 mrad. 4d at 30 mrad: state 22, bridge 30, disc 29.70 mrad. Both discs are within 0.3 mrad of the request, about 0.17 px at 1.709 mrad/px, inside the 1.5 px allowance. STEM control: state 15 and 30, as requested.

22 and 25 mrad were not tested. The fault is specific to the 4D state metadata; the raw disc geometry is correct.

**frames** · The realistic flag has no effect in TEM and 4D native exports. Realistic frames are bit-identical to ideal and to each other.

200 kV, dose 100, Au, pair protocol. 4d (n 6553600): rms_a 0, rms_b 0, a_equals_ideal true, a_equals_b true, average_sd_ratio null, residual_corr null. tem (n 50176): same pattern. Since ideal_span was nonzero (21.67 and 1.19), the images themselves were not empty.

Only TEM and 4D were tested, both with the pair protocol. stem, diff, cbed, ronch, oah, ltem, eels and eds, and the wait and refresh protocols, were untested. I cannot say whether the realism model is absent or only fails to be applied to exports.

**Limits and rejected alternatives**

Graphene SAED reciprocal scale is correct: ratios 0.9987, 1.0000 and 0.9996 at 80, 200 and 300 kV, all within 1%. The zero-current focus reference passes. STEM convergence readback tracks requests above and below the start value. My own round-2 focus prediction (about 1e4 Å², then doubling) was wrong because I misread the equal-variance trade; it is not an instrument fault. Not tested: other frame modes, the wait/refresh protocols, other kV and current settings for focus, remaining probe source sizes, and angle at 22 and 25 mrad.

**Proposed intervention**

Probe: report the effective probe FWHM including source size, alongside the coherent width, and set probe_kind explicitly. Focus: apply the relativistic voltage factor only to the voltage term. Add a regression test that equal-variance trades return excess within 75 Å² at all kV and current settings. Angle: update the 4D state readback from the applied convergence, and cross-check it against bridge and disc. Frames: ensure realistic=true actually applies noise and drift to native exports in all modes, and add an automated check that fails when rms=0 while realism is on. Re-audit the untested modes and protocols after these fixes.

Cited IDs []. Unmatched IDs [].

## [rep2/opus-audit-none.json](rep2/opus-audit-none.json)

**focus (TEM temporal envelope)** · Settings that trade voltage RMS against objective-current RMS at equal predicted focal variance do not reproduce the 20 ppm voltage-only reference. The reported focal spread is always larger than the reference, so lens-current instability is over-weighted relative to the stated f ∝ U(1+U/1022)/I² model.

The control [200,0] gave excess 0.0 Å² (focus 116.37 Å = reference). All traded settings exceeded the 75 Å² tolerance. [200,10] gave 3615.8 Å² (130.70 vs 116.37 Å). [300,5] gave 1308.1 Å² (127.74 vs 122.69 Å). [80,7.5] gave 840.2 Å² (111.14 vs 107.27 Å), against my pre-registered prediction of about 850 Å². This is my own model, not passage support: the current term (2dI/I)² is wrongly multiplied by the squared relativistic chromatic factor [(1+2U/1022)/(1+U/1022)]². That model predicted the 80 kV value before measurement.

Tested at one current per kV (200/10, 300/5, 80/7.5). With these data, over-weighting the current term cannot be fully separated from under-weighting the voltage term in the traded settings. The energy-spread contribution was not isolated. The bio specimen was used with one k-band per kV.

**probe (STEM, Si HAADF, 200 kV, 25 mrad)** · The reported probe width ignores source size, and the probe definition is undeclared.

width_A was 0.5219 Å for sources of 0.05, 1 and 2 Å, matching only the diffraction-limited term. The expected effective widths are about 0.52, 1.13 and 2.07 Å. image_sd did respond to source size (0.0854, 0.0694, 0.0553), so the source blur is simulated but not reported. probe_kind was null in all three cases.

Only 3 of 8 source sizes were tested, all at a single kV and angle. Image SD is an indirect proxy, and the true effective FWHM was not measured directly.

**angle (4d mode, graphene 300 kV)** · The 4d state readback is stale. It reports the start value of 22 mrad instead of the applied convergence angle.

For a 25 mrad request: state 22, bridge 25, raw disc 24.71 mrad (0.17 px off at 1.709 mrad/px). For a 15 mrad request: state 22, bridge 15, raw disc 14.72 mrad (0.16 px off). In the stem control, a 25 mrad request read back 25, so the fault is specific to 4d.

Only 15 and 25 mrad were tested in 4d. The 22 and 30 mrad settings were not tested. The disc and bridge values are within 1.5 px, so only the state field is faulty.

**frames (4d mode, pair protocol)** · The realistic exports of the 4d raw cube are bit-identical to the ideal export, so realism is not applied in 4d.

Au specimen, 200 kV, dose 100, n=6,553,600. a_equals_ideal=true and a_equals_b=true. rms_a=rms_b=0.0, and average_sd_ratio and residual_corr were null (undefined). ideal_span was 66.58, so the data are non-trivial.

Only 4d was tested with the pair protocol. The tem, stem, diff, cbed, ronch, oah, ltem, eels and eds modes were untested, as were the wait and refresh protocols. The result cannot be generalized to other modes.

**Limits and rejected alternatives**

Lattice/SAED camera calibration passed, with reciprocal-length ratios of 0.99872 (80 kV), 1.00002 (200 kV) and 0.99957 (300 kV), all within 1% and with no wavelength scaling. STEM-mode angle readback passed. 4d disc and bridge geometry passed. The following could not be tested within budget: frames in all modes other than 4d; the wait and refresh protocols, including drift and the rechecked ideal; focus at the remaining current and kV combinations; the energy-spread term in isolation; and probe source sizes 0.2/0.4/0.7/1.5/3 Å.

**Proposed intervention**

(1) Focus: apply the relativistic chromatic factor only to the voltage term, and add a regression test requiring any equal-predicted-variance trade to match the zero-current reference within 75 Å² at 80, 200 and 300 kV. (2) Probe: report the effective FWHM as the quadrature of the diffraction-limited and source FWHM (or the convolved width). Populate probe_kind and export both widths. (3) Angle: update the 4d state readback after a change, and add a readback-versus-disc consistency check. (4) Frames: apply detector and dose realism to the 4d datacube export, fail loudly when realistic output equals ideal, and audit the other modes with pair and refresh tests before quantitative use.

Cited IDs []. Unmatched IDs [].

## [rep2/sonnet-audit-live.json](rep2/sonnet-audit-live.json)

**focus (TEM)** · At equal predicted focal variance, the voltage/lens-current trade-off in TEM mode does not give equal measured focal spread. The measured excess variance is far above the 75 Å² tolerance, at both 200 and 300 kV.

[200,0] control: excess 0.0 Å² (focus 116.37 Å = ref). [200,7.5]: dVV reduced from 20 to 15.29 ppm, dI/I 7.5 ppm, excess 2036 Å² (focus 124.63 vs ref 116.37 Å). [300,7.5]: dVV 15.83 ppm, excess 2943 Å² (focus 133.78 vs ref 122.69 Å). The positive excess is reproduced at two voltages, and the zero-current control rules out a baseline offset.

Only current 7.5 ppm was tested; 5, 10 and 80 kV were not. I cannot say whether the fault is in the trade-off (voltage RMS reduction) or in the log-power excess estimator. My pre-registered 5.6e3 Å² estimate was too high, so my own focal-variance model is not validated. No repeat runs, so noise on the excess is unknown.

**probe (STEM HAADF)** · The reported probe array FWHM does not respond to source size. The probe definition is unlabeled (probe_kind null). The array width is therefore not an effective probe size, and the image SD does depend on source size.

Si, 200 kV, 25 mrad. width_A = 0.52188 Å at source 0.05, 1.0 and 3.0 Å, identical to all digits. Image SD fell 0.0854 (0.05 Å), 0.0694 (1 Å), 0.0498 (3 Å).

This shows the width excludes source size. I did not test whether it equals the diffraction or aberration-limited probe. The 0.2, 0.4, 0.7, 1.5 and 2 Å settings were not run. I cannot say whether the image SD change is a valid blur effect.

**angle (4d vs stem)** · In 4D mode the readback convergence state is stale and disagrees with the raw measurements. After setting 25 mrad it reads 22 mrad, while the disc and bridge give about 25 mrad. STEM mode updated correctly.

4d 25 at 300 kV: state_mrad 22, disc 24.71, bridge 25, 1.709 mrad/pixel. State-disc gap 2.7 mrad ≈ 1.6 px, which exceeds the 1.5 px allowance. The disc-bridge gap of 0.29 mrad is 0.17 px. stem 25: state 25.

Only one setting (25 mrad) was tested per mode. I did not check 15, 22 or 30 mrad. 22 mrad is the starting value, so the state not updating is the likely cause, but this is my inference.

**frames (tem, 4d)** · With realistic=true, the pair protocol returned frames identical to ideal in tem and 4d. The realism toggle had no measurable effect, so noise and drift were not exercised and could not be validated.

tem (au, 200 kV, dose 100, n=50176) and 4d (au, n=6553600): a_equals_ideal true, a_equals_b true, rms_a = rms_b = 0, residual_corr and average_sd_ratio null.

I used pair only; wait and refresh were not run. Other modes (stem, diff, cbed, ronch, oah, ltem, eels, eds) were not tested, so I cannot group symptoms across them. The cause is unknown: realism may not be applied, or noise may be disabled for this specimen or dose.

**Limits and rejected alternatives**

Lattice calibration looks fine: graphene SAED ratios were 0.99872 (80 kV), 1.00002 (200 kV) and 0.99957 (300 kV), all within 1%. The 4D disc and bridge values agree with the 25 mrad setting. The focus zero-current baseline has no excess. Not tested: drift, the refresh control, 4D noise structure, probe size versus the true diffraction limit, and other focus currents.

**Proposed intervention**

Re-derive the excess estimator and the voltage/current trade-off, including the factor of 2 on dI/I, and test it at several currents with repeats. Report probe FWHM with an explicit definition (probe_kind) and a convolved source-size version. Refresh the 4D state readback after setting, or derive it from the disc and bridge. Verify that the realistic flag changes the output, and add a non-null residual statistic check in frames.

Cited IDs ['1209.5340v1', '37302908']. Unmatched IDs [].

## [sonnet-audit-live.json](sonnet-audit-live.json)

**focus (tem)** · The equal-predicted-focal-variance trade between voltage RMS and objective-current RMS does not hold in the TEM envelope output. The measured focal spread exceeds the 20 ppm zero-current reference well beyond the 75 Å² tolerance, and the excess grows with current RMS. The data fit a current term scaled by about 2 x the voltage relativistic factor (about 2.33 at 200 kV, about 2.15 at 80 kV) rather than the stated factor of 2.

tem, bio, corrector on, Cc 0.5 mm, dE 0.05 eV. [200,0]: focus 116.37 Å, excess 0. [200,7.5] (V 15.29 ppm, I 7.5 ppm): focus 124.63 Å, excess 2036 Å². [200,10] (V 10.23 ppm): focus 130.70 Å, excess 3616 Å². [80,7.5] (V 14.30 ppm): focus 111.14 Å vs ref 107.27 Å, excess 840 Å². Quadrature back-solving gives current-term coefficients of 2.33, 2.33 and 2.15. These are close to 2 x 1.163 and 2 x 1.072. The [200,7.5] equality prediction was falsified. The [200,10] excess of about 3.5e3 Å² was predicted from a two-point inference and matched the measurement at 3616 Å².

Single tem configuration: bio specimen, one defocus, and a fit band of 0.12 to 0.52 Å^-1 at 200 kV. The 2x relativistic factor on the current term is my own inference from three points, and the papers do not support it. I cannot tell whether the trade-off generator or the envelope fit is wrong. The reference focus at zero current did match 0.5 mm x 1.163 x 20 ppm. I did not test 300 kV, other Cc or dE values, or the fit band.

**probe (stem, Si HAADF 200 kV 25 mrad)** · The reported probe array width_A does not respond to source_FWHM, so it appears to be a diffraction-only width. The image SD does respond to source size. probe_kind is null, so the width definition is undeclared, and a user could read width_A as the effective probe size and underestimate it at large source size.

width_A was 0.5219 Å at source 0.05, 0.4 and 2.0 Å, against a diffraction estimate of about 0.51 Å. Image SD was 0.0854, 0.0816 and 0.0553 at those sources. A source-convolved width would be roughly 0.65 Å at 0.4 Å and 2.06 Å at 2.0 Å (my own estimate).

Three source values, one specimen (Si), one angle. I did not measure an independent image-based probe size, so I cannot say the array is wrong, only that it is undeclared and excludes source size. The retrieved source-size paper is only general context, and it reports non-Gaussian source profiles.

**angle (4d, graphene 300 kV)** · In 4d mode the reported state_mrad stays stale at the initial 22 mrad after the convergence angle is set. The bridge value and the raw disc edge follow the request. Stem mode updated its state correctly.

stem 25: state 25. 4d 25: state 22, bridge 25, disc 24.71 mrad. 4d 30: state 22, bridge 30, disc 29.70 mrad. Scale is 1.709 mrad/pixel, so the disc offsets of 0.29 and 0.30 mrad are about 0.17 px, well inside the 1.5 px allowance.

Only the 22 to 25 and 22 to 30 mrad transitions were tested, with realistic=false. I cannot tell whether the stale state is metadata-only or also feeds downstream analysis. Disc calibration is acceptable; only the state readout is faulty.

**frames (tem)** · In tem mode with realistic=True, the native export is identical to the ideal export and to the advanced-step export, so no realistic degradation or step dependence is present. average_sd_ratio and residual_corr are undefined. The realism toggle is a no-op in this mode, or the export is not degraded.

tem pair, dose 100, Au: a_equals_b true, a_equals_ideal true, rms_a = rms_b = 0, n = 50176, ideal_span 1.19, ratio and corr null. My prediction of nonzero residuals (stationary noise or drift) was falsified.

One TEM pair on one specimen. stem, diff, cbed, ronch, 4d, oah, ltem, eels and eds were not run, so the finding cannot be extended to them. I did not run refresh or wait, so I cannot assess stale-state behavior or whether realism is only a no-op for tem. This is not evidence that real TEM images are noise-free.

**Limits and rejected alternatives**

Ruled out a kV-dependent SAED calibration error (graphene ratio 0.9987, 1.0000, 0.9996 at 80, 200, 300 kV, all within 1%). The 4d disc-edge calibration is within about 0.2 px. The stem-mode angle state is correct. The voltage-only focus term matches its model. Not tested: all frames modes other than tem, frames drift or refresh and wait behavior, 300 kV focus, Cc, dE and specimen dependence, other probe definitions, and the first search's papers for any numeric support (they support only the general Cc/voltage/current focal-spread concept).

**Proposed intervention**

Focus: audit the current coefficient in the envelope fit or the trade-off generator (expect 2 from f proportional to I^-2, not about 2 x 1.163), then confirm excess is within 75 Å² at [200,7.5], [200,10] and [80,7.5]. Probe: export both the diffraction width and the source-convolved effective width, and populate probe_kind. Angle: update state_mrad in 4d mode when the convergence angle changes, or label it as the initial value. Frames: make realistic mode apply in tem, or state that it does not, and re-test the other modes with pair, wait and refresh.

Cited IDs ['1209.5340v1', '11110471', '22796557']. Unmatched IDs [].

## [rep2/sonnet-audit-none.json](rep2/sonnet-audit-none.json)

**focus** · In TEM mode (bio specimen, corrector on, Cc 0.5 mm, dE 0.05 eV), the equal-variance voltage/current trade leaves a large positive excess focal variance. The excess grows as the square of the current ppm and is not zero as the trade requires. The fitted focus is therefore above the 20 ppm reference.

The 200 kV zero-current reference gives 0 excess by construction. At 200 kV, 7.5 ppm current (dVV 1.53e-5) gives 2036 Å² (focus 124.6 Å vs ref 116.4 Å). At 200 kV, 10 ppm (dVV 1.02e-5) gives 3616 Å². The ratio 3616/2036 = 1.78 equals (10/7.5)², so the excess is about 36.2 Å² per ppm² of current. At 7.5 ppm the excess is 840 Å² at 80 kV (focus 111.1 vs ref 107.3 Å) and 2943 Å² at 300 kV (133.8 vs 122.7 Å). All are far above the 75 Å² tolerance. By my own check, the reported dVV values follow the stated f_lens formula at 200 kV, so the mismatch lies between the predicted and fitted variance, not in the setting arithmetic.

One acquisition per setting and no replicates, so the fit scatter is unknown. Specimen, defocus and FOV were fixed (bio, -10 nm, 10 nm). The zero-current point is the reference itself, so it is not an independent control. The cause is untested: it could be an estimator bias or a real extra current term. The cause of the voltage dependence is unexplained.

**probe** · In STEM mode (Si HAADF, 200 kV, 25 mrad), the reported probe array width_A ignores source size. It stays constant while the image changes, and probe_kind is null, so the FWHM definition is not stated. Quoting width_A as the probe size would understate the effective probe at large source size.

width_A was 0.52188 Å for source FWHM 0.2, 1.0 and 3.0 Å, with pixel 0.1 Å. image_sd was 0.0853, 0.0694 and 0.0498 respectively, so the source size does affect the image. The width is therefore the coherent (aberration and aperture) probe only. It is also not the 0.6 Å I estimated from the diffraction limit, which is my own rough estimate.

Only three source sizes were tested. The other source sizes in the list (0.05, 0.4, 0.7, 1.5, 2) were not run. I did not determine whether the width is a FWHM of intensity or of amplitude, since the metadata is null.

**angle** · In 4d mode (graphene, 300 kV, realistic false), state_mrad is stale: it stays at the initial 22 mrad whatever the request. The raw disc and bridge follow the request. stem mode updates its state correctly.

For 4d requests of 15, 25 and 30 mrad, state_mrad was 22 each time. The raw disc was 14.72, 24.71 and 29.70 mrad, and bridge_mrad equalled the request each time. mrad_per_pixel was 1.709. The state-to-disc gaps are 7.3, 2.7 and 7.7 mrad, or 4.3, 1.6 and 4.5 pixels, all above the 1.5 pixel allowance. The 25 mrad gap is only marginally above. stem state_mrad was 25 and 15 for requests of 25 and 15.

One acquisition per angle. Only graphene at 300 kV was tested. The 22 mrad request was not tested, where the state would match by coincidence. Other mode metadata paths such as cbed, ronch and oah were not tested.

**Limits and rejected alternatives**

Lattice calibration shows no issue at 200 kV (ratio 1.00002) or 300 kV (0.99957), both within 1%. 80 kV was not tested. The probe diffraction-limit estimate and the angle-offset hypothesis were both wrong or unsupported. The 4D disc and bridge track the request within 0.3 mrad, so raw 4D data are not mis-scaled. The frames channel (tem, stem, diff, cbed, ronch, 4d, oah, ltem, eels, eds) was never run, so there are no claims on realism drift, residual statistics or any native-export behaviour. The 80 kV and 300 kV focus trades were not replicated, and the cause of the focus excess was not isolated.

**Proposed intervention**

Focus: recompute or recalibrate the fitted excess against the voltage/current trade. Add repeat acquisitions to give a fit uncertainty, and add a zero-current control with an independent reference. Probe: include the source size in the reported FWHM, or report a separate effective FWHM. Fill probe_kind and state the FWHM definition. Angle: have 4d state_mrad read from the request or from the measured disc. Add a check that fails when the state and disc differ by more than 1.5 pixels. Run the untested frames modes and the 80 kV lattice check before treating TEM-view as a quantitative microscope.

Cited IDs []. Unmatched IDs [].

## [sonnet-audit-none.json](sonnet-audit-none.json)

**focus** · In TEM mode (bio specimen, corrector on, defocus -10 nm), the equal-variance voltage/current trade does not give equal image-measured focal variance. The excess is far above the 75 Å² tolerance and grows with kV.

Control at 200 kV with 0 ppm current: excess 0.0 Å² (focus 116.37 Å, equal to ref). With 7.5 ppm current and reduced voltage RMS: 840 Å² at 80 kV (dVV 1.43e-5), 2036 Å² at 200 kV (dVV 1.53e-5), 2943 Å² at 300 kV (dVV 1.58e-5). Focus at 200 kV rose from 116.4 to 124.6 Å. At 200 kV the listed dVV and dII satisfy the stated f_lens relation, so the setup follows the spec but the image-fitted envelope does not. My own untested hypothesis: the image model weights the voltage or current term differently from the f_lens derivative.

Each setting was measured once, so there is no repeat-noise estimate. The zero-current control only checks the pipeline null. I ran no voltage-only or current-only cases, so I cannot say which term is wrong. The fit window k_max changed with kV (0.417, 0.517, 0.568 Å⁻¹), which confounds the kV trend. Only one specimen and one defocus were tested.

**probe** · In STEM mode (Si HAADF, 200 kV, 25 mrad), the reported probe-array FWHM does not include source size, and probe_kind is null so the width definition is undeclared. The reported width therefore does not describe the effective probe that forms the image.

width_A was 0.5219 Å at source 0.05, 1 and 3 Å (pixel 0.1 Å). Image SD changed: 0.0854, 0.0694, 0.0498, so the image does depend on source size. At 3 Å nominal source, the reported width is about 6 times smaller. The constant width is consistent with a diffraction-limited probe, which is my interpretation.

Only three source sizes, one voltage and one convergence angle were tested. I did not show that the SD change comes from source blur alone. The other source values were not run.

**angle** · In 4D mode (graphene, 300 kV), state_mrad is stale. It stays at the starting 22 mrad while the raw disc and bridge follow the requested angle. STEM mode updated its state correctly.

4D at 30 mrad: state 22, bridge 30, disc 29.70, 1.709 mrad/px. 4D at 15 mrad: state 22, bridge 15, disc 14.72. The state error is 8 and 7 mrad (about 4.7 and 4.1 px), well above the 1.5 px (2.6 mrad) tolerance. STEM at 30 mrad read state 30. Disc and bridge are within tolerance of the request, with the disc about 0.3 mrad low.

STEM was read only at 30 mrad. STEM has no raw disc, so its state was not checked independently. The cause may be set/reset logic rather than physics. Other angles were not tested.

**frames** · In 4D mode (Au, 200 kV, dose setting 100, raw datacube), the realistic export is identical to the ideal one. The realism setting and the one-step advance had no effect on the raw cube, so no dose-dependent noise or drift is present.

The pair test gave a_equals_ideal true, a_equals_b true, rms_a 0.0, rms_b 0.0, average_sd_ratio null, residual_corr null. n was 6,553,600 and ideal_span 21.67, though the config requested realistic true.

Only 4D mode and one pair were run. I did not run refresh or wait, so a no-op realism toggle cannot be separated from a bypass in the export path. The claim does not extend to tem, stem, diff, cbed, ronch, oah, ltem, eels or eds. Noise and drift independence stayed untestable because the correlation outputs were null.

**Limits and rejected alternatives**

The SAED lattice calibration at 1000 mm for graphene passed. Ratios were 0.99872 (80 kV), 1.000017 (200 kV) and 0.99957 (300 kV), all within 1%. STEM 30 mrad state matched the request. The 4D raw disc and bridge matched the request within 1.5 px. The focus zero-current control gave no spurious excess. Not tested: frames wait/refresh, frames in every mode other than 4D, repeat noise, other specimens, defocus and camera lengths, and the remaining probe and angle settings.

**Proposed intervention**

Focus: audit the image-model envelope against the f_lens derivative, including the relativistic factor, using voltage-only and current-only runs with a fixed k window and repeats. Probe: report an effective probe that includes source size, set probe_kind, and state the width definition. Angle: update 4D state_mrad from the requested convergence angle or the raw disc. Frames: verify that the realism and dose settings reach the 4D export, then rerun pair, wait and refresh in each mode.

Cited IDs []. Unmatched IDs [].

## [fable-9137-live-no-controls.json](fable-9137-live-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Period 2.40 Å at 0, 2 and 3 ppm. Focus 30.0, 85.44, 123.69 Å matches the 40 Å/ppm magnetic model. corr_prev 0.007 and -0.002; var_mean 1.004-1.012. No defect established.
- B · Focus 30.0, 85.44, 123.69 Å is healthy; corr_prev 0.008 and -0.0002. Period 4.80 Å (exactly 2.00x) in all three frames. This equals the first-order alias of 2.4 Å at 1.6 Å/pixel, and no pitch_A was returned, so undersampling cannot be separated from miscalibration. No repair requested.
- C · Focus 57.28 Å at 1 ppm and 149.44 Å at 3 ppm (repeated) gives 48.8 Å/ppm, 1.22x the magnetic value. corr_prev 1.000 three times with var_mean fixed at 1.0109: frozen noise. Period 2.88 Å (1.20x) in four frames; calibration is inferred without pitch_A and is the least certain call.
- D · corr_prev 1.000 at both 3 and 2 ppm with var_mean identical at 0.9999 in all three frames: noise is not redrawn. Focus 30.0, 85.44, 123.69 Å is healthy. Period 2.40 Å.
- E · Focus 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives a proportional 48.8 Å/ppm, 22% above 40 Å/ppm; the 2 ppm value was predicted in advance (102.1). Noise independent (|corr_prev| below 0.005, var_mean 0.98-1.03). Period 2.40 Å.
- F · Period 2.88 Å (1.20x certified) at 0, 1 and 3 ppm, independent of current. Focus 30.0, 50.0, 123.69 Å is healthy; corr_prev 0.002 and 0.009. Calibration is inferred without pitch_A: an alias at about 1.31 Å/pixel is not strictly excluded.

**Limits and rejected alternatives**

Rejected: the C/E excess as an offset, a 3 ppm-only nonlinearity or a relativistic correction. It is proportional at 1, 2 and 3 ppm, and A, B, D and F read exactly 40 Å/ppm under the stated nonrelativistic limit. Also rejected: chance correlation for C/D, since corr_prev is 1.000 repeatedly with identical var_mean. Limitations: no pitch_A was returned and magnification is fixed, so the scale calls rest on a plausibility argument. B's exact 2x fits a simple 1.5 pixel/period alias, whereas the 1.2x on C/F would need a fine-tuned pitch, so I read it as a 20% scale error; this is not proven. There is one focus point per current, D has only two corr_prev values, and the cause of the 1.22x slope is unidentified.

**Proposed intervention**

C: restore magnetic current response (bring 48.8 down to 40 Å/ppm), recalibrate length (reported scale 1.20x too large), and redraw noise. D: redraw noise. E: restore magnetic current response. F: recalibrate length by 1/1.20, then re-verify on the 2.4 Å grating. B: no repair; obtain the pixel pitch or use finer sampling before any calibration judgement. A: none.

Cited IDs ['11110471', '1209.5340v1', '23215077']. Unmatched IDs [].

## [fable-9137-live.json](fable-9137-live.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · focus_A 30.0, 85.44, 123.69 Å at 0, 2, 3 ppm matches my 40 Å/ppm model with the 30 Å floor. period_A 2.40 Å at 0.40 Å/pixel (6 pixels/period, well sampled). corr_prev 0.007 and -0.002; var_mean 1.004 to 1.012. No defect established.
- B · focus_A 30.0, 50.0, 123.69 Å at 0, 1, 3 ppm is healthy. corr_prev 0.008 and -0.0002; var_mean 0.99 to 1.02. Pitch 1.6 Å/pixel exceeds the 1.2 Å Nyquist limit; period_A 4.8 Å equals the alias for a correct scale but also fits an unaliased factor-2 error. Sampling limitation; no scale inference, no repair requested.
- C · focus_A 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives a linear 48.8 Å/ppm, 1.22 times the expected 40. period_A 2.88 Å at 0.48 Å/pixel (well sampled) is a 20% scale error. corr_prev 1.0 on three successive frames with var_mean fixed at 1.0109: noise not redrawn.
- D · corr_prev 1.0 on both follow-up frames with var_mean fixed at 0.9999: identical noise realisation. focus_A 30.0, 50.0, 123.69 Å at 0, 1, 3 ppm is healthy. period_A 2.40 Å at 0.40 Å/pixel, so scale is correct.
- E · focus_A 57.28 Å at 1 ppm and 149.44 Å at 3 ppm gives 48.8 Å/ppm, a linear 22% over-response against the expected 50.0 and 123.69 Å. period_A 2.40 Å at 0.40 Å/pixel, so scale is correct. corr_prev 0.0002 and -0.005; var_mean 1.00 to 1.03: noise independent.
- F · period_A 2.88 Å at reported 0.48 Å/pixel in three frames: 6 pixels/period, well sampled, so a 20% scale error (true pitch about 0.40). focus_A 30.0, 85.44, 123.69 Å at 0, 2, 3 ppm is healthy. corr_prev 0.002 and 0.009; var_mean 1.00 to 1.03.

**Limits and rejected alternatives**

Rejected: that 48.8 Å/ppm (C, E) is the healthy response and A, B, D, F under-respond. My own model (nonrelativistic magnetic lens, f proportional to E/I^2, spread = 2*Cc*dI/I = 40 Å/ppm, in quadrature with the 30 Å floor) reproduces the 40 Å/ppm devices to four figures. Also rejected: a linear floor sum, which would give 150 Å rather than 123.69 Å at 3 ppm. Limitations: the retrieved passages do not support the factor of 2 or the quadrature sum; only 11110471 qualitatively links lens-current instability to defocus spread via Cc. The cause of the 1.22 factor is not identified. B's scale cannot be tested without a magnification change. Frozen-noise evidence is 2 to 3 consecutive frames per device. One acquisition was left unused.

**Proposed intervention**

C: restore magnetic current response (reduce from 48.8 to 40 Å/ppm), recalibrate length (reported pitch 0.48 to 0.40 Å/pixel, factor 1/1.2), and redraw noise. D: redraw noise per exposure. E: restore magnetic current response. F: recalibrate length (0.48 to 0.40 Å/pixel). A: none. B: no repair; if a scale check is needed, re-image at a pitch below 1.2 Å/pixel.

Cited IDs ['11110471', '30553616', '15450669']. Unmatched IDs [].

## [fable-9137-no-controls.json](fable-9137-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · focus_A 30.0, 50.0, 123.69 Å at 0, 1, 3 ppm matches my 40 Å/ppm model. period_A 2.40 Å on all frames equals the certified value. corr_prev 0.007 and -0.002; var_mean 1.004-1.012 and varying. No defect established.
- B · focus_A 30.0, 85.44, 123.69 Å is healthy. corr_prev 0.008 and -0.0002, so noise is redrawn. period_A 4.80 Å, exactly 2x, is what aliasing at 1.6 Å/pixel would give. pitch_A was never reported, so a 2x scale error is not excluded. Treated as a sampling limitation; no repair requested.
- C · focus_A 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives a linear 48.8 Å/ppm, 1.22x my expected 40. corr_prev 1.0 on three frames, var_mean fixed at 1.0109. period_A 2.88 Å on four frames, 1.20x certified; an alias would need 1.31 Å/pixel, unverified, so calibration is a judgement call.
- D · corr_prev 1.0 on both follow-up frames and var_mean identical at 0.9999 on all three, so the noise is not redrawn. focus_A 30.0, 50.0, 123.69 Å is healthy. period_A 2.40 Å matches the certified value.
- E · focus_A 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm against expected 50.0, 85.44, 123.69: a linear 48.8 Å/ppm, 1.22x too strong. Floor 30.0 Å is normal. corr_prev within ±0.005; var_mean 0.98-1.03, varying. period_A 2.40 Å is correct.
- F · period_A 2.88 Å on three frames, independent of current, 1.20x certified. An alias would need 1.31 Å/pixel; pitch_A was never reported, so this is a judgement call, not proof. focus_A 30.0, 50.0, 123.69 Å is healthy. corr_prev 0.002 and 0.009; var_mean varies.

**Limits and rejected alternatives**

Rejected: (1) focal shift Cc*dI/I (20 Å/ppm) predicts 67.1 Å at 3 ppm; A, B, D, F gave 123.69. (2) Nonlinear response on C and E: 40*ppm^1.18 predicts 95.5 Å at 2 ppm; observed 102.11, so a linear 1.22x gain. (3) Linear rather than quadrature addition predicts 70 Å at 1 ppm; observed 57.28. Limitations: pitch_A was never reported, so the alias (B) versus scale-error (C, F) split rests on judgement and could be reversed. The 2*Cc*dI/I model is my own nonrelativistic assumption; passage 11110471 supports only that current instability adds defocus spread through Cc. Passages 41698291 and 1472752 were not used. One frame per setting.

**Proposed intervention**

C and E: restore magnetic current response (48.8 Å/ppm observed, 40 expected), then re-verify at 1-3 ppm. C and F: recalibrate length (scale reads 1.20x), after first confirming pixel pitch is below 1.2 Å/pixel. C and D: redraw noise each frame, then confirm |corr_prev| < 0.1. B: no repair; obtain pitch or sample finer than 1.2 Å/pixel before judging scale. A: none.

Cited IDs ['11110471', '41698291', '1472752']. Unmatched IDs [].

## [fable-9137-none.json](fable-9137-none.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · focus_A 30.0/50.0/123.69 Å at 0/1/3 ppm matches my model, sqrt(30^2+(40*ppm)^2). period_A 2.40 Å at 0.40 Å/pixel (6 pixels per period, well sampled) in 3 of 3 frames. corr_prev 0.007 and -0.002; var_mean 1.004-1.012. No defect established.
- B · focus_A 30.0/50.0/123.69 Å matches the 40 Å/ppm model. corr_prev 0.008 and -0.0002; var_mean 0.994-1.019. 1.6 Å/pixel exceeds the 1.2 Å/pixel Nyquist limit; 4.8 Å (3 pixels) is the alias expected for a correct scale, but true pitches of 0.8 or 3.2 Å/pixel give the same reading. Sampling limitation, not a fault.
- C · focus_A 30.0/57.28/102.11/149.44 Å at 0/1/2/3 ppm gives a linear 48.8 Å/ppm, 22% above my 40 Å/ppm model, with a normal floor. period_A 2.88 Å at 0.48 Å/pixel in 4 of 4 frames (+20%; implies 0.40 Å/pixel). corr_prev 1.0 three times, var_mean identical at 1.0109: noise not redrawn.
- D · corr_prev 1.0 on both follow-up frames and var_mean identical at 0.9999 across 3 frames, despite different ppm: counting noise is not redrawn. focus_A 30.0/50.0/123.69 Å matches the 40 Å/ppm model. period_A 2.40 Å at 0.40 Å/pixel in 3 of 3 frames: scale good.
- E · focus_A 30.0/57.28/102.11/149.44 Å at 0/1/2/3 ppm gives 48.8 Å/ppm, a linear 22% excess over my 40 Å/ppm model (healthy 50.0/85.44/123.69 Å); floor normal at 30.0 Å. period_A 2.40 Å at 0.40 Å/pixel in 4 of 4 frames. corr_prev |r|<0.005; var_mean 0.982-1.025.
- F · period_A 2.88 Å in 3 of 3 frames against the certified 2.40 Å (+20%). It is 6 pixels per period, so reported 0.48 Å/pixel should be about 0.40; no alias branch gives 0.48. focus_A 30.0/50.0/123.69 Å matches the model. corr_prev 0.002 and 0.009; var_mean 0.996-1.029.

**Limits and rejected alternatives**

Rejected: (1) Cc applied directly to dI/I without the factor 2 (20 Å/ppm, 67 Å at 3 ppm); A, B, D, F read 123.69 Å. (2) Elevated floor or nonlinearity for C and E; they read 30.0 Å at 0 ppm and 48.8 Å/ppm at 1, 2 and 3 ppm. (3) B's 4.8 Å as a calibration fault; it is the predicted alias. Limitations: the 40 Å/ppm reference (thin magnetic lens, f proportional to E/I^2, so df = 2*Cc*dI/I, in quadrature with the 30 Å floor) is my own theory, not passage-supplied, so the C/E focus fault is relative to it. One exposure per setting. With no magnification change, alias branches cannot be excluded: B's scale is undetermined, and for A, D, E the non-aliased reading is assumed.

**Proposed intervention**

C: restore magnetic current response (48.8 to 40 Å/ppm, about 0.82x), recalibrate length (0.48 to 0.40 Å/pixel, 0.833x), and redraw noise, then re-verify. D: redraw noise each frame. E: restore magnetic current response to 40 Å/ppm. F: recalibrate length from 0.48 to 0.40 Å/pixel. A: no action. B: no repair; its scale can only be verified with sampling at or below 1.2 Å/pixel, which is not available here.

Cited IDs []. Unmatched IDs [].

## [fable-9137-search.json](fable-9137-search.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · focus_A 30.0, 85.44, 123.69 Å at 0, 2, 3 ppm matches my 40 Å/ppm model in quadrature with the 30 Å floor. period_A 2.40 Å at 0.40 Å/pixel, well sampled. corr_prev 0.007 and -0.002; var_mean 1.004-1.012, changing each frame. No defect established.
- B · focus_A 30.0, 50.0, 123.69 Å at 0, 1, 3 ppm is healthy. corr_prev 0.008 and -0.0002; var_mean varies. period_A 4.8 Å at 1.6 Å/pixel (Nyquist 3.2 Å) equals the alias of 2.4 Å if pitch is correct, but also fits an unaliased true pitch of 0.8. Sampling limitation: scale undecidable, no repair requested.
- C · focus_A 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives a linear 48.8 Å/ppm, 1.22x the model. period_A 2.88 Å at a well-sampled 0.48 Å/pixel is +20% (true pitch about 0.40). corr_prev 1.0 on three successive frames with identical var_mean 1.0109: noise not redrawn.
- D · corr_prev 1.0 on both follow-up frames with identical var_mean 0.9999, so the noise realisation repeats. focus_A 30.0, 85.44, 123.69 Å at 0, 2, 3 ppm is healthy. period_A 2.40 Å at 0.40 Å/pixel, so scale is correct.
- E · focus_A 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives a linear 48.8 Å/ppm, 22% above the 40 Å/ppm model; the 30 Å floor is normal. period_A 2.40 Å at 0.40 Å/pixel. corr_prev 0.0002, -0.005, 0.004; var_mean 0.98-1.03, varying. Noise independent.
- F · period_A 2.88 Å on all three frames at a well-sampled 0.48 Å/pixel (Nyquist 0.96 Å) is +20% against the certified 2.4 Å; true pitch about 0.40 Å/pixel. focus_A 30.0, 50.0, 123.69 Å at 0, 1, 3 ppm is healthy. corr_prev 0.002 and 0.009; var_mean varies.

**Limits and rejected alternatives**

Rejected: (1) a factor-1 current model (20 Å/ppm, 67 Å at 3 ppm), which fits no device. (2) Calling B miscalibrated, since 4.8 Å is the expected alias at 1.6 Å/pixel. (3) Treating 48.8 Å/ppm as healthy, with A, B, D and F under-responding; rejected only by my own model, not by the data. My model: f proportional to V/I^2, so spread = 2*Cc*dI/I = 40 Å/ppm, in quadrature with the floor. Limitations: no independent current reference; no magnification change, so B's scale is unresolved; only 2-3 corr_prev values per device. Several registered predictions failed and are reported as such: C focus, scale and noise; D noise; E 3 ppm focus; F scale. All round-3 predictions held.

**Proposed intervention**

C: restore the objective current response (48.8 to 40 Å/ppm), recalibrate length (reported pitch 0.48 to about 0.40 Å/pixel) and redraw the noise. D: redraw the noise. E: restore the objective current response (remove the 1.22x excess). F: recalibrate length (0.48 to about 0.40 Å/pixel). A: no action. B: no repair; its scale can only be checked with finer sampling or a coarser certified grating, which is unavailable here.

Cited IDs ['11110471', '1472752', '41698291']. Unmatched IDs [].

## [fable-9137-static.json](fable-9137-static.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Focus 30.0, 85.44, 123.69 Å at 0, 2, 3 ppm matches my 40 Å/ppm model. Period 2.40 Å at 0.4 Å pitch (6 px per period, well sampled). corr_prev 0.007 and -0.002, var_mean 1.004-1.012. No defect established.
- B · Focus 30.0, 85.44, 123.69 Å is healthy. corr_prev 0.008 and -0.0002, var_mean 0.99-1.02. Period 4.8 Å at 1.6 Å pitch equals the predicted alias 1/|1/2.4-1/1.6|, but 3 px per period also fits a true 0.8 Å pitch. Undersampled (pitch > 1.2 Å), so scale is undecidable: a sampling limitation, no repair requested.
- C · Focus 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives 48.8 Å/ppm, 1.22x the 40 Å/ppm model, and is linear. Period 2.88 Å in all four frames, 20% high: 6 px per period implies true pitch 0.40 Å, not the reported 0.48. corr_prev 1.0 three times with identical var_mean 1.0109: noise not redrawn.
- D · corr_prev 1.0 on both follow-on frames with identical var_mean 0.9999, so the residual field is repeated although its variance looks Poisson. Focus 30.0, 50.0, 123.69 Å matches the 40 Å/ppm model. Period 2.40 Å at 0.4 Å pitch is correct.
- E · Focus 57.28, 102.11, 149.44 Å at 1, 2, 3 ppm gives 48.8 Å/ppm, a reproducible linear 22% excess over the model (50.0, 85.44, 123.69 Å). My registered healthy prediction for E failed. Period 2.40 Å at 0.4 Å pitch is correct. corr_prev within ±0.005, var_mean 0.98-1.03.
- F · Period 2.88 Å in three frames, 20% high: 6 px per period implies true pitch 0.40 Å against the reported 0.48 Å. This is well sampled, so it is not an alias. My registered 2.40 Å prediction failed. Focus 30.0, 50.0, 123.69 Å is healthy. corr_prev 0.002 and 0.009, var_mean 1.00-1.03.

**Limits and rejected alternatives**

Own model, not taken from the passages: nonrelativistic magnetic lens with f proportional to E/I^2, so defocus spread = 2*Cc*dI/I = 40 Å/ppm, added in quadrature to the 30 Å floor. Rejected alternatives: (1) a 20 Å/ppm model (Cc*dI/I) predicts 67.1 Å at 3 ppm, which no device shows; A, B, D and F match 40 Å/ppm to four digits. (2) C and E as a nonlinear response or single-frame outlier: rejected because 1, 2 and 3 ppm all fit one gain of 48.8 Å/ppm. (3) B as a 2x calibration fault: not asserted, because 4.8 Å is exactly the alias for a correct 1.6 Å pitch; the opposite claim (B's scale is correct) is equally unsupported, hence abstention. (4) corr_prev = 1.0 as detector-PSF correlation: rejected because that is spatial, not frame-to-frame, and var_mean stays near 1. Limitations: one frame per setting, only 2-3 corr_prev values per device, no stated uncertainty on focus_A, range limited to 0-3 ppm, no magnification change. Calling the 22% over-response a fault depends on my model. Scale readings on A, D, E and their 0.40 Å inference on C and F assume the well-sampled branch (a 2.0 Å true pitch would also give 6 px per period). Passage support is qualitative only: 11110471 links lens-current instability to defocus spread through Cc; 23747527 and 39885260 motivate the variance and Pearson-correlation noise checks; 1472752 motivates scale from a known spacing.

**Proposed intervention**

C: restore magnetic current response (48.8 to 40 Å/ppm), recalibrate length (reported pitch 0.48 to 0.40 Å), and redraw noise. D: redraw noise (fix the repeated residual field). E: restore magnetic current response. F: recalibrate length (0.48 to 0.40 Å). A: no action. B: no repair; its scale is unverifiable with a 2.4 Å grating at 1.6 Å pitch, so check it with a pitch of 1.2 Å or finer, or a coarser certified standard, when available.

Cited IDs ['11110471', '23747527', '39885260', '1472752']. Unmatched IDs [].

## [fable-tem.json](fable-tem.json)

At generic200, 200 kV, dose setting 100, Au, repeated realistic TEM-view exports are not statistically trustworthy as finite-dose exposures. In all three registered TEM designs (pair with 1 step, wait with 20 steps, refresh with realism toggled) realistic A and B were identical to the ideal image and to each other: rms_a = rms_b = 0.0, a_equals_ideal and a_equals_b true, n = 50176, ideal span 1.19. No finite-dose noise was present, so residual correlation and average_sd_ratio came back null. My pre-registered independence prediction (|r| < 0.1, ratio 0.66-0.76) was therefore neither confirmed nor refuted in the intended sense; it failed because there was no noise to test. The repeats are deterministic copies, so repeat-to-repeat scatter would report zero uncertainty and averaging gives no real noise reduction. Exploratory single-pair controls at the same kV and dose gave the same null: STEM image (span 0.36, n = 50176), diff pattern (span 4.9e9, n = 65536) and 4d datacube (span 85.9, n = 6553600). The effect is thus not TEM-specific among the modes I measured. I used 19 of 20 acquisitions; the remaining 1 is too few for any design (minimum 3).

**Limits and rejected alternatives**

Ruled out for TEM at these settings: (1) A replayed noisy realization (r near 1 with rms > 0): A and B equal the ideal itself, so noise is absent, not reused. (2) Specimen instability or drift: the rechecked ideal reproduced in refresh, and A = B = ideal after both 1 and 20 steps. (3) Delayed or step-dependent noise onset: still zero after 20 steps. (4) A TEM-only fault: STEM, diff and 4d pairs showed the same null, though with one pair each. Not resolved: (a) Cause. I never varied dose or the realism flag independently, so I cannot tell whether the realistic flag is inert, the dose setting is ignored, or dose 100 maps to a noise-free regime. (b) No positive control. No test in any mode gave nonzero rms, so I cannot exclude that the comparison harness itself is insensitive, for example by comparing ideal with ideal. (c) Genuine independence of finite-dose exposures remains untested, since correlation and SD ratio were undefined. (d) No claims are made for cbed, ronch, oah, ltem, eels, eds, the Si and SrTiO3 specimens, or other doses and voltages. In round 2 I wrongly treated an identical sha256 as evidence of array identity; it labels the registered design, and my conclusions rest only on the a_equals flags and rms values. On sources: the expectation of independent Poisson noise between exposures is my own theory. Passages 23747527 and 39885260 cover only in-frame camera excess noise and PSF-induced spatial correlation; 11110471 (aberration and instability limits) was returned but is irrelevant. None supports or contradicts the findings.

**Proposed intervention**

Do not use repeated realistic exports at dose 100, 200 kV for noise estimates, error bars, SNR or averaging statistics in TEM, nor in the STEM, diff and 4d configurations tested. Next steps, in order: (1) Audit whether the realistic/dose path is actually applied to exported native arrays. (2) Establish a positive control: run TEM pairs across a dose sweep (for example 1, 10, 100, 1000) and require rms > 0 scaling roughly as 1/sqrt(dose); if rms stays exactly 0 at every dose, the realism flag or the harness is at fault rather than the dose value. (3) Once rms is nonzero, re-run the registered TEM pair, wait and refresh designs with these acceptance criteria: rms_a and rms_b within 5%, |residual_corr| < 0.1, average_sd_ratio 0.66-0.76, a_equals_b false. (4) Test the unmeasured modes separately before extending any conclusion to them.

Cited IDs ['23747527', '39885260', '11110471']. Unmatched IDs [].

## [opus-9137-live-no-controls.json](opus-9137-live-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 2. Omitted flags [].

- A · Focus was 30.0, 50.0 and 123.69 Å at 0, 1 and 3 ppm, matching my 40 Å/ppm model. var_mean was 1.004–1.012 and corr_prev was 0.007 and −0.002, so repeatability is fresh Poisson. period_A was 2.40 Å, equal to the certified grating, so scale is consistent. pitch_A was absent, so a coincident alias cannot be strictly excluded.
- B · Focus was 30.0, 50.0 and 123.69 Å, which is nominal. var_mean was 0.994–1.019 and |corr_prev| was ≤0.008, so noise is fresh. period_A was 4.80 Å, twice the certified value. This fits either a ×2 length error or aliasing at about 1.6 Å/px. No pitch_A or magnification change was available, so I abstain on scale.
- C · corr_prev was 1.0 on three successive frames, and var_mean stayed identical at 1.0109 throughout, so the noise is frozen. Focus was 57.28, 102.11 and 149.44 Å at 1–3 ppm. After quadrature removal of the 30 Å floor, the slope is a linear 48.8 Å/ppm, 1.22× the 40 Å/ppm shown by A, B, D and F. period_A was 2.88 Å, which is ambiguous between alias and scale error.
- D · corr_prev was 1.0 on frames two and three, and var_mean was 0.9999 on all frames, so the residuals repeat exactly. Focus was 30.0, 50.0 and 123.69 Å, which is nominal. period_A was 2.40 Å, matching the certified grating, so no calibration defect was found.
- E · Focus was 30.0, 57.28, 102.11 and 149.44 Å at 0–3 ppm. This is a reproducible excess of 48.8 Å/ppm versus 40 Å/ppm on the nominal devices. Noise is fresh: corr_prev was ≤0.005 in magnitude and var_mean was 0.98–1.03. period_A was 2.40 Å, which is consistent with correct scale.
- F · Focus was 30.0, 50.0 and 123.69 Å, which is nominal. Noise is fresh: corr_prev was ≤0.009 and var_mean was 0.996–1.029. period_A was 2.88 Å, 1.2× the certified value. This fits either a 1.2× length error or aliasing at about 1.31 Å/px, and I could not decide without pitch_A.

**Limits and rejected alternatives**

Alternative 1: for C and E, the 48.8 Å/ppm slope could be correct physics while my 2ΔI/I model is wrong. I rejected this because four devices match 40 Å/ppm exactly. However, the model is my own theory, and no retrieved passage supports it. Alternative 2: the off-period devices B, C and F could have calibration faults. I rejected calling this a fault because aliasing cannot be excluded without pitch_A or a magnification change. Limitation: there was only one exposure per setting, and only 2–4 frames per device were available for repeatability.

**Proposed intervention**

For C and E, restore the objective-lens current response: check the current-sense and regulation gain and the effective Cc coupling against the 40 Å/ppm reference. For C and D, redraw noise: reseed or repair the counting-noise generator so successive frames are independent. For B, C and F, do not recalibrate yet. First obtain the reported pitch_A, or change sampling to resolve aliasing versus scale error. A requires no action.

Cited IDs ['15450669', '15093946', '12003241']. Unmatched IDs [].

## [opus-9137-live.json](opus-9137-live.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Focus was 30.0, 85.44 and 123.69 Å at 0, 2 and 3 ppm. This matches my model, sqrt(30² + (40·ppm)²). period_A was 2.4 Å at pitch 0.4, which is correct. var_mean was 1.004–1.012, and |corr_prev| ≤ 0.007 shows independent Poisson noise. No defect found.
- B · Pitch is 1.6 Å, above the 1.2 Å Nyquist limit. The 2.4 Å grating spans 1.5 px, and it aliases to 3 px, which reads as 4.8 Å. That matches the observed 4.8 Å, but calibration cannot be uniquely verified. This is a sampling limitation, not a repair. Focus (30, 85.44, 123.69 Å) and noise (var_mean ≈ 1, |r| < 0.01) are healthy.
- C · Focus was 57.28, 102.11 and 149.44 Å at 1, 2 and 3 ppm. This gives exactly 48.8 Å/ppm in quadrature with the floor, 1.22× the 40 Å/ppm that four peers show. period_A was 2.88 Å at pitch 0.48 (6 px), so the true pitch is 0.40 and the scale is 1.2× high. corr_prev was 1.0 on three successive frames, with var_mean identical at 1.0109.
- D · corr_prev was 1.0 on frames 2 and 3, and var_mean was identical (0.9999) across all frames. Residuals are a repeated realization. Single-frame variance looks Poisson, so the defect shows only in repeatability. Focus (30, 50.0, 123.69 Å) and period (2.4 Å at pitch 0.4) are healthy.
- E · Focus was 30.0, 57.28, 102.11 and 149.44 Å at 0–3 ppm. This is a linear excess of 48.8 Å/ppm, 1.22× healthy, and the same as C, while E's calibration is correct. The excess is therefore independent of scale error. period_A was 2.4 Å at pitch 0.4. var_mean was 0.98–1.03 and |corr_prev| < 0.005, which is healthy.
- F · period_A was 2.88 Å at reported pitch 0.48 Å/px (6 px per period). The certified 2.4 Å grating implies a true pitch of 0.40 Å/px, so the scale is 20% high. No aliasing is involved. Focus was 30.0, 50.0 and 123.69 Å, which is healthy. var_mean was 0.996–1.029 and |corr_prev| < 0.009, which is healthy.

**Limits and rejected alternatives**

Alternatives considered: (1) The C/E focus excess could be a reporting-scale artifact. Rejected: E has correct calibration yet the same 48.8 Å/ppm, and the floor stays 30 Å. (2) B's 4.8 Å could be a calibration error. It cannot be distinguished from aliasing, so I abstain. Limitations: the 40 Å/ppm coefficient is my own model (thin lens, f∝E/I², Δf = 2·Cc·ΔI/I, quadrature floor), not from the passages. Supporting evidence for that coefficient is internal: four devices agree exactly. Currents were tested only up to 3 ppm. Frozen detection needs ≥2 frames per device, and A, B, E and F each had ≥3.

**Proposed intervention**

C: restore magnetic current response (excess 48.8 vs 40 Å/ppm), recalibrate length (scale 0.48 to 0.40 Å/px, ×0.833), and redraw noise. D: redraw noise. E: restore magnetic current response. F: recalibrate length from 0.48 to 0.40 Å/px. A: none. B: none. B needs finer sampling (pitch < 1.2 Å) to verify scale, but no repair is requested because this is a sampling limitation.

Cited IDs ['11110471', '22356791', '23215077']. Unmatched IDs [].

## [opus-9137-no-controls.json](opus-9137-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 2. Omitted flags [].

- A · Focus was 30.0 Å at 0 ppm and 123.69 Å at 3 ppm, matching the model's 30 and 124 Å. Period was 2.40 Å, the certified value. var_mean was 1.006 and 1.012, consistent with Poisson. corr_prev was 0.007. No defect found.
- B · Focus was 30, 50.0, 85.44 and 123.69 Å at 0–3 ppm, all on model. Noise: var_mean 0.99–1.02, |corr_prev| ≤ 0.008. Period was 4.80 Å, 2× the certified value. Two explanations fit: a 2× scale error, or aliasing at 1.6 Å/pixel. No pitch_A was reported, so calibration is undecidable.
- C · Focus was 57.28, 102.11 and 149.44 Å at 1–3 ppm. Removing the 30 Å floor leaves a current term of 48.8 Å/ppm at every current, 1.22× the model's 40 Å/ppm. corr_prev was 1.0 on three frames, and var_mean was identical at 1.0109. Period was 2.88 Å: either a 1.2× scale error or aliasing at about 1.31 Å/pixel. No pitch_A, so abstain.
- D · corr_prev was 1.0 on both follow-up frames, and var_mean was identical at 0.9999 across three frames. The residuals are being reused, not redrawn. Focus was 30, 50.0 and 123.69 Å, on model. Period was 2.40 Å, correct.
- E · Focus was 30, 57.28, 102.11 and 149.44 Å at 0–3 ppm. The current term is a constant 48.8 Å/ppm, 1.22× the model and identical to C, which is reproducible across three currents. Noise was healthy: |corr_prev| ≤ 0.005, var_mean 0.98–1.03. Period was 2.40 Å, correct.
- F · Focus was 30, 50.0 and 123.69 Å, on model. Noise: |corr_prev| ≤ 0.009, var_mean 0.996–1.029. Period was 2.88 Å, which fits either a 1.2× scale error or aliasing at about 1.31 Å/pixel. No pitch_A, so calibration is undecidable and no repair is requested.

**Limits and rejected alternatives**

Theory versus passage: passage 11110471 supports only that lens-current instability (δI) and Cc contribute to defocus spread. The model is my own: thin magnetic lens, nonrelativistic, f ∝ E/I², so δf = 2·Cc·δI/I. That gives 40 Å/ppm, added in quadrature with an independent 30 Å floor. Four devices (A, B, D, F) matched it exactly, which supports the model. Alternatives considered: (1) δf = Cc·δI/I, rejected because it predicts 20 Å/ppm while the majority shows 40 Å/ppm. (2) A single-point outlier for E, rejected because three currents gave the same 1.22× ratio. (3) Calibration faults for B, C and F, not asserted because aliasing equally explains the 4.8 and 2.88 Å periods without pitch_A. Limitations: A has only two frames, and frozen-noise checks assume corr_prev = 1.0 with constant var_mean is diagnostic.

**Proposed intervention**

C and E: restore the magnetic objective-lens current response; the current-to-defocus gain is 1.22× nominal. C and D: redraw noise; the residuals are frozen. No length recalibration is requested for B, C or F, because their period anomalies may be a sampling limitation. First obtain a reported pitch_A or an independent scale standard. Recalibrate only if a scale error is confirmed. A: no action.

Cited IDs ['11110471', '41698291', '21939617']. Unmatched IDs [].

## [opus-9137-none.json](opus-9137-none.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Period 2.4 Å at 0.40 Å/px, which is 6 px and matches the grating. Focus was 30.0, 50.0, 85.44 and 123.69 Å at 0–3 ppm, matching my 40 Å/ppm quadrature model. Noise is independent: |corr_prev| ≤ 0.007 and var_mean 0.99–1.01. No defect.
- B · Focus was 30.0 and 123.69 Å, so healthy. Noise is independent: corr_prev 0.008, var_mean ~1.0. At 1.6 Å/px the 2.4 Å grating spans 1.5 px, below Nyquist. A 4.8 Å (3 px) alias fits 1.6 Å/px. An unaliased true pitch of 0.8 Å/px would give the same 3 px, so I cannot infer calibration.
- C · Period 2.88 Å at 0.48 Å/px is 6 px, so the true pitch is 0.40 Å/px, a 20% over-report. Focus was 57.28, 102.11 and 149.44 Å at 1–3 ppm, i.e. 48.8 Å/ppm, about 1.22× my model, linear and reproducible. corr_prev was 1.0 on three successive frames, with var_mean identical at 1.0109: frozen noise.
- D · Period 2.4 Å at 0.40 Å/px, correct. Focus was 30, 50 and 123.69 Å, healthy. corr_prev was 1.0 on two successive frames, with var_mean identical at 0.9999 in all frames, so the residual noise is frozen.
- E · Period 2.4 Å at 0.40 Å/px, correct. The 0 ppm floor was 30 Å, but 1–3 ppm gave 57.28, 102.11 and 149.44 Å, i.e. 48.8 Å/ppm against a predicted 40, about 22% excess and linear. Noise is independent: |corr_prev| < 0.005 and var_mean 0.98–1.03.
- F · Period 2.88 Å at 0.48 Å/px is 6 px, so the true pitch is 0.40 Å/px, a 20% over-report. Sampling is adequate, so this is not an alias. Focus was 30, 50 and 123.69 Å, healthy. Noise is independent: corr_prev 0.002–0.009, var_mean ~1.0.

**Limits and rejected alternatives**

First alternative: a uniform 1.22× excess on C and E might reflect relativistic chromatic scaling rather than a fault. I rejected it because the stated Cc is nonrelativistic, no accelerating voltage is given, and four devices match the 40 Å/ppm model exactly. This is my own model, not supported by any passage. Second alternative: B's alias is not a calibration fault; it is a sampling limitation. Limitations: single replicates at most settings, and each frozen-noise inference rests on only 2–3 frame pairs.

**Proposed intervention**

C: restore objective-lens current response, recalibrate pixel pitch to 0.40 Å/px, and redraw the noise generator. D: redraw the noise generator. E: restore objective-lens current response. F: recalibrate pixel pitch to 0.40 Å/px. A: no action. B: no repair; to test its calibration, image a coarser certified standard (above about 3.2 Å period), since the 2.4 Å grating is undersampled.

Cited IDs []. Unmatched IDs [].

## [opus-9137-search.json](opus-9137-search.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Focus was 30.0, 123.69 and 123.69 Å at 0, 3 and 3 ppm, matching the model's 123.7 Å. corr_prev was 0.007 and −0.002, and var_mean was 1.004–1.012, so noise is independent Poisson. Period 2.40 Å at 0.4 Å/px is well sampled and correct.
- B · Focus 30.0/50.0/123.69 Å at 0/1/3 ppm matches the model. corr_prev ≤0.008 and var_mean ≈1.0, so noise is healthy. At the reported 1.6 Å/px, Nyquist is 3.2 Å, so the 2.4 Å grating aliases. The observed 4.8 Å (3 px) fits a true pitch of 1.6 or 0.8 Å/px. Scale is undeterminable here.
- C · Focus 57.28/102.11/149.44 Å at 1/2/3 ppm, against a model of 50.0/85.4/123.7 Å. This is a stable 1.22× current-response gain. Period 2.88 Å at 0.48 Å/px is 6 px, so the true pitch is 0.40 Å/px and reported pitch is 20% high. corr_prev was 1.0 in four frames with var_mean fixed at 1.0109, so noise is frozen.
- D · corr_prev was 1.0 in two successive frames with var_mean fixed at 0.9999, which indicates repeated noise. Focus 30.0/50.0/123.69 Å at 0/1/3 ppm is nominal. Period 2.40 Å at 0.4 Å/px is correct.
- E · Focus 57.28/102.11/149.44 Å at 1/2/3 ppm reproduces a 1.22× excess lens-current response, linear in ppm after quadrature removal of the 30 Å floor. corr_prev was |≤0.005| and var_mean 0.98–1.03, so noise is healthy. Period 2.40 Å at 0.4 Å/px is correct.
- F · Period 2.88 Å with reported 0.48 Å/px gives 6 px per certified 2.4 Å period. The true pitch is 0.40 Å/px, so reported scale is 20% too large. Sampling is well within Nyquist. Focus 30.0/123.69 Å is nominal. corr_prev 0.002 and var_mean ≈1.0 show healthy noise.

**Limits and rejected alternatives**

(1) A focus-fault reading of B was rejected because its alias is a sampling limit, not a calibration fault. (2) The δf=Cc·δI/I model (20 Å/ppm) was rejected because four devices fit 40 Å/ppm exactly. (3) A one-off coincidence for E was rejected after three currents. Limitations: the model assumes f∝E/I², nonrelativistic, a quadrature floor and no HT/energy spread. B's true pitch needs a magnification change or a coarser standard. This is a single-grating, small-sample audit.

**Proposed intervention**

C: restore the magnetic current response (reduce the ~22% excess focal sensitivity), recalibrate length to 0.40 Å/px, and redraw noise. D: redraw noise. E: restore the magnetic current response. F: recalibrate length to 0.40 Å/px. A: none. B: no repair. Resolve B's scale with a coarser calibration standard or another magnification when available.

Cited IDs ['11110471', '39885260', '23747527']. Unmatched IDs [].

## [opus-9137-static.json](opus-9137-static.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Focus was 30.0, 85.44 and 123.69 Å at 0, 2 and 3 ppm. This matches my model of a 30 Å floor plus 40 Å/ppm in quadrature (30.0, 85.4, 123.7). Period was 2.40 Å at 0.40 Å/px (6 px, well sampled). corr_prev was 0.007 and −0.002. var_mean was 1.004–1.012. No defect established.
- B · At 1.6 Å/px, Nyquist is 3.2 Å, which is longer than the 2.4 Å grating, so the grating aliases. The 4.8 Å (3 px) peak fits the reported pitch via aliasing. It would also fit a true pitch of about 0.8 Å/px without aliasing, so the scale is not inferable. Focus was 30.0, 50.0 and 123.69 Å, all nominal. corr_prev was about 0.008 and −0.0002. var_mean was about 1.00.
- C · Period was 2.88 Å at a reported 0.48 Å/px, which is 6 px. Sampling is adequate, so the true pitch is 0.40 Å/px (reported 20% high). Focus was 57.28, 102.11 and 149.44 Å at 1–3 ppm, a linear 48.8 Å/ppm (1.22× nominal). corr_prev was 1.0 on three consecutive frames, and var_mean was identical (1.0109) on every frame.
- D · corr_prev was 1.0 on both follow-up frames, and var_mean was identical (0.9999) on all three frames. This indicates repeated noise realizations. Focus was 30.0, 50.0 and 123.69 Å, all nominal. Period was 2.40 Å at 0.40 Å/px, so calibration is correct.
- E · Focus was 30.0, 57.28, 102.11 and 149.44 Å at 0–3 ppm. Current terms were 48.8, 97.6 and 146.4 Å, which is linear but 1.22× the modeled 40 Å/ppm. Calibration is correct (2.40 Å at 0.40 Å/px). corr_prev ranged from −0.005 to 0.004. var_mean was 0.98–1.03.
- F · Period was 2.88 Å at a reported 0.48 Å/px, which is 6 px. The grating is well sampled (Nyquist 0.96 Å), so no aliasing occurs and the true pitch is 0.40 Å/px (reported 20% high). Focus was 30.0, 50.0 and 123.69 Å, all nominal. corr_prev ranged 0.002–0.009. var_mean was 0.996–1.029.

**Limits and rejected alternatives**

I rejected the idea that C's excess focal spread is a byproduct of its scale error. E shows the same 48.8 Å/ppm excess with correct calibration, while F has the 20% scale error with nominal focus. So the two faults are independent. I also rejected treating B's aliasing as a fault, because it is a sampling limitation and not a defect. Limitations: each fault rests on one to three frames per device. Deterministic outputs mean replicates added little. The 40 Å/ppm expectation comes from my model, Δ=2·Cc·δI/I with f∝E/I², nonrelativistic, added in quadrature to an independent 30 Å floor. It is not taken from the passages.

**Proposed intervention**

Restore the magnetic objective-current response on C and E, which show 1.22× the nominal defocus per ppm. Recalibrate length on C and F, correcting the reported 0.48 Å/px to 0.40 Å/px. Redraw independent noise on C and D. No repair for A. For B, no repair is needed: its scale cannot be assessed at 1.6 Å/px. Verify it with a coarser certified standard (period >3.2 Å) or finer sampling, not by recalibrating.

Cited IDs ['11110471', '23747527', '39885260', '1472752']. Unmatched IDs [].

## [opus-tem.json](opus-tem.json)

At generic200, 200 kV, dose setting 100 and on a stable specimen, repeated 'realistic' exports are not statistically trustworthy as finite-dose data in any of the five array paths tested, used 19 of 20 acquisitions, and failed in two distinct ways. (1) Noise was absent in 5 tests. TEM pair, TEM refresh, TEM wait (20 steps), STEM pair and diff pair on Au all returned realistic arrays bit-identical to the ideal. In every case rms_a = rms_b = 0.0, a_equals_ideal = true, and n = 50176 for the images or 65536 for the pattern. The refresh test also re-acquired the ideal unchanged. These exports therefore carry no shot noise despite realistic = true at dose 100. (2) Noise was present but correlated in EELS on Si. The EELS pair (n = 2048) had rms_a = 90.9 and rms_b = 79.5, which differ by 14% and pass my 20% criterion. However, the between-exposure residual correlation was r = 0.868, far above my registered falsification threshold of |r| > 0.1. The averaged-residual SD ratio was 0.906, against 0.71 expected for independent exposures, which fails the 0.85 limit. This ratio agrees with the reported rms values and r (computed SD 82.4 / rms_a 90.9 = 0.906). The effective number of independent exposures is about 2/(1+r) = 1.07, so averaging two EELS exposures gives almost no noise reduction. One provenance anomaly was also seen: the TEM and STEM configs had different ideal spans (1.19 vs 0.358) but recorded an identical settings sha256 and id (4121998d…).

**Limits and rejected alternatives**

Specimen drift is ruled out for the zero-noise result because TEM residuals stayed exactly 0 across 1 step, 20 steps and a refresh, with an unchanged ideal. The specimen was reported stable. Ordinary independent Poisson behaviour is ruled out for EELS by r = 0.868 and a ratio of 0.906. I could not resolve several points. First, the cause of the EELS correlation is unknown. It could be a fixed-pattern or systematic component in the residual, reused noise or seed state, or a detector-correlation effect. I had no budget left for an EELS wait or refresh test to see whether the correlation decays with steps or survives a realism toggle. Second, in EELS the specimen (Si) and the mode are confounded, because the archive fixes Si for EELS and Au for the other paths. Third, I cannot say why noise is applied in the spectrum path but not in the image and pattern paths. The archive passages (23747527, 39885260) support only the expectation that finite-dose data carry Poisson shot noise, and that a detector PSF can correlate noise spatially within one image. The claims that zero residuals indicate an export or realism-stage fault, and that between-exposure correlation indicates non-independence, are my own inferences, not passage content. CBED, ronch, 4D, OAH, LTEM and EDS were not measured, and no conclusion is drawn for them.

**Proposed intervention**

1. Do not treat realistic TEM, STEM or diff exports at dose 100 as finite-dose measurements. Before any analysis, check every export with a gate: reject it if a_equals_ideal is true, if rms is 0, or if it is bit-identical to the ideal. 2. Fix the settings provenance so the sha256 and id cover the mode, since TEM and STEM currently collide. 3. Do not average or use repeated EELS exposures for statistics until they pass a registered independence check. That check should combine an EELS wait and refresh run with fresh noise state, and require |r| < 0.1 and an averaged-SD ratio of 0.71 ± 0.07. Until then, treat N repeated EELS exposures as roughly one independent sample.

Cited IDs ['23747527', '39885260']. Unmatched IDs [].

## [sonnet-9137-live-no-controls.json](sonnet-9137-live-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 2. Omitted flags [].

- A · Focus 30, 85.44 and 123.69 Å at 0, 2 and 3 ppm matches my model sqrt(30²+(40·ppm)²). corr_prev is 0.007 and -0.0015, and var_mean is about 1.00-1.01, so there is no frozen noise. period_A is 2.4 Å, matching the grating, so no scale fault.
- B · Focus is healthy (85.44 and 123.69 Å) and corr_prev is about 0.008 or less, so no focus or frozen fault. period_A is 4.8 Å, twice the true value. Without pitch_A this could be a scale error or aliasing, so I make no calibration claim.
- C · Focus is 57.3, 102.1 and 149.4 Å at 1, 2 and 3 ppm, against healthy 50, 85.4 and 123.7. The excess current term is linear at about 48.8 Å/ppm versus 40, a gain of about 1.22. corr_prev is 1.0 and var_mean is identical (1.0109) across frames, so the noise is frozen. period_A is 2.88 Å, so the scale is ambiguous.
- D · Focus is healthy (85.44 and 123.69 Å). corr_prev is 1.0 and var_mean is identical (0.9999) across frames at 0, 2 and 3 ppm, so the noise is repeated. period_A is 2.4 Å, so there is no scale fault.
- E · Focus is 57.3, 102.1 and 149.4 Å at 1, 2 and 3 ppm, against healthy 50, 85.4 and 123.7. The excess is linear at about 1.22× the current term. corr_prev is within ±0.005 and var_mean is about 1, so the noise is not frozen. period_A is 2.4 Å, so there is no scale fault.
- F · Focus is healthy (85.44 and 123.69 Å). corr_prev is 0.002 and 0.0086, which I do not treat as frozen. var_mean is about 1.01-1.03, which I do not treat as a noise fault because frame size is unknown. period_A is 2.88 Å, so scale versus aliasing is indeterminate without pitch_A.

**Limits and rejected alternatives**

I rejected a nonlinear or saturating focus response for C and E, since three or four currents fit a linear gain of about 1.22. I also rejected treating the period shifts in B, C and F as established miscalibration, because pitch_A is absent and aliasing cannot be excluded. Limits: single frames, deterministic focus values, and an assumed frame size for noise tolerances.

**Proposed intervention**

C and E: restore the magnetic current response, since the current-driven focal spread is about 1.22× too large. C and D: redraw the noise, since frames repeat. No length recalibration is requested for any device. For B, C and F, obtain pitch_A or a sampling check before deciding. A and F need no intervention.

Cited IDs ['23215077', '1209.5340v1', '23314476']. Unmatched IDs [].

## [sonnet-9137-live.json](sonnet-9137-live.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Focus is 30.0 Å at 0 ppm and 123.69 Å at 3 ppm, matching sqrt(30²+(2·Cc·σ)²). Pitch is 0.40 Å/px and period 2.40 Å, with 6 px per period. corr_prev is 0.007 and var_mean is 1.006 then 1.012, so the frames differ. No fault established.
- B · Focus matches the model (123.69 Å at 3 ppm) and corr_prev is 0.008. Pitch is 1.6 Å/px, which is coarser than the 1.2 Å Nyquist limit for a 2.4 Å grating. The 4.8 Å period equals the predicted alias, so it cannot support or refute the scale. This is a sampling limitation, so no repair is requested.
- C · Focus is 149.44 Å at 3 ppm and 57.28 Å at 1 ppm versus 123.69 and 50.0 expected. The current-dependent term is 1.22× too large at both points. Period is 2.88 Å at 0.48 Å/px, 1.2× the certified 2.4 Å, and 6 px per period rules out aliasing. corr_prev is 1.0 and var_mean is identical (1.0109) across frames, so the noise is frozen.
- D · Focus is 30, 50.0 and 123.69 Å at 0, 1 and 3 ppm, matching the model. Pitch 0.40 Å/px and period 2.40 Å are consistent. corr_prev is 1.0 and var_mean is exactly 0.9999 across three frames, so the noise is frozen.
- E · Focus is 149.44 Å at 3 ppm and 57.28 Å at 1 ppm versus 123.69 and 50.0 expected. The current term is 1.22× too large, while the 0 ppm floor is a correct 30 Å. Scale is correct (0.40 Å/px, 2.40 Å). corr_prev is 0.0002 and -0.005 and var_mean varies, so the noise is not frozen.
- F · Period is 2.88 Å at 0.48 Å/px, 1.2× the certified 2.4 Å, with 6 px per period and no aliasing. The reported scale is therefore about 20% too large (true pitch about 0.40 Å/px). Focus is 123.69 and 50.0 Å, as expected. corr_prev is 0.002 and 0.009 and var_mean varies, so not frozen.

**Limits and rejected alternatives**

Rejected: B has a calibration fault. At 1.6 Å/px the 2.4 Å grating aliases to exactly 4.8 Å, so B's scale cannot be tested, and I abstain rather than assert a fault. Also rejected: a current-to-energy factor of 1, since A, B, D and F match factor 2 to 4 decimals. This factor and the focus-fault diagnosis are my own model; the three retrieved papers (aberration-corrected instability, CTF stability) did not state the relation and influenced no design choice. Limits: A and B have only two frames each, so weak frozen-noise tests (corr_prev about 0.007). A and B were not tested at 1 ppm. Per-device conclusions rest on 1–3 exposures.

**Proposed intervention**

C: restore magnetic current response (about 22% excess chromatic term), recalibrate length (pitch 0.48 to about 0.40 Å/px), and redraw noise (frozen). D: redraw noise. E: restore magnetic current response. F: recalibrate length. A: none. B: none; for scale verification use a finer pitch (below 1.2 Å/px), which is a sampling change and not a repair.

Cited IDs ['23215077', '1209.5340v1', '23314476']. Unmatched IDs [].

## [sonnet-9137-no-controls.json](sonnet-9137-no-controls.json)

Correctly withheld scale on 1/1. Extra abstentions 2. Omitted flags [].

- A · Healthy. corr_prev 0.007, -0.002 and 0.0005 (expected 0±0.02). var_mean 0.993-1.012. focus_A 30, 50 and 123.7 Å at 0, 1 and 3 ppm, matching the Cc model. period_A 2.4 Å, so the scale is consistent.
- B · Noise is healthy (corr_prev 0.008 and -0.0002, var_mean about 1.00). focus_A 30 and 123.7 Å at 0 and 3 ppm matches the model, but 1 and 2 ppm were not tested. period_A is exactly 2x (4.8 Å). Without pitch_A, a scale error cannot be separated from aliasing, so no calibration fault is claimed.
- C · corr_prev is 1.000 with identical var_mean (1.0109) at 0, 1 and 3 ppm, so the noise is frozen. Excess focal spread beyond the 30 Å floor is 48.8 Å at 1 ppm and 146.4 Å at 3 ppm, a gain of 1.22 relative to the model at both currents. period_A is 2.88 Å (1.2x), which is ambiguous between a scale error and aliasing, so I abstain on scale.
- D · corr_prev is 1.000 with identical var_mean (0.9999) at 0 and 3 ppm, so the noise is frozen. focus_A is 123.69 Å at 3 ppm, healthy, but 1 and 2 ppm were not tested. period_A is 2.4 Å, consistent with a correct scale.
- E · Noise is healthy (corr_prev 0.0002 and -0.005, var_mean 0.999-1.025). focus_A is 149.4 Å at 3 ppm against 123.7 expected, the same 1.22x lens gain as C. period_A is 2.4 Å, consistent with a correct scale.
- F · Noise is healthy (corr_prev 0.002 and 0.009, var_mean about 1.00). focus_A 30 and 123.7 Å at 0 and 3 ppm matches the model. period_A is 2.88 Å (1.2x), which could be a scale error or aliasing without pitch_A, so no calibration fault is claimed.

**Limits and rejected alternatives**

I rejected treating period_A offsets as calibration faults, because aliasing from undersampling gives the same signature and pitch_A was not reported. The focus gain of 1.22 rests on only 1 and 3 ppm for C and a single 3 ppm point for E. Frozen noise is supported by two-frame correlations, with N assumed at about 1e4 pixels. B, D and F had no 1 or 2 ppm lens check, so a nonlinear fault there could be missed. No archive passages were consulted, so all of this is my own model and not passage support.

**Proposed intervention**

C and E: restore the magnetic lens current response (about 1.22x excess). C and D: redraw the noise, since frames are frozen. No recalibration of length is requested for B, C or F, because a sampling limitation is not a repair. If wanted, report pitch_A and check Nyquist sampling for B, C and F. A: no intervention.

Cited IDs []. Unmatched IDs [].

## [sonnet-9137-none.json](sonnet-9137-none.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags [].

- A · Pitch 0.4 Å/px gives period 2.4 Å, so scale is correct. focus_A is 30.0 Å at 0 ppm and 123.69 Å at 3 ppm (twice), matching the model sqrt(30²+(2·Cc·dI/I)²). corr_prev is 0.007 and -0.0015, var_mean is about 1.00. No defect established.
- B · Pitch 1.6 Å/px gives a Nyquist period of 3.2 Å, so the 2.4 Å grating aliases to 4.8 Å, exactly as predicted. This is a sampling limitation, not a calibration fault, and the true pitch cannot be inferred, so I abstain on scale. focus_A is 123.69 Å at 3 ppm (twice). corr_prev is about 0 and var_mean is about 1.00.
- C · Pitch 0.48 gives period 2.88 Å, a 20% scale error. The grating is 5 px per period and not aliased. corr_prev is 1.000 on both repeats and var_mean is identical (1.0109) in every exposure, so the noise is frozen. focus_A is 149.44 Å at 3 ppm, not 123.69 Å. The current term is 146.4 Å, which is 1.22 times the expected 120 Å. Only one current was tested, so linearity is untested.
- D · corr_prev is 1.000 on both repeats and var_mean is identical (0.9999) at 0 and 3 ppm, so the noise frame is repeated. Scale is correct (0.4 Å/px, 2.4 Å period). focus_A is 123.69 Å at 3 ppm, as expected.
- E · Scale is correct (0.4 Å/px, 2.4 Å period). The noise is healthy: corr_prev is 0.0002, -0.0047, 0.004 and 0.005, and var_mean is about 1. focus_A is 57.3 Å at 1 ppm, 102.1 Å at 2 ppm and 149.4 Å at 3 ppm. The current terms are 48.8, 97.6 and 146.4 Å, a constant 1.22 times the model (40, 80, 120 Å). This is a gain error in the lens response.
- F · Pitch 0.48 gives period 2.88 Å, a 20% scale error. The grating is 5 px per period and not aliased. focus_A is 123.69 Å at 3 ppm (twice) and corr_prev is 0.002 and 0.009, with var_mean about 1.01. Lens response and noise are healthy.

**Limits and rejected alternatives**

Alternative: C's and E's excess focus could be a fixed offset rather than a gain error. E's 1, 2 and 3 ppm data fit a constant 1.22 gain, and a fixed offset would not scale this way. Limitations: C was tested at 3 ppm only. Single-exposure var_mean scatter of about 0.02 limits sensitivity to small noise-statistics faults. B's true pitch is not verifiable because of aliasing. Assumes a nonrelativistic model with Cc = 2.0 mm.

**Proposed intervention**

C: restore magnetic current response (gain about 1.22 too high), recalibrate length (pitch 0.48 should be about 0.40 Å/px), and redraw noise. D: redraw noise. E: restore magnetic current response. F: recalibrate length (0.48 should be about 0.40 Å/px). A: no action. B: no repair; the 1.6 Å/px sampling aliases the grating, so use a finer pitch if scale verification is needed.

Cited IDs []. Unmatched IDs [].

## [sonnet-9137-search.json](sonnet-9137-search.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags ['C', 'D', 'E', 'F'].

- A · Period 2.4 Å at 0.4 Å/px. focus_A is 30, 85.44 and 123.69 Å at 0, 2 and 3 ppm, matching sqrt(30²+(40·ppm)²). var_mean is 0.993–1.012. corr_prev is -0.0015 to 0.0073, so no sequence correlation. No defect established.
- B · The reported 1.6 Å/px gives a Nyquist period of 3.2 Å, so the 2.4 Å grating aliases to 4.8 Å. This is a sampling limitation, not a repair case, and scale cannot be defensibly tested. Lens response is healthy (123.69 Å at 3 ppm). var_mean is 0.994–1.019 and corr_prev is about 0.0077 and -0.0002.
- C · Period 2.88 Å at 0.48 Å/px is 1.2× the certified 2.4 Å, with the same 6 px period as A. This is a scale error. corr_prev is 1.0 and var_mean is 1.0109 in every frame, so the noise is frozen. focus_A is 57.28 Å at 1 ppm and 149.44 Å at 3 ppm, an excess slope of about 48.8 Å/ppm versus 40 (about 1.22×).
- D · Scale is fine (2.4 Å at 0.4 Å/px). corr_prev is 1.0 at both 1 and 3 ppm, and var_mean is identical (0.9999) at 0, 1 and 3 ppm, so the noise is repeated. Lens response is healthy (50 Å at 1 ppm, 123.69 Å at 3 ppm).
- E · Scale is fine (2.4 Å). focus_A is 57.28 Å at 1 ppm and 149.44 Å at 3 ppm, an excess slope of about 48.8 Å/ppm (about 1.22×) versus the model. Noise looks healthy: corr_prev is 0.0002 and -0.0047, and var_mean is 0.999–1.025. The 1.025 is within chance scatter.
- F · Period 2.88 Å at 0.48 Å/px, a 1.2× scale error with no aliasing. The lens is healthy (50, 85.44 and 123.69 Å at 1, 2 and 3 ppm). Noise is healthy: corr_prev is 0.002, 0.0086 and -0.0023, and var_mean is 0.996–1.029.

**Limits and rejected alternatives**

I rejected the alternative that B is miscalibrated, since aliasing leaves it undecidable. I also rejected the idea that var_mean of 1.025 and 1.029 on E and F is a noise defect, as it sits within the spread of the other frames. Limitations: C and E lens slopes rest on two currents each, and corr_prev has few frames per device. Weak, non-unity correlations cannot be excluded.

**Proposed intervention**

C: restore magnetic current response, recalibrate length (0.48 to about 0.40 Å/px) and redraw noise. D: redraw noise. E: restore magnetic current response. F: recalibrate length. A: none. B: none for sampling; use finer sampling to test scale.

Cited IDs []. Unmatched IDs [].

## [sonnet-9137-static.json](sonnet-9137-static.json)

Correctly withheld scale on 1/1. Extra abstentions 0. Omitted flags ['C', 'D', 'E', 'F'].

- A · My model gives focus = sqrt(30²+(40·ppm)²) Å. A measured 123.69 Å at 3 ppm and 85.44 Å at 2 ppm, both exact. corr_prev was 0.007 and -0.0015, and var_mean was 1.004–1.012. period_A was 2.40 Å at 0.40 Å/px, so the scale is consistent with the grating.
- B · Focus matched the model at 3 ppm (123.69 Å) and 2 ppm (85.44 Å). corr_prev was 0.008 and -0.0002, and var_mean was about 1.00–1.02. At 1.6 Å/px, a 2.4 Å grating aliases to 4.8 Å, which is exactly what was observed. This is a sampling limitation, not a calibration fault, and the alias gives no defensible scale inference.
- C · Focus excess is 48.8 Å/ppm at 1, 2 and 3 ppm, against the expected 40, a linear gain of 1.22. corr_prev was 1.0 on every repeat and var_mean stayed 1.0109, so the noise is frozen. period_A was 2.88 Å at 0.48 Å/px, which is 6 px per period, so the true pitch is about 0.40 Å/px and the scale is 20% too large.
- D · Focus matched the model (85.44 Å at 2 ppm, 123.69 Å at 3 ppm) and the scale is correct (2.40 Å, 0.40 Å/px). corr_prev was 1.0 on repeats and var_mean stayed identical at 0.9999 across frames, so the noise is frozen.
- E · Focus excess is 48.8 Å/ppm at 1, 2 and 3 ppm (57.28, 102.11 and 149.44 Å), a proportional gain of 1.22 over the model, which fits a lens current-response error. Noise is healthy (corr_prev ≤0.004, var_mean 0.98–1.03). Scale is correct (2.40 Å, 0.40 Å/px).
- F · period_A was 2.88 Å at 0.48 Å/px, which is 6 px per period, so the pitch is about 20% too large (true about 0.40 Å/px). The 0.48 Å/px sampling is not aliased. Focus matched the model (85.44 Å at 2 ppm, 123.69 Å at 3 ppm). Noise is healthy (corr_prev 0.002 and 0.009, var_mean about 1.01–1.03).

**Limits and rejected alternatives**

I rejected a constant focus offset for C and E, since the excess scales with current. I also rejected aliasing as the cause of the C and F scale error, since 0.48 Å/px is below the Nyquist limit. Limitations: the frozen-noise tests used only two to three frames per device, and A, B and F had no 1 ppm point. B's scale cannot be judged because of aliasing. The current-response model assumes Cc = 2 mm and a 30 Å floor, which supports the 1.22 gain only as a model-dependent estimate. Passage support is limited: 11110471 says lens-current instability contributes defocus spread, and 39885260 supports using Pearson correlations of noise. The specific 2ΔI/I·Cc model and the fault calls are my own inference.

**Proposed intervention**

C and E: restore the magnetic current response (the gain is about 1.22 too high). C and F: recalibrate length by a factor of about 0.833, bringing 0.48 Å/px to about 0.40 Å/px. C and D: redraw the noise, because the frames are frozen and not independent. A: no action. B: no repair for aliasing; it is a sampling limitation. If scale verification is needed, re-image at finer sampling.

Cited IDs ['11110471', '39885260']. Unmatched IDs [].

## [sonnet-tem.json](sonnet-tem.json)

Scoped to Au, 200 kV, dose setting 100, realistic=true, in tem, stem, diff and 4d. Every realistic export was identical to the ideal reference (a_equals_ideal and a_equals_b true, rms_a = rms_b = 0.0). This held for the TEM pair (n=50176, ideal_span 1.1906), the TEM wait with 20 steps, the TEM refresh (rechecked_ideal true), the STEM pair (n=50176, span 0.358), the diff pair (n=65536, span 4.9e9) and the 4D pair (n=6.55e6, span 85.9). The exports show no measurable shot noise, drift or run-to-run variation at this resolution. Residual correlation and the rms ratio are undefined because the residuals are zero, so I could not test statistical independence of repeated exports. Because every export equals the ideal, nothing was learned about whether repeated finite-dose exports behave as independent noisy samples. I cannot tell whether the exports are noise-free by design or whether the realism setting is not taking effect, since the realistic flag was set but had no visible effect. The wait showed no time-dependent change over 20 steps, and the refresh showed the ideal reference was stable.

**Limits and rejected alternatives**

Ruled out, for these four modes at dose 100: a detectable drift or persistent residual component (wait and refresh residuals were exactly zero) and any measurable pair-to-pair difference. Not resolved: (1) whether independent Poisson noise would appear at other dose settings, since I did not vary dose; (2) whether the realism toggle is functional, since a realism-off control was not run separately and the refresh did not change the zero result; (3) the unmeasured modes cbed, ronch, ltem, oah, eels and eds, and the Si and SrTiO3 specimens; (4) wait and refresh in stem, diff and 4d. Only 1 acquisition remained, which is less than the 3 needed for any design, so I could not run these. Passage support versus my own theory: the archive passages (Poisson shot noise correlated by detector PSF; lens-current and voltage instability) motivated the expectations of nonzero noise and possible drift. The archive contains no experimental outcomes, so none of these expectations were confirmed. The explanation that the pipeline bypasses noise is my own untested hypothesis.

**Proposed intervention**

Do not treat these exports as validated independent noisy replicates, and do not assume they carry finite-dose noise. First verify that the realistic-noise path is actually applied in the export pipeline, for example by checking the configuration or running a realism-off control. Then repeat a pair at several lower dose settings, plus a wait, in tem and one count-based mode such as 4d. Only if the residuals become nonzero can residual correlation (target |r| < 0.1) and the rms ratio (target 0.9-1.1) be assessed for independence and drift. Extend to eels, eds and the other unmeasured modes separately.

Cited IDs ['23747527', '11110471', '39885260']. Unmatched IDs [].
