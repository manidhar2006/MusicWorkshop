# 8. Results: the music and our model

Every number in this chapter is from the saved outputs of the project's code, reproduced exactly on 8 and 9 October 2026 (Chapter 7). Cross-model results are in Chapter 9 and record 219 in Chapter 10.

## 8.1 Heartbeats

Table 3.4 in Chapter 3 gives the heartbeat figures for all 14 clips.

- **In every recording the AFib clip is more variable than the normal clip,** by a factor of 3.0 (record 201) to 16.6 (record 04015) in RMSSD. The AFib RMSSD ranges from 99.9 to 194.3 ms, the normal RMSSD from 7.6 to 64.1 ms.
- **In every recording the AFib clip is also the faster heart:** 101–160 bpm, against 50–108.
- **The five `afdb` normal clips are very steady** (RMSSD 7.6–18.6 ms). The two `mitdb` normal clips are less so (37.4 and 64.1 ms; one man on heart-slowing medication, Chapter 3).

These facts follow in part from the clip-selection rule (Section 3.4.3).

## 8.2 Melody

Table 4.4 in Chapter 4 gives the melody properties for all 14 clips.

- **Every normal melody stays entirely on the scale.** The pitch standard deviation is at most 2.0 semitones, and three melodies (04015, 04043, 08455) never leave C4.
- **Every AFib melody leaves the scale** for between 31% and 66% of its notes, with a pitch standard deviation of 5.9 to 10.6 semitones and, in six of the seven clips, a range that reaches C2 to D2 at the bottom and C5 to G♯5 at the top. The seventh, record 08455, spans G♯2 to D5.
- **The AFib clips have more notes** (434 against 261 in total), because the heart is faster.

## 8.3 Harmony

Table 5.3 in Chapter 5 gives the chord counts.

- **All 67 chords under the seven normal pieces are consonant.**
- **Of the 111 chords under the AFib pieces, 56 are tense and 12 chaotic.** That is 68 chords, 61%, that are tense or worse, and 43 that stay consonant.
- **The AFib harmony varies by clip.** The share of tense or chaotic chords runs from 27% (record 08455: 4 of 15) to 85% (record 04126: 17 of 20).

## 8.4 Emotion, as read by our model

### 8.4.1 The results

Table 8.1 gives the emotion our model read from each clip, with the quadrant and the instrument chosen for the arrangement.

| Recording | Rhythm | Valence | Arousal | Quadrant | Instrument |
|---|---|---|---|---|---|
| afdb 04015 | normal | +1.00 | −0.97 | calm / relaxed | nylon guitar |
| afdb 04015 | AFib | −0.67 | +0.76 | tense / anxious | distortion guitar |
| afdb 04043 | normal | +1.00 | −0.96 | calm / relaxed | nylon guitar |
| afdb 04043 | AFib | −0.51 | +0.45 | tense / anxious | distortion guitar |
| afdb 04126 | normal | +0.93 | −0.79 | calm / relaxed | nylon guitar |
| afdb 04126 | AFib | −0.89 | +0.85 | tense / anxious | distortion guitar |
| afdb 06995 | normal | +0.93 | −0.81 | calm / relaxed | nylon guitar |
| afdb 06995 | AFib | −0.45 | +0.31 | tense / anxious | distortion guitar |
| afdb 08455 | normal | +1.00 | −0.96 | calm / relaxed | nylon guitar |
| afdb 08455 | AFib | +0.07 | +0.02 | happy / excited (borderline) | marimba |
| mitdb 201 | normal | +0.89 | −0.69 | calm / relaxed | nylon guitar |
| mitdb 201 | AFib | −0.58 | +0.76 | tense / anxious | distortion guitar |
| mitdb 202 | normal | +0.89 | −0.65 | calm / relaxed | nylon guitar |
| mitdb 202 | AFib | −0.07 | +0.44 | tense / anxious | distortion guitar |

*Table 8.1. Emotion read by our model, from `output/examples_summary.csv`.*

**All 7 normal clips are read as calm / relaxed** (valence +0.89 to +1.00, arousal −0.65 to −0.97). **6 of the 7 AFib clips are read as tense / anxious** (valence −0.89 to −0.07, arousal +0.31 to +0.85). **The seventh, record 08455, lands at the centre of the plane** (valence +0.07, arousal +0.02), just inside "happy / excited", and so gets a marimba (Section 8.5).

### 8.4.2 Direction within each recording

Table 8.2 gives the AFib-minus-normal difference for each recording and the distance between the two points in the plane.

| Recording | Δ valence | Δ arousal | Distance in the plane |
|---|---|---|---|
| afdb 04015 | −1.67 | +1.73 | 2.40 |
| afdb 04043 | −1.51 | +1.41 | 2.07 |
| afdb 04126 | −1.82 | +1.64 | 2.45 |
| afdb 06995 | −1.38 | +1.12 | 1.78 |
| afdb 08455 | −0.93 | +0.98 | 1.35 |
| mitdb 201 | −1.47 | +1.45 | 2.06 |
| mitdb 202 | −0.96 | +1.09 | 1.45 |

*Table 8.2. AFib minus normal, per recording. The two difference columns are from `project_description.md` §11.4 and the notebook (cell 47); the distance is the Euclidean distance between the two clips, computed from Table 8.1.*

