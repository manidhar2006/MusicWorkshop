# 4. Melody mapping

This chapter specifies how heartbeats become a melody (harmony and rendering: Chapter 5). All parameters are in Section 4.7.

## 4.1 Design principles

1. **The heart is the composer.** Every note starts at its R-peak, never quantised, to the resolution of the recording (4 ms for `afdb` at 250 Hz, 2.8 ms for `mitdb` at 360 Hz).
2. **Regular means at home, irregular means away.** A beat on time plays a fixed home note, C4; the further a beat strays from what recent beats led one to expect, the further the melody moves from home.

## 4.2 What each heartbeat controls

Each heartbeat produces one melody note (Table 4.1).

| From the heartbeat | Becomes | Detail |
|---|---|---|
| The moment of the R-peak | **When** the note starts | Sample position divided by the sampling rate. No quantisation |
| The R-R interval that follows the beat | **How long** the note lasts | 85% of the interval (`NOTE_LENGTH = 0.85`), leaving a short gap before the next note |
| How that interval differs from the recent average | **Which pitch** | The deviation rule of Section 4.3 |
| The ECG amplitude at the R-peak | **How loud** | MIDI velocity 40–110, scaled within the clip |

*Table 4.1. The four properties of a melody note and their sources.*

Each note takes its length and pitch from the interval that follows it, so the mapping cannot run live without a one-beat delay (Chapter 13), and the last beat of a clip gives no note: *n* beats give *n* − 1 notes (record 04043's normal clip: 54 beats, 53 notes).

**Loudness** is the maximum of the ECG within ±5 samples of the beat mark (`PEAK_SEARCH_SAMPLES = 5`), scaled linearly across the clip onto velocities 40 to 110. The scaling is per clip, so loudness is excluded from the emotion model (Chapter 6).

## 4.3 The pitch rule

### 4.3.1 Deviation from the recent mean

Let $RR_i$ be the R-R interval following beat $i$. The **running mean** at beat $i$ is the average of that interval and up to four before it:

$$\overline{RR}_i = \frac{1}{\min(5,\, i+1)} \sum_{j=\max(0,\, i-4)}^{i} RR_j$$

The **deviation** of beat $i$ is its proportional difference from that mean:

$$d_i = \frac{RR_i - \overline{RR}_i}{\overline{RR}_i}$$

A shorter interval than the recent mean (the heart sped up) has $d_i < 0$; a longer one has $d_i > 0$. Dividing by the mean makes it tempo-independent (50 or 150 beats per minute alike). The first beat has $d_0 = 0$, so every clip starts on C4.

**The window includes the current interval** (five in all), so an unusual interval is partly absorbed by its own mean. If the four previous intervals equal $m$ and the current one is $x$,

$$d = \frac{4\,(x-m)}{4m + x}.$$

so half the usual length ($x = 0.5m$) gives $d = -44\%$, not $-50\%$, and 1.5 times gives $d = +36\%$; $-50\%$ needs about 0.44 of the usual.

### 4.3.2 From deviation to pitch

The deviation becomes a number of *steps* from the home note along one of two scales.

1. **Choose the scale.** If $|d_i| < 12\%$ (`CHROMATIC_THRESHOLD = 0.12`), use the **C-major pentatonic scale** (C D E G A, offsets 0, 2, 4, 7, 9 semitones). Otherwise use the **chromatic scale**, all 12 semitones.
2. **Count the steps.** Let $n$ be the number of notes in the scale (5 or 12). The number of steps is

$$\text{steps} = \operatorname{round}\!\left(\min\!\left(\frac{|d_i|}{0.5},\ 1\right) \times 2n\right),$$

   with `FULL_RANGE_DEVIATION = 0.5` and `OCTAVE_RANGE = 2`. A deviation of 50% or more reaches the full two octaves, 10 pentatonic steps or 24 chromatic steps. For the pentatonic scale this is round(20 |d|), and for the chromatic scale round(48 |d|).
3. **Choose the direction.** If $d_i < 0$ (early, heart faster), go **up** from C4; if $d_i > 0$ (late), go **down**.
4. **Clamp** the result to the MIDI range 21–108.

Downward, the pentatonic scale is walked down, not mirrored: C, A, G, E, D (Chapter 11).

### 4.3.3 What the rule gives

Table 4.2 gives the rule's output (notebook cell 22).

| Deviation | The beat was | Scale | Pitch |
|---|---|---|---|
| −50% | very early | chromatic | C6 |
| −30% | early | chromatic | D5 |
| −15% | early | chromatic | G4 |
| −12% | early (at threshold) | chromatic | F♯4 |
| −9% | early | pentatonic | E4 |
| −7% | early | pentatonic | D4 |
| −5% | early | pentatonic | D4 |
| 0% | on time | pentatonic | C4 |
| +5% | late | pentatonic | A3 |
| +7% | late | pentatonic | A3 |
| +9% | late | pentatonic | G3 |
| +12% | late (at threshold) | chromatic | F♯3 |
| +15% | late | chromatic | F3 |
| +30% | late | chromatic | A♯2 |
| +50% | very late | chromatic | C2 |

*Table 4.2. Deviation to pitch. The rows −9%, −7%, +7% and +9% are from the formula; the others are notebook output.*

- **The pedal tone.** In the pentatonic scale the steps are zero for |d| below 2.5%, one up to 7.5%, two up to the 12% threshold. A beat within 2.5% of its running mean plays exactly C4, so a steady rhythm gives a **pedal tone**; three of the seven normal melodies (records 04015, 04043 and 08455) never leave C4.
- **The threshold is a change of scale.** Just below 12% the melody reaches at most E4 going up or G3 going down (2 pentatonic steps). At 12% the first chromatic note is F♯4 or F♯3 (6 chromatic steps), a tritone from C and outside the pentatonic scale, so crossing the threshold is heard as a note that *does not belong*.

### 4.3.4 Why the pentatonic scale is the home scale

The pentatonic scale contains no semitones, the most common source of harshness, and is a design choice, not a measured one. Table 4.3 shows how the pedal C4 relates to each chord (Chapter 5).

| Chord (Chapter 5) | Notes of the chord | C relative to the chord |
|---|---|---|
| C major | C E G | the root |
| A minor | A C E | the minor third |
| F major | F A C | the fifth |
| G major | G B D | the fourth above the root (a suspension) |

*Table 4.3. The pedal tone C against each chord of the progression.*

Over three chords the pedal is a chord tone, and over G a mild suspension. This was not tested by ear.

## 4.4 What the melody looks like

Figure 4.1 shows record 04043.

![Figure 4.1](../figures/fig_melody_04043.png)

*Figure 4.1. The melody for record 04043. Top: the normal clip, 53 notes, every one C4 (MIDI 60). Bottom: the AFib clip, 63 notes from C2 (MIDI 36) to C♯5 (MIDI 73), 52% of them chromatic. Notebook cell 26.*

The AFib melody spans over three octaves and leaves the scale for 33 of its 63 notes; the long C2 notes (around 10.5 s and 15 s) are pauses. Table 4.4 summarises all 14 clips.

| Recording | Rhythm | Notes | Pitch range | Pitch SD (semitones) | Notes off the scale |
|---|---|---|---|---|---|
| afdb 04015 | normal | 40 | C4 | 0.0 | 0% |
| afdb 04015 | AFib | 67 | C2–F♯5 | 9.8 | 57% |
| afdb 04043 | normal | 53 | C4 | 0.0 | 0% |
| afdb 04043 | AFib | 63 | C2–C♯5 | 8.5 | 52% |
| afdb 04126 | normal | 39 | A3–D4 | 1.3 | 0% |
| afdb 04126 | AFib | 79 | C♯2–G♯5 | 10.6 | 66% |
| afdb 06995 | normal | 40 | A3–D4 | 1.2 | 0% |
| afdb 06995 | AFib | 55 | D2–C5 | 8.0 | 51% |
| afdb 08455 | normal | 38 | C4 | 0.0 | 0% |
| afdb 08455 | AFib | 59 | G♯2–D5 | 5.9 | 31% |
| mitdb 201 | normal | 24 | A3–D4 | 1.9 | 0% |
| mitdb 201 | AFib | 50 | C2–C♯5 | 9.8 | 52% |
| mitdb 202 | normal | 27 | G3–D4 | 2.0 | 0% |
| mitdb 202 | AFib | 61 | C2–D♯5 | 7.6 | 33% |

*Table 4.4. Melody properties of the 14 clips (`output/examples_summary.csv`; totals in the text are our sums).*

Every normal melody stays on the scale (standard deviation at most 2.0 semitones); every AFib melody leaves it for 31–66% of its notes (5.9 to 10.6). The normal clips total 261 notes and the AFib clips 434 (1.7-fold), from the faster AFib heart rate, which the emotion model does not use (Chapter 6).

## 4.5 The rule in the score

Figure 5.2 (Chapter 5) shows this on the score plot.

## 4.6 Assumptions and limits of the melody rule

- **The parameters were chosen, not tuned,** so sensitivity to the 12% threshold, 85% note length, 50% full-range deviation and five-beat window is unknown (Chapter 13).
- **The five-beat window will partly absorb slow variation** such as breathing (Chapter 2); healthy hearts were not tested (Chapter 13).

## 4.7 Parameters of the melody

| Parameter | Value | Role |
|---|---|---|
| `ROOT_NOTE` | 60 (C4) | Pitch of a beat on time |
| `PENTATONIC` | (0, 2, 4, 7, 9) | Home scale: C D E G A |
| `CHROMATIC` | 0–11 | Scale past the threshold |
| `OCTAVE_RANGE` | 2 | Octaves reached at full deviation |
| `RUNNING_MEAN_BEATS` | 5 | Intervals in the reference mean, current included |
| `CHROMATIC_THRESHOLD` | 0.12 | Deviation at which the scale changes |
| `FULL_RANGE_DEVIATION` | 0.5 | Deviation that reaches the extreme |
| `NOTE_LENGTH` | 0.85 | Share of the interval the note lasts |
| `VELOCITY_RANGE` | (40, 110) | MIDI velocity limits |
| `PITCH_RANGE` | (21, 108) | MIDI pitch clamp |
| `PEAK_SEARCH_SAMPLES` | 5 | Window for reading the ECG amplitude |

*Table 4.5. Melody parameters (notebook cell 6).*
