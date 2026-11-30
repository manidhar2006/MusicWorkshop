# 6. Emotion model

Stage 4 reads an emotion from the music. This chapter specifies our own model; the two pretrained cross-check models are in Chapter 9. The code is in section 5 of the notebook (cell 28).

## 6.1 What the model does and does not do

The model takes the **melody notes** of a piece and returns a point on Russell's valence-arousal plane and its quadrant. It reads the music, not the ECG, and the melody only: the harmony and pulse are not inputs, because the estimate must precede the arrangement (Chapter 5). It estimates the emotion the music *expresses*, not what a listener would feel or what the person whose heart produced it felt (Chapter 2). Agreement with listeners is the question of Chapter 12; agreement with the person is not addressed (Chapter 13).

## 6.2 The three cues

The estimate is built from three cues that music psychology links to perceived emotion [Gabrielsson2010], chosen because they can be computed directly from the note list, with no audio analysis.

| Cue | Symbol | Measured as | Pushes towards |
|---|---|---|---|
| Rhythmic irregularity | $I$ | Standard deviation divided by the mean of the gaps between consecutive note onsets (the coefficient of variation) | higher arousal |
| Pitch spread | $S$ | Standard deviation of the melody's MIDI pitches, in semitones | higher arousal, lower valence |
| Consonance | $C$ | One minus the share of melody notes that are chromatic (off the pentatonic scale) | higher valence |

*Table 6.1. The three cues (`descriptors`, cell 28).*

Notes start on the beats, so $I$ is the *coefficient of variation of the R-R intervals* over the clip (clipped to 0 to 1 before normalising). $S$ is the population standard deviation of the pitches, 0 for a single-note melody and near 10 for one over three octaves. A note is chromatic when its deviation reached the 12% threshold (Chapter 4), so $C$ is the share of notes that stayed on the scale; all the normal clips have $C = 1$.

## 6.3 From cues to valence and arousal

### 6.3.1 Normalisation

Each cue is rescaled to the range 0 to 1 over a fixed interval, and clipped to that range (`_normalise`):

$$\hat{x} = \operatorname{clip}\!\left(\frac{x - \text{low}}{\text{high} - \text{low}},\ 0,\ 1\right).$$

Table 6.2 gives the three intervals.

| Cue | Low | High | Parameter |
|---|---|---|---|
| Rhythmic irregularity $I$ | 0 | 0.30 | `IRREGULARITY_RANGE` |
| Pitch spread $S$ | 0 | 11 semitones | `SPREAD_RANGE` |
| Consonance $C$ | 0.30 | 1.0 | `CONSONANCE_RANGE` |

*Table 6.2. Normalisation ranges.*

### 6.3.2 The two equations

Arousal and valence are linear combinations of the normalised cues, rescaled to the range −1 to 1:

$$\text{arousal} = 2\left(0.55\,\hat{I} + 0.45\,\hat{S} - 0.5\right),\qquad \text{valence} = 2\left(0.70\,\hat{C} + 0.30\,(1 - \hat{S}) - 0.5\right).$$

The weights are `AROUSAL_WEIGHTS = (0.55, 0.45)` and `VALENCE_WEIGHTS = (0.70, 0.30)`. Pitch spread raises arousal and lowers valence through the term $(1 - \hat{S})$. The weights in each equation sum to 1, so the result lies in $[-1, 1]$.

### 6.3.3 From the point to an emotion

The signs of valence and arousal give the quadrant, with zero counted as positive (Table 6.3), and the quadrant gives the melody instrument for the arrangement (Chapter 5).

| | arousal < 0 | arousal ≥ 0 |
|---|---|---|
| **valence ≥ 0** | calm / relaxed | happy / excited |
| **valence < 0** | sad / depressed | tense / anxious |

*Table 6.3. Quadrants.*

## 6.4 Why tempo and loudness are left out

