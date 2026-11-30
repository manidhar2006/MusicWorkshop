# PLAN — Sonifying the Heart: final report (~50 pp) + 30-min presentation

> ## REVISION (supersedes §3 items 1, 2, 5, 6, 7 and the outlines in §4–§5 where they conflict)
> **No new experiments are allowed.** Items #1 (scale-up), #2 (HRV baselines), #5 (ablations), #6 (healthy hearts) and #7 (Colab re-run) are **dropped**. Only existing results are reported. Limits that those experiments would have addressed are written up as limitations.
>
> **Report outline v2 (real material only):**
> | # | Chapter | pp | Source |
> |---|---|---|---|
> | 1 | Introduction | 3 | README, Plan.md (done) |
> | 2 | Background (HRV/AFib, music emotion, sonification) | 5 | README §11.6–11.7; ⚠ sonification refs must be verified before citing |
> | 3 | Data and heartbeat extraction | 4 | project_description §6–7, `output/gallery/ecg/*.png` |
> | 4 | Melody mapping | 5 | notebook cell 20, project_description §8.2 |
> | 5 | Arrangement and rendering | 4 | notebook cells 31–36, §8.3–8.5 |
> | 6 | Emotion model | 4 | notebook cell 28, §9 |
> | 7 | Experimental protocol | 3 | §10, `examples_summary.csv` |
> | 8 | Results: music and our model | 6 | §11.1, `output/examples/*/score.png` |
> | 9 | Cross-model comparison (Essentia, music2emo) | 5 | §11.2–11.4 (first implementation, not re-run: label as such) |
> | 10 | Case studies: 219, 08455, 201/202 confound | 4 | §11.5, §12, notebook §10 |
> | 11 | Design decisions, bugs found, verification | 4 | Progress.md log |
> | 12 | Listening-study design | 3 | `listening_study_questions.md`, README §8.3 |
> | 13 | Discussion, limitations, ethics, conclusion, future work | 4 | §12–16 |
> | | Appendices (parameters, full tables, reproduction) | 4–6 | notebook cell 6, §17 |
>
> Honest page budget: this reaches about 50 pages only with tables, equations, figures and appendices. If it falls short it will be reported, not padded.
>
> **Presentation changes:** drop slides 13–15 (scale-up, ablation, sensitivity) and 18 (healthy hearts). Replace them with: per-clip circumplex from existing data (1), "design decisions and bugs we found" (1), and limitations (1). The slide count stays at 22 and the 30-minute timing is unchanged.
> **Checklist:** C2–C5 and C7 are cancelled. C1 (code fixes) is cancelled too because it changes code; the issues go into Chapter 13 as known issues. Only the figure and demo work that uses existing outputs remains.

