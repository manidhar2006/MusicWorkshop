# 3. Data and heartbeat extraction

Code: sections 2–3 of `sonifying_the_heart.ipynb`.

## 3.1 The two databases

Both databases come from PhysioNet, the open archive of physiological recordings maintained by MIT [Goldberger2000]. Table 3.1 compares them.

| | MIT-BIH Atrial Fibrillation Database (`afdb`) | MIT-BIH Arrhythmia Database (`mitdb`) |
|---|---|---|
| Content | 25 recordings of about 10 hours; 23 include the ECG signal | 48 half-hour excerpts from 47 people |
| People | Adults with atrial fibrillation, mostly paroxysmal (it comes and goes). No age or sex published | 25 men aged 32–89 and 22 women aged 23–89; about 60% inpatients |
| Origin | Beth Israel Hospital, Boston, 1983 | Beth Israel Hospital Arrhythmia Laboratory, Boston, 1975–1979 |
| How recordings were chosen | People with AFib | 23 at random from 4,000 24-hour recordings; 25 chosen for rare but clinically important arrhythmias |
| Signal | 2 leads, 250 Hz, 12-bit, about 0.1–40 Hz bandwidth | 2 leads, 360 Hz, 11-bit |
| Heartbeat marks | `.qrs` file from an automatic detector, **not corrected by hand** | Inside `.atr`, checked by two or more cardiologists |
| Rhythm labels | `.atr` file, by experts: `N` (normal), `AFIB`, `AFL` (flutter), `J` (junctional) | `+` marks inside `.atr`: `N`, `AFIB` and many others |
| Licence | Open Data Commons Attribution 1.0 | Open Data Commons Attribution 1.0 |

*Table 3.1. The two databases. Sources: [MoodyMark1983] for `afdb`, [MoodyMark2001] for `mitdb`, and the databases' PhysioNet pages as recorded in `project_description.md` §6.1.*

The "Heartbeat marks" row causes the data-quality problem described in Section 3.4.

## 3.2 Why normal rhythm against atrial fibrillation

These databases let us compare a person with themselves: In `afdb`, 21 of the 23 recordings that include a signal have at least 30 seconds of normal rhythm *and* at least 30 seconds of AFib; in `mitdb` only 3 of the 48 records do: 201, 202 and 219. 

## 3.3 Stage 1 and Stage 2: from recording to heartbeats

Records are **streamed** from PhysioNet with the `pn_dir` option of the `wfdb` library, fetching only the annotations and the 30-second windows used (a few hundred kilobytes per record; the full databases are `afdb` about 625 MB, `mitdb` about 95 MB). `load_annotations` returns each record's heartbeat sample positions, rhythm intervals (start sample, end sample, label) and sampling rate. For `afdb`, beats come from the `.qrs` file and rhythm labels from the `.atr` file, where each label applies until the next. For `mitdb`, the `.atr` file mixes beat and rhythm-change marks: the code keeps every annotation whose symbol is one of `NLRBAJSVrFejnE/fQ` as a heartbeat and reads `+` as a rhythm change.

For recordings without annotations, `detect_beats` runs the **XQRS** detector from `wfdb`, and `clip_from_signal` cuts a window and finds its beats (at least 5 seconds of signal and 6 detected beats are needed). This path is not used for any of the 14 clips; it exists for a person's own recording (Chapter 13). We checked XQRS on record 04043 with its annotations hidden (Table 3.2).

| Window | Beats | Mean R-R | RMSSD |
|---|---|---|---|
| First 30 s, XQRS | 53 | 559 ms | 14.2 ms |
| First 30 s, database annotations | 54 | 559 ms | 13.8 ms |
| 30 s from 1070 s, inside AFib, XQRS | not recorded | not recorded | 205.8 ms |

*Table 3.2. XQRS against the database annotations on record 04043. The notebook reports the first two rows, and `project_description.md` §7.1 the third. The beat count and mean R-R for the third row are not recorded in the project's documents.*