Tempo and loudness are classic arousal cues (Table 2.2), and the model deliberately ignores both.

**Tempo** differs more between people than between rhythms in this data: the AFib clip of record 201 runs at 101 beats per minute, slower than the normal clip of record 04043 at 108. **Loudness** is rescaled within each clip (Chapter 4), so it carries no information between clips.

The cost is blindness to a cue that listeners and the pretrained models almost certainly use. In every recording the AFib clip is also the faster one (Chapter 3), so a listener hearing tempo confuses rhythm with rate; Chapter 9 argues this is likely a main reason the pretrained models disagree with ours.

## 6.5 A worked example: record 04043

The notebook computes the cues for the two clips of record 04043 (cell 29). Table 6.4 reproduces the result.

| Clip | $I$ | $S$ | $C$ | Valence | Arousal | Emotion | Instrument |
|---|---|---|---|---|---|---|---|
| Normal | 0.011 | 0.00 | 1.00 | +1.00 | −0.96 | calm / relaxed | nylon guitar |
| AFib | 0.205 | 8.52 | 0.48 | −0.51 | +0.45 | tense / anxious | distortion guitar |

*Table 6.4. Cues and outputs for the two clips of record 04043, from notebook cell 29.*

By hand, the AFib clip has $\hat{I} = 0.205 / 0.30 = 0.683$ and $\hat{S} = 8.52 / 11 = 0.775$, so arousal $= 2(0.376 + 0.349 - 0.5) = 0.45$; with $\hat{C} = (0.48 - 0.30)/0.70 = 0.257$, valence $= 2(0.70 \times 0.257 + 0.30 \times 0.225 - 0.5) = -0.51$. Both match the saved values.

Recomputing valence for all 16 clips (Table 6.5, from the pitch spread and off-scale share saved in `examples_summary.csv`) reproduces every saved valence to within 0.005, so these equations are the ones that produced the reported numbers. Arousal cannot be checked this way because $I$ is not saved.

| Recording | Rhythm | $\hat{S}$ | $\hat{C}$ | Valence |
|---|---|---|---|---|
| afdb 04015 | normal | 0.00 | 1.00 | +1.00 |
| afdb 04015 | AFib | 0.89 | 0.19 | −0.67 |
| afdb 04043 | normal | 0.00 | 1.00 | +1.00 |
| afdb 04043 | AFib | 0.78 | 0.25 | −0.51 |
| afdb 04126 | normal | 0.12 | 1.00 | +0.93 |
| afdb 04126 | AFib | 0.96 | 0.06 | −0.89 |
| afdb 06995 | normal | 0.11 | 1.00 | +0.93 |
| afdb 06995 | AFib | 0.73 | 0.27 | −0.45 |
| afdb 08455 | normal | 0.00 | 1.00 | +1.00 |
| afdb 08455 | AFib | 0.53 | 0.56 | +0.07 |
| mitdb 201 | normal | 0.18 | 1.00 | +0.89 |
| mitdb 201 | AFib | 0.89 | 0.26 | −0.58 |
| mitdb 202 | normal | 0.18 | 1.00 | +0.89 |
| mitdb 202 | AFib | 0.69 | 0.53 | −0.07 |
| mitdb 219 (held out) | normal | 0.93 | 0.44 | −0.34 |
| mitdb 219 (held out) | AFib | 0.49 | 0.56 | +0.09 |

*Table 6.5. Normalised pitch spread and consonance, computed from the saved `pitch_std` and `pct_chromatic` columns; valence is the saved value.*

## 6.6 What the model really measures

All three cues depend on the R-R intervals alone (Section 6.2; Chapter 4), so **the model's output is a deterministic function of the R-R interval sequence of the clip, and of nothing else.** Three things follow.

