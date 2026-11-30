# Appendices

- **Appendix A.** Complete parameter table
- **Appendix B.** Full per-clip results, including record 219
- **Appendix C.** Reproducing the results
- **Appendix D.** Guide to the notebook
- **Appendix E.** The Essentia column error, in detail
- **Appendix F.** Glossary
- **Appendix G.** Figures and files used in this report

---

## Appendix A. Complete parameter table

All parameters are set in cell 6 of `sonifying_the_heart.ipynb`. Melody parameters are in Table 4.5, arrangement and audio parameters in Table 5.6 (instruments in Table 5.5), emotion-model parameters in Table 6.6 (quadrants in Table 6.3), and the clip-selection parameters in Section 3.4. Those not tabulated elsewhere:

| Parameter | Value |
|---|---|
| `BEAT_SYMBOLS` | `NLRBAJSVrFejnE/fQ` |
| `MIN_ANALYSIS_SECONDS`, `MIN_DETECTED_BEATS` | 5, 6 |
| `SOUNDFONT` | environment variable `ECGMUSIC_SOUNDFONT`, default `/usr/share/sounds/sf2/FluidR3_GM.sf2` |
| `SEED`, `TARGET_LUFS` (listening study, cell 54) | 20261008, −23.0 |

*Table A.1. Parameters not listed in Chapters 3 to 6.*

---

## Appendix B. Full per-clip results

Mean R-R, RMSSD and heart rate are in Table 3.4, notes and pitch ranges in Table 4.4, chord counts in Table 5.3, valence, arousal, quadrant and instrument in Table 8.1 (record 219 in Table 10.1). Table B.1 gives the values found only here, from `output/examples_summary.csv` and `output/record219_excluded.csv`: MIDI pitch range (60 is C4), unrounded pitch SD (semitones) and % chromatic notes.

| Record | Normal: MIDI range, SD, % chromatic | AFib: MIDI range, SD, % chromatic |
|---|---|---|
| afdb 04015 | 60–60, 0.00, 0.00 | 36–78, 9.75, 56.72 |
| afdb 04043 | 60–60, 0.00, 0.00 | 36–73, 8.52, 52.38 |
| afdb 04126 | 57–62, 1.33, 0.00 | 37–80, 10.60, 65.82 |
| afdb 06995 | 57–62, 1.22, 0.00 | 38–72, 7.98, 50.91 |
| afdb 08455 | 60–60, 0.00, 0.00 | 44–74, 5.86, 30.51 |
| mitdb 201 | 57–62, 1.94, 0.00 | 36–73, 9.82, 52.00 |
| mitdb 202 | 55–62, 1.99, 0.00 | 36–75, 7.62, 32.79 |
| mitdb 219 (held out) | 36–79, 10.22, 39.29 | 49–74, 5.33, 30.77 |

*Table B.1. Unrounded melody statistics of the 14 headline clips and record 219.*

| Measure | Normal median | AFib median |
|---|---|---|
| RMSSD (ms) | 17.8 | 134.9 |
| Notes | 39 | 61 |
| Pitch SD (semitones) | 1.22 | 8.52 |
| % chromatic | 0.0 | 52.0 |
| Valence | 0.93 | −0.51 |
| Arousal | −0.81 | +0.45 |

*Table B.2. Medians of the 14 clips (computed for this appendix; seven recordings per group).*

---

## Appendix C. Reproducing the results

From `README.md` §9 and `project_description.md` §17; **not run for this report** (Chapter 7). Reference run: Python 3.14.4, FluidSynth 2.4.8, FluidR3 GM soundfont.

```
sudo apt install fluidsynth fluid-soundfont-gm
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
jupyter notebook sonifying_the_heart.ipynb
```

- **Windows.** Set `ECGMUSIC_SOUNDFONT` to a General MIDI soundfont; remove `essentia-tensorflow` from `requirements.txt` if only the notebook is wanted (Table 11.3).
- **Switches (cell 4, off by default).** `RENDER_AUDIO` renders WAV files; `BUILD_ALL` composes all 14 pieces; `BUILD_STUDY` builds the study set (needs `ffmpeg`). All off: one record, about 40 seconds. All on: about four minutes (241 s on 9 October).
- **One record.** `clips = record_clips('04043', 'afdb')`, `piece = compose(clips['AFIB'])`, `save(piece, clips['AFIB'], 'my_piece')`.
- **Own ECG file** (XQRS finds the beats): `signal, fs = load_signal('my_ecg.csv', fs=250)`, `clip = clip_from_signal(signal, fs, start=0, duration=30)`, then `compose` and `save`. Output goes to `output/analysis/<name>/`, kept out of version control (personal health data; Section 13.5.2).
- **Study set.** All switches on; writes `clip_01.mp3` to `clip_16.mp3` and `KEY.csv` (seed 20261008) to `output/listening_study/`. Never show `KEY.csv` to a participant.
- **What to compare.** `examples_summary.csv` against Tables 3.4 to 5.3 and 8.1, and `record219_excluded.csv` against Table 10.1: reproduced exactly on 8 and 9 October. `essentia_results.csv` (Tables 9.1, 9.2) and `music2emo_results.csv` (Table 9.3) were not re-run and are not in the repository; music2emo needs its own environment (about 2.3 GB; `README.md` §9.7).

