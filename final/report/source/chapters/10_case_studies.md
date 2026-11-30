# 10. Case studies

Three cases show what the pipeline does when the data is not clean: record 219, where "normal" is not a steady rhythm (10.1); the AFib clip of record 08455, where the irregularity is mild and the beat marks are unusual (10.2); and records 201 and 202, one man on heart-slowing drugs (10.3). All numbers in this chapter are saved outputs of earlier runs and were not re-run with the current code.

## 10.1 Record 219: the clip the label calls normal

### 10.1.1 What was found

`mitdb` record 219 has 30 seconds of both rhythms. It was held out of the headline table because the steadiest window in its "normal" stretches was *more* irregular than its AFib clip (Section 3.4.5). Table 10.1 gives both clips, from the same code as the other 14.

| | 219 "normal" (label N) | 219 AFib |
|---|---|---|
| Mean R-R | 1039 ms (58 bpm) | 760 ms (79 bpm) |
| RMSSD | **270.6 ms** | 145.9 ms |
| RMSSD ÷ mean R-R | 26.0% | 19.2% |
| Notes | 28 | 39 |
| Pitch range, SD | 36–79 (C2–G5), 10.2 semitones | 49–74 (C♯3–D5), 5.3 semitones |
| Notes off the scale | 39% | 31% |
| Chords (consonant / tense / chaotic) | 3 / 2 / 2 | 9 / 1 / 0 |
| Valence, arousal | −0.34, +0.90 | +0.09, −0.08 |
| Quadrant, instrument | tense / anxious, distortion guitar | calm / relaxed, nylon guitar |

*Table 10.1. Record 219, from `output/record219_excluded.csv`. Mean R-R and the relative RMSSD follow Section 3.5.*

The label and the pipeline disagree on every line: the "normal" clip has twice the RMSSD, a wider pitch range, more chromatic notes and sourer harmony, and reads as tense, while the AFib clip is read as calm. This reverses all 14 headline recordings.

### 10.1.2 Why

The database annotations record **133 non-conducted P-waves** in the half hour: atrial beats blocked before the ventricles, so no QRS complex follows and the spanning R-R interval is long. The label "normal" describes the underlying rhythm, not that every beat conducts. In Figure 10.1 the deviations at the long pauses are roughly +55%, +33%, +59% and +36% at about 11.7, 13.3, 20 and 21.6 seconds, with a run of early beats of around −25% between them (approximate).

![Figure 10.1](../figures/fig_score_219_N.png)

*Figure 10.1. The 219 clip labelled normal (RMSSD 270.6 ms): long pauses push the melody to C2, early beats lift it above C5, and the chords turn tense and chaotic. From `output/examples/219_N/score.png`.*

![Figure 10.2](../figures/fig_score_219_AFIB.png)

*Figure 10.2. The 219 clip labelled AFib (RMSSD 145.9 ms): deviations mostly inside or near the ±12% lines, and chords mostly consonant (9 of 10). From `output/examples/219_AFIB/score.png`.*

### 10.1.3 What this does and does not show

The project documents say the pipeline "caught a mislabelled record", "independently at every stage". Four qualifications:

- **The label is not necessarily wrong.** The pipeline measures timing only (Section 6.6), so it can show where timing and label disagree, not judge the label.
- **"Independently at every stage" is one fact seen several times:** RMSSD, melody, harmony and emotion all derive from the same R-R intervals (Section 6.6).
- **The cross-model reversal is unverified.** The project description says Essentia hears the 219 AFib piece as *less* energetic than the normal one, and that music2emo reverses its usual direction on both axes; these are first-implementation results (Chapter 9) with no per-clip values.
- **The exclusion is post hoc** (Section 3.4.5); 219 is kept in full.

### 10.1.4 The prediction the listening study can test

Both 219 clips are unlabelled hidden controls in the listening study (Chapter 12). If listeners rate the clip labelled *normal* as the less steady, they side with the algorithm against the label. This was predicted in advance and is untested.

## 10.2 Record 08455: the mild AFib clip

### 10.2.1 A genuinely moderate irregularity

The AFib clip of record 08455 is the mildest of the seven by every measure (Section 8.5): RMSSD 99.9 ms, relative RMSSD 20.3%, 31% off-scale notes, pitch spread 5.9 semitones and 11 of 15 chords consonant. The model puts it at the centre of the plane (valence +0.07, arousal +0.02) and, by 0.02 in arousal, calls it happy, with a marimba. A milder irregularity gives a placement nearer the middle, so the system conveys *degree*; "happy" is no finding about the heart.

![Figure 10.3](../figures/fig_score_08455_AFIB.png)

*Figure 10.3. The AFib clip of record 08455: most deviations lie within about ±20% and cross the ±12% lines only some of the time, so the melody mixes in-scale and chromatic notes. From `output/examples/08455_AFIB/score.png`.*

