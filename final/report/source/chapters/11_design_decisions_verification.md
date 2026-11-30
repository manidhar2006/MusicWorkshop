# 11. Design decisions, bugs found and verification

## 11.1 The decisions that shaped the project

| Date (2026) | Decision | Reason | Effect |
|---|---|---|---|
| 24 Sep | Stream records from PhysioNet; write a parallel downloader for full downloads | PhysioNet allows about 20 KB/s per connection and `wfdb` opens only two | No download needed to run the project |
| 25 Sep | Choose the steadiest normal window and the best-detected AFib window | First-30-seconds clips gave two "normal" clips more irregular than AFib | Normal 7.6–18.6 ms against AFib 99.9–141.9 ms (Section 3.4) |
| 25 Sep | Read note loudness as the local ECG maximum within ±5 samples | Beat marks can sit a few samples off the apex | See also Section 10.2.2 |
| 25 Sep | Normalise audio to an 85% peak | Raw renders peaked at about 5% | Audible levels (Section 5.4.2) |
| 25 Sep | Exclude `mitdb` 219 from the headline table | Its "normal" clip was more irregular than its AFib clip | A case study (Section 10.1) |
| 1 Oct | Add the three-part arrangement | Harmony and pulse make it music, not a tone sequence | Chapter 5 |
| 1 Oct | Build a rule-based emotion model, leaving out tempo and loudness | Music-emotion cues; tempo varies more between people than between rhythms | Chapter 6 |
| 1 Oct | Use Essentia and music2emo as cross-checks only | They are trained on other music | Chapter 9 |
| 1 Oct | Report comparisons per recording; six people, not seven | Record 202 is from the same tape as 201 | Section 3.4.4 |
| 1 Oct | Rewrite the code from scratch, running nothing | The machine was low on compute | See Section 11.1 below |
| 8 Oct | Choose the listening study as the main next step; drop the EEG direction | The central claim had never been tested on a listener; EEG sonification is a crowded field | Chapter 12 |
| 9 Oct | Consolidate everything into one notebook | A single self-contained workflow was wanted | `sonifying_the_heart.ipynb` |
| 9 Oct | Match the study clips for loudness at −23 LUFS | Peak normalisation left AFib clips louder | Section 11.2.5 |

*Table 11.1. Design decisions (from `Progress.md`).*

The 1 October unrun rewrite was "a serious unverified risk for a week" (`Plan.md`); the first run on 8 October reproduced every published number.

## 11.2 Defects found and how each was handled

### 11.2.1 Clip selection (25 September)

Five records contradicted their labels in the first 30 seconds (04015: 199 ms for "normal" against 105 ms for AFib), because `afdb` beat marks are unaudited (Section 3.4).

### 11.2.2 Two melody bugs (1 October)

Faster beats went down, and downward "pentatonic" steps were mirrored (B♭ and A♭ instead of A, G, E, D). A **regression check** showed RMSSD, note counts, chromatic share and quadrants identical, only pitches changed.

### 11.2.3 The inverted Essentia columns (1 October)

Each Essentia mood classifier outputs two probabilities in a model-specific order (e.g. `non_sad, sad`) and the code always read the first, so "sad" and "relaxed" were read as *not sad* and *not relaxed*. `MOOD_COLUMNS` now names the right column and saved results were corrected as 1 minus the saved value (exact, as the outputs sum to 1). The DEAM regressor was already correct (Chapter 9 unchanged). **Withdrawn:** "every clip's strongest mood is sad" and "the arrangement lowers the normal pieces' sadness by about 70%"; the corrected finding is that "relaxed" is the strongest mood of every render.

### 11.2.4 People counted wrongly (1 October)

Record 202 is from the same analog tape as 201, so the seven recordings are six people (Section 3.4.4). Two smaller corrections: record 201's AFib clip at 101 bpm is slower than record 04043's normal clip at 108 bpm (Section 6.4), and it is the *standard deviation* of a normal melody's pitches, not their distance from the average, that is at most 2 semitones.

### 11.2.5 Defects found when the code was first run (8–9 October)