---

## Appendix D. Guide to the notebook

`sonifying_the_heart.ipynb` has 62 cells (0-based). 0–4: overview, imports, switches. 5–6: all parameters. 7–14: `Clip`, annotations, window selection, beat detection. 15–18: record 04043. 19–26: melody. 27–29: emotion model. 30–32: arrangement. 33–36: MIDI, rendering, score plot. 37–43: `Piece`, `compose`, `save`. 44–49: `build_examples`, results, circumplex. 50–52: record 219. 53–58: study set and rating analysis. 59–61: summary and gallery (`BUILD_GALLERY`).

---

## Appendix E. The Essentia column error, in detail

The first implementation always took the first output column of each Essentia mood classifier (Section 11.2.3). That is correct for *happy* and *aggressive* but gave the complement for *sad* and *relaxed*; the saved values were corrected exactly (`sad = 1 - sad_saved`, likewise relaxed). `MOOD_COLUMNS` now names the right column; its module, `ecgmusic/essentia_models.py`, survives in version control history at `aff587b`. The DEAM regressor needed no change. Withdrawn: "every clip's strongest mood is sad" ("relaxed" is the strongest of all 28 renders) and "the arrangement lowers the normal pieces' sadness by about 70%" (the normal arrangements have sad 0.90–0.93). Unchanged: AFib melodies sound livelier than normal ones (true on all six measures in all seven recordings, 42 of 42) and the three-way comparison (Table 9.5). Tables 9.1 and 9.2 hold corrected values; earlier project documents do not.

---

## Appendix F. Glossary

- **AFib**: atrial fibrillation.
- **Arousal, valence**: calm-to-energetic and unpleasant-to-pleasant axes of the circumplex (Russell's emotion model).
- **Chromatic**: all 12 semitones; here, notes outside the pentatonic scale.
- **Consonant / tense / chaotic**: the three chord tiers (Chapter 5).
- **Deviation**: a beat's proportional difference from the recent mean R-R interval (Chapter 4).
- **HRV**: heart-rate variability.
- **LUFS / LU**: loudness on the EBU R128 scale; LU is a difference in LUFS.
- **MIDI velocity**: loudness of a MIDI note, 0–127.
- **Pedal tone**: one note held while the harmony changes beneath it.
- **Pentatonic scale**: a five-note scale; here C D E G A.
- **R-peak / R-R interval**: the spike of each heartbeat, and the time between spikes.
- **RMSSD**: root mean square of successive R-R differences (Section 2.1.3).
- **RSA**: respiratory sinus arrhythmia.
- **Sonification**: use of non-speech sound to convey information.
- **Tritone**: an interval of six semitones.
- **XQRS**: the R-peak detector in `wfdb`.

---

## Appendix G. Figures and files used in this report

All figures are existing project outputs (in `report/figures/`); none was drawn for this report.

- **2.1** `fig_ecg_beats_04043.png` (cell 17); **3.1** `fig_ecg_gallery_04043_N.png`, `fig_ecg_gallery_04043_AFIB.png` (`output/gallery/ecg/`); **4.1** `fig_melody_04043.png` (cell 26).
- **5.1, 5.2** `fig_score_04043_N.png`, `fig_score_04043_AFIB.png` (cells 41, 42); **8.1** `fig_circumplex_14clips.png` (cell 48).
- **10.1, 10.2** `fig_score_219_N.png`, `fig_score_219_AFIB.png`; **10.3** `fig_score_08455_AFIB.png`; **10.4** `fig_ecg_gallery_08455_AFIB.png`; **10.5** `fig_score_201_N.png`.

Score plots are `output/examples/<record>_<label>/score.png`. `fig_ecg_219_N.png`, `fig_ecg_04015_N.png` and `fig_score_201_AFIB.png` are in the folder but unused. Figure 1.1 is a text diagram. Planned figures needing new computation (spectrograms, ROC curves, ablation plots, a deviation-to-pitch curve) were not made; Table 4.2 gives the rule's values instead.
