# 7. Experimental protocol

No new experiment was run for this report; everything described here was run by the project beforehand.

## 7.1 Research questions

The project's four questions (project description §3) are in Table 7.1.

| | Question | Where addressed |
|---|---|---|
| RQ1 | **Audibility.** Does a steady heart produce clearly different music from an irregular one? | Chapters 4, 5 and 8 (structure of the music); Chapter 12 (a listener test, designed but not run) |
| RQ2 | **Consistency.** Does the emotion read from the music move consistently with the heart's rhythm? | Chapter 8 |
| RQ3 | **Agreement.** Do independent music-emotion models hear the same emotion? | Chapter 9 |
| RQ4 | **Validity.** Does the emotion read from the music match how the person felt? | Not tested (Chapter 13) |

*Table 7.1. The research questions.*

RQ1 is answered for the music's *structure* and left open for human perception.

**Hypotheses were not pre-registered.** The model's ranges and clip selection were set with these clips in view (Sections 3.4.3 and 6.7.1), so "7 of 7" is not a test of a prediction.

## 7.2 The unit of comparison

The comparison is **within-recording**: each of the seven recordings gives one normal and one AFib clip, and we take the difference.

1. **The unit is the recording, not the person.** Records 201 and 202 come from the same man (Chapter 3), so the seven recordings represent six people. "7 of 7" counts recordings, and the two `mitdb` recordings are not independent.
2. **The comparison holds the person constant,** so a difference is attributable to the rhythm, except that the AFib clip is also the faster one (Chapter 3) and the clips come from different times.
3. **The sample is small.** The report uses counts and ranges and no significance tests, because the recordings are few, two are not independent, and the selection and ranges were fitted with the clips in view. (As arithmetic only: 7 of 7 in a stated direction by independent coin flips has probability 1 in 128, or 0.8%. This is not evidence.)

## 7.3 Procedure for each clip

1. **Select the clip:** the steadiest 30 s window in a normal stretch, and the best-detected 30 s window in an AFib stretch (Chapter 3).
2. **Find the heartbeats,** from the database annotations (Chapter 3).
3. **Compute** the R-R intervals, the mean R-R and the RMSSD (Chapter 3).
4. **Make the melody:** one note per heartbeat, with pitch from the deviation rule (Chapter 4).
5. **Estimate the emotion** from the melody with our model (Chapter 6).
6. **Build the arrangement:** string harmony with tension tiers, drum pulse, and the melody instrument chosen from the estimated emotion (Chapter 5).
7. **Write** `melody.mid` (plain piano), `arrangement.mid` and the score plot, and render both to audio when FluidSynth is available (Chapter 5).
8. **Run the pretrained models** (Chapter 9): Essentia on the melody and arrangement renders, music2emo on the melody render.

Each of the 14 clips went through these steps (record 219 too, but it is kept apart, Chapter 10), with the same code and parameters and nothing tuned per clip (notebook cell 6).

## 7.4 What was measured

| Stage | Measures | Saved in |
|---|---|---|
| Heartbeats | Mean R-R (ms), RMSSD (ms), number of beats | `output/examples_summary.csv` |
| Melody | Notes, lowest and highest pitch, pitch standard deviation, share of chromatic notes | `output/examples_summary.csv` |
| Harmony | Number of consonant, tense and chaotic chords | `output/examples_summary.csv` |
| Our emotion model | Valence, arousal, quadrant, instrument | `output/examples_summary.csv` |
| Essentia | Happy, sad, relaxed, aggressive (probabilities); valence and arousal (1–9). Plain melody and arrangement | `output/essentia_results.csv` (see 7.6: not present in the repository) |
| music2emo | Valence and arousal (1–9), mood and theme tags. Plain melody | `output/music2emo_results.csv` (see 7.6: not present in the repository) |

*Table 7.2. Measures per clip.*

## 7.5 How results are compared

### 7.5.1 Within a model

For the music's structure and our own model, we use the AFib-minus-normal difference per recording and counts of recordings in each direction.

### 7.5.2 Between models