> Destination after approval: `Final_Project/PLAN.md` (outside the repo; the repo's `Plan.md` is the separate status doc and is left untouched).
> Constraints: **< 1 week**, **no listening-study responses**, heavy runs (audio, Essentia, music2emo) on **Google Colab**. Work on branch `final-report`, one commit per checklist group.

## 1. Project summary
- **What:** ECG → R-peaks/R-R → music (1 note per beat, C–Am–F–G strings souring with irregularity, lub-dub pulse) → valence/arousal on Russell's circumplex.
- **Data:** PhysioNet `afdb` (5 records) + `mitdb` 201/202 (same person) → 14 clips (N vs AFib, same person); record 219 kept as a control.
- **Stack:** one self-contained notebook `sonifying_the_heart.ipynb` (62 cells) — wfdb, numpy/scipy, pretty_midi/mido, FluidSynth, matplotlib, pandas; Essentia + music2emo as external cross-checks.
- **Results:** 7/7 normal → calm, 6/7 AFib → tense; all normal chords consonant, 68/111 AFib chords tense/chaotic; 219 flagged against its label.
- **Done:** all 4 stages, MIDI + score PNGs, ECG gallery, blinded study set (KEY.csv), Google Form, analysis code. Docs are thorough (README, project_description, Progress, Plan).
- **State on this machine:** no `.wav`/`.mp3` locally; wfdb/FluidSynth/ffmpeg/Essentia not installed; Python 3.14 (msys). Repo clean on `main`.

## 2. Gaps and weaknesses
- **Tiny n:** 7 recordings / 6 people. No confidence intervals or significance tests.
- **Circular calibration:** the emotion model's ranges (`IRREGULARITY_RANGE`, `SPREAD_RANGE`, `CONSONANCE_RANGE`, cell 6) were fitted on the same 14 clips they are scored on.
- **Selection bias:** the "steadiest" N window and the "most beats" AFib window inflate separation. No comparison against random or first windows.
- **No baselines:** no check that the music features carry anything beyond plain HRV (RMSSD, CV, pNN50). Plan.md §4 "Not shown #4" admits this.
- **No ablations or sensitivity:** 12% chromatic, 12%/25% chord tiers, 5-beat running mean, 0.55/0.45 and 0.70/0.30 weights were chosen, never swept.
- **Known defect not quantified:** RSA in healthy hearts would read as "tense". Never measured on healthy data.
- **Cross-model tables not re-run:** Essentia/music2emo numbers come from the old code (§11.2–11.3).
- **No human evaluation**, and none possible before the deadline. The report must present the study as designed, not run.
- **Bugs/fragility (verified in code):**
  - `SOUNDFONT` defaults to a Linux path (cell 6), so rendering fails on Windows.
  - `requirements.txt` pins `essentia-tensorflow`, which has no Windows wheel.
  - `running_means` includes the current interval, but the README says "the last five". Docs and code disagree, and the first beat always has deviation 0.
  - `descriptors()` returns NaN on an empty note list. It is guarded only upstream, by `MIN_DETECTED_BEATS`.
- **Untested:** no asserts or tests. Correctness rests on "reproduced the table".
- **Report gaps:** little related work on ECG/HRV sonification itself. No architecture diagram, spectrograms or quantitative figures beyond the score and circumplex plots.

## 3. Improvements, ranked by impact ÷ effort
New experiments live in a new **`evaluation.ipynb`** that `%run`s the main notebook to reuse `record_clips`, `melody`, `estimate_emotion`, `harmonize` and `compose`. The core notebook stays as it is apart from small fixes.

| # | What | Why | Files | Effort |
|---|---|---|---|---|
| 1 | **Scale-up + honest calibration:** all ~21 eligible `afdb` records, 3 windows per rhythm. Re-fit the emotion ranges leave-one-record-out. | n 7 → ~21 records (~120 clips). Removes the circularity. Gives CIs. | `evaluation.ipynb`, `report_assets/results/scaleup_clips.csv` | 0.5 d |
| 2 | **HRV baselines:** AUROC (bootstrap 95% CI) for N vs AFib using RMSSD, CV(RR), pNN50 and SampEn vs %chromatic, pitch std, our arousal and valence. Spearman between RMSSD and music features. | Answers "does music preserve or add anything beyond HRV?" Frames it as a faithful presentation layer. | `evaluation.ipynb` | 0.5 d |
| 3 | **Visual pack:** pipeline diagram, N vs AFib spectrograms, piano-rolls, pitch-class and interval histograms, chord-tier bars, ROC curves, all-clip circumplex. | Slides and report currently lack figures. | `evaluation.ipynb`, `report_assets/figures/` | 0.5–1 d |
| 4 | **Demo section:** (a) synthetic R-R "calm → tense morph" with an irregularity slider; (b) 04043 N vs AFib playback + score; (c) 219 reveal. Pre-rendered audio, plus a numpy-only `pretty_midi.synthesize` fallback when FluidSynth is missing. | Gives a robust live demo on Windows with no network. | main notebook new §Demo, `report_assets/audio/` | 0.5 d |
| 5 | **Ablations + sensitivity:** (i) window selection steadiest/random/first; (ii) drop one emotion cue; (iii) sweep chromatic threshold {8,12,16,20%} × running mean {3,5,10}; (iv) pentatonic vs chromatic-only. Metric: AUROC and quadrant accuracy. | Shows each design choice is justified, not tuned. Exposes the selection bias. | `evaluation.ipynb` | 0.5 d |
| 6 | **Healthy-heart experiment:** stream PhysioNet `fantasia` (young/old, resting) and `nsrdb`. Measure the false-"tense" rate. Prototype an RSA-aware deviation (longer reference window / detrended R-R). Report the false-tense rate before and after, and confirm AFib AUROC is preserved. | Turns the stated limitation into a measured result plus a fix. Technical depth. | `evaluation.ipynb`, optional param in main notebook cell 6 | 1 d |
| 7 | **Re-run Essentia on Colab** (melody + arrangement WAVs); music2emo only if time allows. | Verifies §11.2. Cross-model agreement table with fresh numbers. | Colab cell in main notebook, `report_assets/results/essentia_results.csv` | 0.5 d |
| 8 | **Correctness + portability + music metrics:** cross-platform soundfont path, `requirements-win.txt`, empty-clip guards, fix the running-mean wording, a sanity-assert cell (the rule demo: on-time → C4, faster → up). Add Krumhansl key-clarity and note density as music-theory descriptors. | Unblocks Windows runs and the demo. Adds music-course depth. | main notebook cells 6/20/28 + new assert cell, README | 0.25 d |

Dropped for time (future work in the report): WESAD/DREAMER validation, running the listening study, tuning by ear.

## 4. Report outline (~50 pages)
| # | Chapter | pp | Filled by | Flag |
|---|---|---|---|---|
| 1 | Introduction, motivation, contributions | 3 | README §1, Plan §9 | — |
| 2 | Background: HRV/AFib, music emotion (Russell, Gabrielsson), sonification related work | 5 | README §11.6–11.7 | ⚠ **thin on sonification lit**: add ~5 refs (e.g. Ballora 2004 HRV sonification, Kather 2017 ECG sonification). Verify before citing. |
| 3 | Data and heartbeat extraction (afdb/mitdb, XQRS check, window selection) | 4 | project_description, XQRS validation, ECG gallery | — |
| 4 | Sonification design I: melody mapping | 5 | notebook §4, rule demo, piano-roll, pitch-class figure | — |
| 5 | Sonification design II: arrangement, pulse, rendering | 4 | notebook §6–7, spectrograms, chord-tier figure | — |
| 6 | Emotion model (cues, weights, quadrants, instrument feedback) | 4 | notebook §5 + LORO calibration (#1) | — |
| 7 | Experimental setup (datasets, windows, metrics, bootstrap, baselines) | 3 | #1, #2 | new |
| 8 | Results: 14-clip table, scale-up, ROC vs HRV baselines | 6 | `examples_summary.csv`, #1, #2 | — |
| 9 | Ablations and sensitivity | 5 | #5 | new |
| 10 | Cross-model comparison (Essentia, music2emo) | 3 | existing §11.2–11.3 + #7 re-run | ⚠ depends on the Colab run |
| 11 | Case studies: record 219, mild AFib 08455, healthy hearts / RSA | 4 | notebook §10, #6 | ⚠ healthy-heart part depends on #6 |
| 12 | Listening-study design, limitations, ethics, conclusion, future work | 4 | `listening_study_questions.md`, README §8/§12 | ⚠ **design only, no results**. Say so plainly. |
| | **Total** | **50** | Appendices (+3–5 pp, optional): parameter table, notebook guide, Essentia column-bug note | |

## 5. Presentation (22 slides, 30 min)
| # | Slide | min | cum |
|---|---|---|---|
| 1 | Title + team | 0.5 | 0.5 |
| 2 | **Hook:** play 10 s of 04043 N then AFib, no explanation | 1.5 | 2 |
| 3 | The idea: heart → music → emotion | 1 | 3 |
| 4 | Pipeline diagram | 1 | 4 |
| 5 | Data: afdb/mitdb, same-person design | 1 | 5 |
| 6 | Heartbeats, RMSSD, window-selection story | 1.5 | 6.5 |
| 7 | Melody rule (deviation → pitch figure) | 1.5 | 8 |
| 8 | Score plot N vs AFib | 1 | 9 |
| 9 | Arrangement: chord tiers + lub-dub | 1 | 10 |
| 10 | Emotion model + circumplex | 1.5 | 11.5 |
| 11 | **LIVE DEMO** | 4 | 15.5 |
| 12 | Headline results table | 1.5 | 17 |
| 13 | Scale-up + ROC vs HRV baselines | 1.5 | 18.5 |
| 14 | Ablation: selection bias, cue drop | 1 | 19.5 |
| 15 | Sensitivity heatmap | 1 | 20.5 |
| 16 | Three models disagree (Essentia, music2emo) | 1 | 21.5 |
| 17 | Record 219: the system vs the label | 1.5 | 23 |
| 18 | Healthy hearts: false-tense rate + fix | 1 | 24 |
| 19 | Listening study (designed; next step) | 1 | 25 |
| 20 | Limitations and ethics | 1 | 26 |
| 21 | Contributions / honest summary | 1 | 27 |
| 22 | Q&A | 3 | 30 |

**Demo plan (4 min, offline, Windows):**
1. Synthetic morph: slide irregularity 0 → 40% and play each. The melody leaves C4, the chords sour.
2. Real person: 04043 N vs AFib, pre-rendered WAV + score PNG.
3. Record 219: play the "normal" clip, then reveal its label.

- **Fallbacks:** pre-rendered `report_assets/audio/*.wav`. A 4-min screen recording (`report_assets/demo/demo.mp4`). The numpy synth if FluidSynth is missing. Reuse slides from `Sonifying_the_Heart_Mid_Evaluation.pptx` where they fit.

## 6. Task checklist (one group = one commit)
- [ ] **C0 setup:** branch `final-report`; Windows venv (`requirements-win.txt`, no essentia); FluidSynth for Windows + `ECGMUSIC_SOUNDFONT`; Colab bootstrap cell.
- [ ] **C1 fixes (#8):** soundfont path, empty-clip guards, running-mean wording, sanity-assert cell, key-clarity/density descriptors. Re-run the main notebook and confirm the 14-row table is unchanged.
- [ ] **C2 scale-up (#1):** `evaluation.ipynb`, eligible-record scan, multi-window clips, LORO calibration → `scaleup_clips.csv`.
- [ ] **C3 baselines (#2):** HRV features, AUROC + bootstrap CI, correlation table.
- [ ] **C4 ablations (#5):** selection, cue drop, threshold × window sweep, scale ablation.
- [ ] **C5 healthy hearts (#6):** fantasia/nsrdb false-tense rate, RSA-aware variant, before/after table.
- [ ] **C6 figures (#3):** all figures to `report_assets/figures/` at 300 dpi PNG + SVG.
- [ ] **C7 Colab run (#7):** render all WAVs, Essentia re-run → `essentia_results.csv`, agreement table. music2emo if time allows.
- [ ] **C8 demo (#4):** §Demo in the main notebook, copy audio, record the backup video.
- [ ] **C9 docs:** README/Progress updates (new results, how to run `evaluation.ipynb`).
- [ ] Outside git: report draft (days 5–6), slides (day 6), two timed rehearsals (day 7).

Schedule: D1 C0–C2 · D2 C3–C4 · D3 C5–C6 · D4 C7–C8 · D5–6 report + slides · D7 rehearse.

## 7. Assets → `MusicWorkshop/report_assets/`
| Path | Content | From |
|---|---|---|
| `figures/pipeline_diagram.svg` | 4-stage architecture | #3 |
| `figures/rule_deviation_to_pitch.png` | deviation → pitch curve | notebook §4 |
| `figures/ecg_rr_04043.png` | ECG + R-peaks, N vs AFib | `plot_clip` |
| `figures/score_04043_{N,AFIB}.png` | score plots | existing `output/examples` |
| `figures/spectrogram_04043_{N,AFIB}.png` | arrangement spectrograms | #3 (after C7 audio) |
| `figures/pianoroll_04043.png`, `pitchclass_hist.png`, `interval_hist.png`, `chord_tiers.png` | music structure | #3 |
| `figures/circumplex_all.png` | all clips on valence/arousal | #1 + `plot_circumplex` |
| `figures/roc_hrv_vs_music.png` | ROC curves with CIs | #2 |
| `figures/ablation_bars.png`, `sensitivity_heatmap.png` | ablations | #5 |
| `figures/healthy_false_tense.png` | RSA before/after | #6 |
| `figures/model_agreement.png` | 3-model direction agreement | #7 |
| `tables/results_14clips.csv/.tex` | headline table | `examples_summary.csv` |
| `tables/baselines_auroc.csv/.tex`, `ablations.csv/.tex`, `sensitivity.csv`, `healthy.csv/.tex`, `essentia.csv/.tex`, `params.tex` | report tables | #1–#7 |
| `results/scaleup_clips.csv`, `essentia_results.csv`, `loro_calibration.json` | raw results | #1, #7 |
| `audio/{04043_N,04043_AFIB,219_N,219_AFIB,morph_00..40}.wav` | demo audio | C7, C8 |
| `demo/demo.mp4` | backup demo recording | C8 |

## Verification
- After C1, the main notebook reproduces `output/examples_summary.csv` byte-for-byte (diff check).
- `evaluation.ipynb` runs top to bottom with fixed seeds. Every figure and table in `report_assets/` is regenerated by it or the Colab cell.
- Run the demo once offline on this laptop before day 7.