- **Environment:** rebuilt under Python 3.14.4 (3.12 had vanished).
- **Record 219 composed but never saved,** so the study builder silently produced a **14-clip** set instead of 16, dropping the hidden control. Both now saved.
- **A search-and-replace flipped a fallback** (`False` to `True` in `if RENDER_AUDIO and shutil.which(...) is None:`), caught before the run; the study key lost its model columns; a gallery plot title collided with gap labels.
- **A loudness confound.** The AFib clips were louder by +1.2 LU on average (EBU R128), with a 5.8 LU spread across the 16, because a faster heart packs more notes into 30 seconds, and louder music is rated as more energetic. Every clip is now matched to −23 LUFS with a single gain; afterwards the condition difference was −0.03 LU and the spread 0.10 LU (loudest peak −3.7 dBFS).
- **A bug inside that fix:** downmixing to mono after measuring left a spread of about 2.3 LU; `-ac 1` is an *output* option and did nothing, so the downmix must be in the filter graph (`aformat=channel_layouts=mono,ebur128`).

## 11.3 How the results were verified

| Check | Result | What it establishes |
|---|---|---|
| Rewritten code against the first implementation, 14 clips | Every valence, arousal and chord count matched exactly, 8 October | The rules in this report are the rules that produced the numbers |
| Repeated in a full run with audio | Matched exactly, 9 October | Same, with audio on |
| Clean rebuild after deleting `output/` | Tables, MIDI files and score images matched the previous build byte for byte, 9 October | The pipeline is deterministic, down to matplotlib's PNG output |
| Record 219 regenerated | Matched (RMSSD 270.6 ms against 145.9 ms; chords 3/2/2 against 9/1/0; verdicts inverted) | The held-out record behaves as recorded |
| XQRS against the annotations on record 04043 | 53 beats against 54; RMSSD 14.2 ms against 13.8 ms | The annotation-free route is plausible on one clean window (Table 3.2) |
| Mix levels on record 04043 | Strings 7–9 dB, pulse 12–17 dB below the melody | The balance on one record (Section 5.4.3) |
| Regression check after the two melody fixes | Only the pitches changed | The fixes were confined to their targets |
| Study clips after loudness matching | −23.42 LUFS (normal) against −23.45 (AFib); spread 0.10 LU; 31.7–32.6 s each, 8.6 minutes in total; 8 normal, 8 AFib, both 219 clips present | The study set is level-matched and complete |
| Analysis code on synthetic listeners | Ran, in both the per-listener and the Google Forms export shapes | The code runs. The numbers it printed were invented and deleted |
| This report's recomputation of valence (Section 6.5) | All 16 clips within 0.005 | The equations in Chapter 6 are the ones that produced the saved valences |

*Table 11.2. Verification. The last row is from this report; the rest from `Progress.md` and `Plan.md`.*

Reproduction shows the code matches the document, not that the model is right; there are no automated tests.

## 11.4 Defects still open

| Issue | Where | Effect |
|---|---|---|
| The soundfont path defaults to a Linux location | Cell 6 (`SOUNDFONT`) | Audio rendering fails on Windows unless `ECGMUSIC_SOUNDFONT` is set |
| `requirements.txt` pins `essentia-tensorflow` | `requirements.txt` | No Windows wheel; install fails there |
| The running mean includes the current interval, though documents say "the last five" | Cell 20, `running_means` | Wording only; the code is consistent with the results (Section 4.3.1) |
| `descriptors()` returns NaN on an empty note list | Cell 28 | Guarded only upstream: `compose` raises on an empty melody, and clip selection requires at least 5 intervals |
| Gallery images for 08455 have a mis-scaled lower panel and a title collision | Gallery appendix | Presentation only (Section 10.2.3) |
| Beat marks in record 08455 sit off the R apex | Data | Possibly adds noise to the AFib intervals (Section 10.2.2) |
| No automated tests | Notebook | See above |
| Emotion-model ranges and chord thresholds fitted on the scored clips | Cells 6, 28, 31 | No held-out test (Section 6.7.1) |
| Essentia and music2emo results not re-run | Results | Chapter 9 |
| Older documents carry uncorrected Essentia numbers and name files that no longer exist | `sprints/`, older log entries | Listed in `Progress.md` as known issues |

*Table 11.3. Open defects. The first four rows are from `PLAN.md` §2; the two 08455 rows from this report's reading of the images.*

## 11.5 What the history shows about the method

The data contradicted expectations three times (Sections 11.2.1, 10.1, 11.2.5), each time changing the method; most verification is reproduction, not validation.

---

**Source check.** From `Progress.md`, `Plan.md` §2 and §4, and notebook cells 6, 20 and 28 (Table 11.3 rows one, three, four); other rows unchecked. No experiment was run.