The three emotion estimates are on different scales: −1 to 1 for ours, 1 to 9 for Essentia's regressor and music2emo, and probabilities for the Essentia mood classifiers. The comparison is therefore about **direction**: for each recording and model, is the AFib piece higher or lower than the same recording's normal piece, on valence and on arousal (Chapter 9)? Agreement in direction shows that two models respond to the same change, not that they place the music in the same region.

### 7.5.3 What is not compared

Not done: comparing the emotion estimate with HRV statistics directly, measuring how well any feature classifies normal against AFib, and varying any parameter (Chapter 13).

## 7.6 Where the numbers come from, and what was re-run

| Result | Produced by | Verified by re-run |
|---|---|---|
| Heartbeat, melody, harmony and our model's emotion (14 clips) | First implementation, 25 September to 1 October 2026 | **Yes.** The rewritten code reproduced every valence, arousal and chord count exactly on 8 October 2026, and again in a full run with audio and in a clean rebuild on 9 October 2026 |
| Record 219 | First implementation; regenerated by the rewrite | **Yes** (reproduced exactly) |
| Essentia (28 renders) | First implementation; "sad" and "relaxed" corrected on 1 October 2026 | **No.** Not re-run since the rewrite |
| music2emo (14 renders) | First implementation | **No.** Not re-run since the rewrite |

*Table 7.3. Provenance of results.*

- **The code was rewritten from scratch** after the first implementation, with the same rules and parameters, and later consolidated into one notebook (Chapter 11). The reproduction shows that these rules produced the numbers, not that they are right. The rebuild on 9 October matched the previous build byte for byte (tables, MIDI files, score images).
- **The Essentia correction** (the reversed "sad" and "relaxed" columns) is described in Section 9.1 and Chapter 11. The DEAM valence and arousal values were checked and were already correct.

**Reference environment.** Python 3.14.4 with the versions pinned in `requirements.txt` (numpy 2.5.3, scipy 1.18.1, wfdb 4.3.1, pretty_midi 0.2.11.post0, matplotlib 3.11.2), FluidSynth 2.4.8 and the FluidR3 General MIDI soundfont.

**This machine.** The report machine (Windows) has no FluidSynth, `wfdb` or Essentia; nothing was re-run, and every number is read from saved outputs and project documents.

## 7.7 Threats to validity

| Threat | Effect | Where discussed |
|---|---|---|
| **Clip selection favours separation** (steadiest normal window) | The gap between normal and AFib is larger than a random window would give | 3.4.3, 13 |
| **Model ranges and chord thresholds fitted on the scored clips** | The 7-of-7 and 6-of-7 results are not an out-of-sample test | 5.1.3, 6.7.1, 13 |
| **Rhythm and heart rate are confounded** (AFib clips are faster) | A model or listener that hears tempo cannot separate it from irregularity | 3.5, 6.4, 9 |
| **Records 201 and 202 are one man, on drugs that slow the heart** | Fewer than seven independent comparisons; normal clips at 50–56 bpm | 3.4.4, 10 |
| **Unaudited `afdb` beat marks** | Some irregularity may belong to the annotation, not the heart | 3.4.2, 3.6, 10 |
| **Held-out record 219 removed after inspection** | A post-hoc exclusion | 3.4.5, 10 |
| **Pretrained models used outside their training domain** | Their disagreement may reflect unfamiliar music, not meaningful differences | 9, 13 |
| **Arrangement results are partly circular** (our model chooses the instrument) | Models listening to the arrangement partly hear our model's choice | 5.3, 9 |
| **Cross-model numbers not re-run** | They may not reproduce | 7.6, 9 |
| **Small number of recordings** | Wide uncertainty on every count | 7.2, 13 |
| **Thirty-second clips** | Short by HRV-research standards | 3.5, 13 |
| **No human listener** | Everything is a measurement of the system's own output | 12, 13 |

*Table 7.4. Threats to validity.*

None was addressed by a new experiment (see Chapter 13).

---

**Sources.** `project_description.md` §3, §10 and §11.2–§11.3; `README.md` §7; `Progress.md` (1, 8 and 9 October 2026); `Plan.md` §3. The two Essentia and music2emo result files were confirmed absent from `output/` on 30 November 2026. The 1-in-128 figure is the only number newly computed.