XQRS agrees with the annotations to within one beat, with the same mean interval and an RMSSD 0.4 ms different; this is one window, not a validation.

## 3.4 Choosing the 30-second clips

### 3.4.1 The procedure

For each recording, one clip is cut from an expert-labelled normal stretch and one from an AFib stretch (`choose_window`, notebook cell 12).

1. For every stretch carrying the wanted label that is at least 30 s long, try up to **5 evenly spaced candidate windows** of 30 s inside it.
2. Discard a candidate that holds fewer than 5 R-R intervals.
3. Score each remaining candidate. For **normal** rhythm the score is the RMSSD, and the *lowest* wins (the steadiest window). For **AFib** the score is the number of detected beats, and the *highest* wins (the best-detected window).
4. Keep the best candidate over all qualifying stretches of the recording.

Parameters (cell 6): `CLIP_SECONDS = 30`, `CANDIDATE_WINDOWS = 5`, `MIN_INTERVALS_PER_WINDOW = 5`, `SELECTION = {"N": "steadiest", "AFIB": "most_beats"}`.

### 3.4.2 Why not simply take the first 30 seconds

The first version took the first 30 seconds of each labelled stretch. On five `afdb` records this contradicted the labels: for two records the clip labelled *normal* had a *higher* RMSSD than the clip labelled AFib. The clearest case was record 04015, where the first normal window had an RMSSD of 199 ms against 105 ms for AFib (Progress.md, 25 September 2026).

The cause is the "Heartbeat marks" row of Table 3.1: `afdb`'s marks come from an automatic detector never corrected by hand, and in places they jitter inside normal stretches. The ECG shows a steady rhythm but the *marks* are displaced, so the computed R-R intervals fluctuate: the irregularity was in the annotation, not the heart. The fix was to let the data choose: the steadiest window is the one least affected by displaced marks. After this change the normal clips had RMSSD 7.6–18.6 ms for the five `afdb` records, against 99.9–141.9 ms for AFib.

### 3.4.3 What the selection rule does to the results

The rule is asymmetric on purpose. For normal rhythm it picks the *least* variable candidate. For AFib it picks the *most beats*, not the most irregular candidate, to avoid windows where the detector missed beats, which would inflate the intervals. The rule nonetheless **favours separation**, and we did not measure what a different rule (a random or first window) would give, so the gap reported in Chapter 8 is partly a product of it (Chapter 13).

### 3.4.4 The recordings used

| Database | Records | People |
|---|---|---|
| `afdb` | 04015, 04043, 04126, 06995, 08455 | 5 |
| `mitdb` | 201, 202 | 1 |

*Table 3.3. The seven recordings, 14 clips and six people.*

PhysioNet's header for record 202 states that it was taken from the same analog tape as record 201, both from a 68-year-old man, so the seven recordings come from **six people** (a correction of 1 October 2026, Chapter 11); comparisons are per *recording*. His header lists digoxin, a diuretic, propranolol and potassium chloride; propranolol (a beta-blocker) and digoxin both slow the heart. His normal clips run at 50–56 beats per minute, against 79–108 for the five `afdb` clips (Table 3.4), a drug confound that cannot be separated from rhythm in this data.

### 3.4.5 Record 219, held out

`mitdb` record 219 also has 30 seconds of both rhythms but is **not** in the headline experiment. Even its steadiest window labelled normal has an RMSSD of 270.6 ms, higher than its AFib clip at 145.9 ms. Its annotations show 133 non-conducted P-waves in the half hour: atrial beats blocked before they reach the ventricles, a genuine irregularity that the label "normal" does not capture. Holding 219 out was decided on seeing these numbers, so it is a post-hoc exclusion; it does not favour the project's claim, since 219's clips behave *opposite* to the others. Its numbers are in `output/record219_excluded.csv` and Chapter 10; it is the hidden control of Chapter 12.