### 10.2.2 The beat marks sit off the R-wave apex

In both clips of record 08455 the beat marks sit in the downward deflection after the spike, not at the R-wave apex, unlike record 04043 (Figure 3.1).

![Figure 10.4](../figures/fig_ecg_gallery_08455_AFIB.png)

*Figure 10.4. The 08455 AFib clip: the red marks sit at about −0.5 mV, in the trough after each tall spike, not at the spike tops as in record 04043 (Figure 3.1); the spikes fall outside the lower panel's range, a plotting defect (Section 10.2.3). From `output/gallery/ecg/08455_AFIB_ecg.png`.*

- **A constant offset leaves the intervals unchanged** (the normal clip's printed gaps are almost constant, 760 to 776 ms), but a variable one would add irregularity; this was not measured for the AFib clip, whose gaps in the first eight seconds run from 364 to 756 ms.
- **The melody already allows for it:** amplitude is the maximum within ±5 samples of the mark (Section 4.2). Since `afdb`'s marks are unaudited (Section 3.1), this clip's irregularity is an upper estimate until the marks are checked.

### 10.2.3 A defect in the gallery images

In the 08455 gallery images (both clips), the lower panel's vertical range cuts off the ECG spikes, and in the normal clip the gap labels run into the panel title. The printed numbers are right; see Chapter 11.

## 10.3 Records 201 and 202: one man, not two

### 10.3.1 The facts

PhysioNet's header says record 202 was taken from the same analog tape as record 201: a 68-year-old man whose record lists digoxin, a diuretic, propranolol and potassium chloride. Propranolol is a beta-blocker and digoxin also slows the heart.

| | 201 normal | 201 AFib | 202 normal | 202 AFib |
|---|---|---|---|---|
| Heart rate | 50 bpm | 101 bpm | 56 bpm | 125 bpm |
| Mean R-R | 1202 ms | 595 ms | 1066 ms | 481 ms |
| RMSSD | 64.1 ms | 194.3 ms | 37.4 ms | 146.9 ms |
| RMSSD ÷ mean R-R | 5.3% | 32.7% | 3.5% | 30.5% |
| Notes | 24 | 50 | 27 | 61 |
| Notes off the scale | 0% | 52% | 0% | 33% |
| Chords (c / t / x) | 6 / 0 / 0 | 3 / 9 / 1 | 7 / 0 / 0 | 9 / 5 / 2 |
| Valence, arousal | +0.89, −0.69 | −0.58, +0.76 | +0.89, −0.65 | −0.07, +0.44 |

*Table 10.2. Records 201 and 202, from `output/examples_summary.csv`.*

### 10.3.2 Why this matters

- **Not two independent comparisons:** the seven recordings are six people, so "7 of 7" and "6 of 7" contain this man twice.
- **The normal clips are slow:** 50 and 56 beats per minute against 79–108 for the five `afdb` normal clips, plausibly a drug effect.
- **Absolute RMSSD misleads here.** The 64.1 ms of the 201 normal clip is the highest of the seven normal clips only because long intervals (mean 1202 ms) give long absolute differences. Its relative value, 5.3%, is far below any AFib clip (Figure 10.5).
- **The 202 AFib clip is near the boundary:** valence −0.07, second-closest to zero after record 08455. Record 201 is also the one recording on which music2emo agrees with the other two models in direction on both axes (Chapter 9).

![Figure 10.5](../figures/fig_score_201_N.png)

*Figure 10.5. The normal clip of record 201 (RMSSD 64.1 ms, 50 bpm): deviations within about ±7%, melody between A3 and D4, every chord consonant, beat marks on the R-wave apex. From `output/examples/201_N/score.png`.*

## 10.4 What the three cases have in common

| Case | The label or number says | The pipeline measured |
|---|---|---|
| 219 | The clip is "normal" | Highly irregular timing from blocked beats |
| 08455 AFib | The clip is "AFib" | A moderate, mostly in-scale irregularity, possibly overstated by the marks |
| 201 and 202 | Two recordings, so two comparisons | Timing from one man, with drugs that slow the heart |

*Table 10.3. Three cases.*

In each, the system reports the timing of the beats as music and knows nothing of why it is irregular, who the person is, or what the label says. The claim is not "we detect atrial fibrillation" but that the music is a way of *noticing* properties of the rhythm that a label may not carry. Three observations, one chosen after seeing the data (219), none checked with a listener.

---

**Source check.** The 133 non-conducted P-waves are from `README.md` §4 and §7 and `project_description.md` §7.4; the cross-model reversal and listener prediction from `project_description.md` §11.5 and `README.md` §8.3; the drug list from §14.1. Image observations (gaps of 760–776 ms and 364–756 ms, beat marks) are read from the images, not measured.