1. **It is a musical re-description of heart-rate variability.** This makes it transparent, but the project has not shown that the route through music adds anything beyond the variability itself (Chapter 13).
2. **It cannot tell causes of variability apart.** AFib, ectopic beats, blocked beats (record 219), healthy breathing-related variability and a noisy annotation all appear as "deviation" (Chapters 10 and 13).
3. **The two axes are not independent as the circumplex assumes,** because an irregular heart has a high coefficient of variation, many large deviations and a wide pitch spread all at once. Every normal clip falls in the lower-right quadrant and every AFib clip but one in the upper-left (Chapter 8).

## 6.7 Assumptions, structural properties and limits

### 6.7.1 The ranges were fitted on the scored clips

The ranges in Table 6.2 were calibrated on the 14 example clips (README §6.1; `project_description.md` §9.2); the procedure is not recorded. The spread bound of 11 semitones lies just above the largest observed spread (10.6, record 04126 AFib), and the consonance bound of 0.30 just below the smallest observed consonance (0.34, the same clip, 66% chromatic). The separation reported in Chapter 8 is therefore not an out-of-sample test: the 7-of-7 calm and 6-of-7 tense results mean "the model, as fitted to these clips, places them thus". The same applies to the chord thresholds (Chapter 5), and it is not recorded how the weights in 6.3.2 were chosen. How much of the separation survives on other data is unanswered (Chapter 13).

### 6.7.2 Structural properties, derived from the equations

These follow algebraically from the equations, not from new runs.

- **A melody with no chromatic notes is never negative in valence.** With $\hat{C} = 1$ the valence equation gives $1 - 0.6\hat{S}$, at least 0.4 even at the largest possible spread. So an all-in-scale clip always reads as positive, which is why all seven normal clips are calm.
- **Negative valence needs many chromatic notes.** For the spread of record 04043's AFib clip ($\hat{S} = 0.78$), valence turns negative only when $\hat{C}$ falls below about 0.62, more than about 27% chromatic notes. For the spread of record 08455's AFib clip ($\hat{S} = 0.53$) the required share is more than about 34%. That clip has 30.5%, which is why its valence is slightly positive (+0.07).
- **The quadrant boundary is a sharp sign rule.** A clip near the origin can change quadrant with a small change in any cue. Record 08455's AFib clip (valence +0.07, arousal +0.02) falls in "happy / excited" by a margin of 0.02 in arousal and is borderline; the model gives no measure of its own uncertainty.
- **Both axes saturate.** Each cue is clipped to $[0, 1]$, so the largest possible values are ±1, and several clips are already near them (the normal clips have valence +0.89 to +1.00 and arousal −0.65 to −0.97). Calm and tense clips are separated much better than calm clips are ranked against each other.

### 6.7.3 Other limits

- **Western conventions** underlie the consonance cue (Chapter 4).
- **Quadrant labels are coarse:** four labels cannot separate "tense" from "angry" or "sad" from "bored".
- **No validation against listeners or the person** (Chapters 12 and 13).

## 6.8 Parameters of the emotion model

| Parameter | Value | Role |
|---|---|---|
| `IRREGULARITY_RANGE` | (0.0, 0.30) | Normalisation interval for $I$ |
| `SPREAD_RANGE` | (0.0, 11.0) | Normalisation interval for $S$ |
| `CONSONANCE_RANGE` | (0.30, 1.0) | Normalisation interval for $C$ |
| `AROUSAL_WEIGHTS` | (0.55, 0.45) | Weights of $\hat{I}$ and $\hat{S}$ |
| `VALENCE_WEIGHTS` | (0.70, 0.30) | Weights of $\hat{C}$ and $1 - \hat{S}$ |
| `QUADRANTS` | four entries | Sign rule, instrument and MIDI program per quadrant |

*Table 6.6. Emotion-model parameters (notebook cell 6).*

---

Table 6.4 is the saved output of cell 29. Table 6.5 was computed from `output/examples_summary.csv` and `output/record219_excluded.csv` using the ranges in Table 6.2; this is arithmetic on existing outputs, not a new experiment.