## 3.5 The resulting clips

Table 3.4 gives the heartbeat-stage properties of the 14 clips, from `output/examples_summary.csv`. Heart rate is 60 divided by the mean R-R interval in seconds.

| Recording | Rhythm | Mean R-R (ms) | Heart rate (bpm) | RMSSD (ms) | RMSSD ÷ mean R-R |
|---|---|---|---|---|---|
| afdb 04015 | normal | 747 | 80 | 7.6 | 1.0% |
| afdb 04015 | AFib | 437 | 137 | 126.1 | 28.9% |
| afdb 04043 | normal | 557 | 108 | 8.5 | 1.5% |
| afdb 04043 | AFib | 468 | 128 | 134.9 | 28.8% |
| afdb 04126 | normal | 757 | 79 | 18.6 | 2.5% |
| afdb 04126 | AFib | 375 | 160 | 141.9 | 37.8% |
| afdb 06995 | normal | 723 | 83 | 17.8 | 2.5% |
| afdb 06995 | AFib | 537 | 112 | 122.8 | 22.9% |
| afdb 08455 | normal | 762 | 79 | 8.3 | 1.1% |
| afdb 08455 | AFib | 493 | 122 | 99.9 | 20.3% |
| mitdb 201 | normal | 1202 | 50 | 64.1 | 5.3% |
| mitdb 201 | AFib | 595 | 101 | 194.3 | 32.7% |
| mitdb 202 | normal | 1066 | 56 | 37.4 | 3.5% |
| mitdb 202 | AFib | 481 | 125 | 146.9 | 30.5% |

*Table 3.4. Heartbeat-stage properties of the 14 clips. The last column is our own arithmetic on the two before it (rounded mean R-R, so ±0.1 percentage point).*

Three observations follow.

1. **The two rhythms are well separated.** In every recording the AFib clip has 3.0 to 16.6 times the RMSSD of the normal clip (3.0 for record 201, 16.6 for 04015); the "3–17 times" quoted elsewhere. Relative to mean R-R, the normal clips lie between 1.0% and 5.3% and the AFib clips between 20.3% and 37.8%; the melody rule works on proportional deviation from a recent mean (Chapter 4).
2. **Heart rate differs too.** In every recording the AFib clip is also the faster one, 101–160 beats per minute against 50–108, so rhythm and rate are confounded. This is the likely reason the pretrained models, which hear tempo, disagree with ours (Chapter 9); our model ignores tempo (Chapter 6).
3. **The clips are short.** Thirty seconds holds 24 to 79 notes (Chapter 8), short by HRV-research standards (Chapter 2); RMSSD values should not be read against published normal ranges.

![Figure 3.1a](../figures/fig_ecg_gallery_04043_N.png)

![Figure 3.1b](../figures/fig_ecg_gallery_04043_AFIB.png)

*Figure 3.1. Record 04043. Top of each pair: the full 30 s with every beat marked. Bottom: the first 8 s enlarged, with the gap between consecutive beats in milliseconds. In the normal clip the printed gaps run from 544 to 564 ms. In the AFib clip they run from 380 to 580 ms. From `output/gallery/ecg/`, produced by the notebook's gallery appendix.*

## 3.6 Limits of the data stage

- **Unaudited marks.** Clip selection avoids most but not all glitches in `afdb`'s marks; `project_description.md` §15 records baseline wander in the AFib clip of record 04126, and Chapter 10 a problem in the 08455 AFib clip.
- **Small and specific population.** Five `afdb` recordings and two `mitdb` recordings of one man, all adult cardiac patients from one hospital in 1975–1983, with no emotion data: they can show that the music follows the heart's *rhythm*, not anyone's *feelings*.
- **First ECG lead only** (channel 0); the second lead was not examined.
- **Only 5 of the 21 eligible `afdb` records** are used (Chapter 13).