**In all 7 recordings the AFib clip has lower valence and higher arousal than the normal clip.** The smallest separations are those of 08455 and of 202, the two clips with the fewest chromatic notes among the AFib clips (31% and 33%).

Figure 8.1 shows every clip on the plane, joined by an arrow from normal to AFib.

![Figure 8.1](../figures/fig_circumplex_14clips.png)

*Figure 8.1. All 14 clips on Russell's plane. Blue circles: normal rhythm. Red triangles: AFib. The grey line joins the two clips of each recording. The normal clips cluster tightly at the bottom right. The AFib clips spread across the upper left, and 08455 sits at the origin. Notebook cell 48.*

The normal clips form a **tight cluster** at the calm corner (valence +0.89 to +1.00). The AFib clips are **spread out**, over about 1.0 in valence and 0.8 in arousal. This follows from the equations (Section 6.7.2): an all-in-scale melody has a valence of at least 0.4, and the AFib clips differ in how much they leave the scale.

### 8.4.3 What the AFib clips order by

Among the seven AFib clips, the order of arousal is 04126 (+0.85), then 04015 and 201 (both +0.76), 04043 (+0.45), 202 (+0.44), 06995 (+0.31) and 08455 (+0.02). This order follows the *relative* variability of Table 3.4 broadly (04126 has the highest relative RMSSD at 37.8%, and 08455 the lowest at 20.3%), but not exactly: record 202 has a higher relative RMSSD (30.5%) than 04015 (28.9%) yet a lower arousal. Arousal depends on the coefficient of variation of the intervals and on the pitch spread, not on RMSSD alone (Section 6.6). The order of *absolute* RMSSD is a poorer guide: record 201 has the largest AFib RMSSD (194.3 ms) but only the third-highest arousal, because its R-R intervals are long (a mean of 595 ms) and the deviation rule works on proportional change.

## 8.5 The exception: record 08455

The AFib clip of record 08455 is the only one not read as tense. Its figures are those of a milder irregularity than the others.

| Measure | 08455 AFib | Other six AFib clips |
|---|---|---|
| RMSSD | 99.9 ms (the lowest) | 122.8–194.3 ms |
| RMSSD ÷ mean R-R | 20.3% (the lowest) | 22.9–37.8% |
| Notes off the scale | 31% (the lowest) | 33–66% |
| Pitch SD | 5.9 semitones (the lowest) | 7.6–10.6 |
| Consonant chords | 11 of 15 (73%) | between 15% and 56% of chords |

*Table 8.3. Why record 08455's AFib clip is borderline. From Tables 3.4, 4.4 and 5.3. The share of consonant chords for the other six is our arithmetic on Table 5.3.*

By every measure at every stage this is the mildest AFib clip, and the model placed it at the centre of the plane and not in the tense quadrant. The project reads this as the system conveying *degree* and not only category. The qualification is that the model has a sharp sign rule and gives no uncertainty (Section 6.7.2): a change of 0.02 in arousal would move the clip to "tense", so "at the boundary" describes it better than "happy". Chapter 10 returns to two further points: the clip is labelled AFib by experts yet measures as a mild case, and its ECG (Figure 10.4) shows beat marks beside the R-wave spikes and not on their apexes, a data-quality question the project has not resolved.

## 8.6 How far to trust these results

These are descriptive statements about 14 clips. Five features of the design limit what they can show.

1. **The separation is partly built in.** Clip selection chooses the steadiest normal window (Section 3.4.3), and the model's ranges and the harmony thresholds were fitted on these clips (Sections 5.1.3 and 6.7.1). The tight calm cluster and the wide gap in Figure 8.1 are therefore not independent confirmations of a held-out prediction.
2. **Rhythm and rate are confounded.** The AFib clips are faster in every recording and have more notes per second. Our model ignores tempo, but the results cannot otherwise separate irregularity from rate.
3. **Seven recordings, six people.** Two recordings are from one man. The results do not support any statement about how often the pattern would hold elsewhere; "7 of 7" and "6 of 7" are counts, not rates with a confidence interval.
4. **The model is a function of the R-R intervals alone** (Section 6.6). That the music separates normal from AFib at the heartbeat stage (a factor of 3 to 17 in RMSSD) and also at the emotion stage is largely one fact seen at two stages. The later stages add the musical *form* of the difference, which is what a listener would hear.
5. **No listener.** All of this measures the system's output; whether a person hears the difference is untested (Chapter 12).

In summary: **On these 14 clips, the rule-based sonification produces music whose structure differs consistently between the normal and AFib clips of every recording, and our model reads that difference in the direction of tension.** The report does not claim that this would hold for a held-out recording, for a healthy heart, or in a listener's ear.

---

**Sources.** Table 8.1 is copied from `output/examples_summary.csv`; the difference columns of Table 8.2 are from `project_description.md` §11.4 and notebook cell 47, and the distance is the Euclidean distance from Table 8.1 (04015: √(1.67² + 1.73²) = 2.40). The last row of Table 8.3 is our arithmetic on Table 5.3 (11/15 = 73% for 08455; the other six are 5/17 = 29%, 6/16 = 38%, 3/20 = 15%, 6/14 = 43%, 3/13 = 23% and 9/16 = 56%). The beat marks beside the spikes in 08455's score plot were observed in `output/examples/08455_AFIB/score.png`. No new experiment was run.
