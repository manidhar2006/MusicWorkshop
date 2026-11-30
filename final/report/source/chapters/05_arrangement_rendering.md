# 5. Arrangement and rendering

This chapter covers the rest of Stage 3. Code: notebook sections 6 and 7 (cells 31–36 and 38).

## 5.1 Harmony: a progression that sours with irregularity

### 5.1.1 The progression

A string ensemble (General MIDI program 48) plays one sustained chord for every 4 heartbeats, following the progression

**C – Am – F – G** (I – vi – IV – V in C major),

and repeating. The chords are voiced *below* the melody, in the register F2 to G3, so that the home note C4 sits above them (Table 5.1).

| Chord | Root (MIDI) | Intervals | Notes |
|---|---|---|---|
| C | 48 | 0, 4, 7 | C3 E3 G3 |
| Am | 45 | 0, 3, 7 | A2 C3 E3 |
| F | 41 | 0, 4, 7 | F2 A2 C3 |
| G | 43 | 0, 4, 7 | G2 B2 D3 |

*Table 5.1. The progression (`PROGRESSION` in cell 6).*

The progression is very common, so a departure from it is easy to hear. It moves at one chord per four *beats*, not per second, so a faster heart changes chord sooner. The final chord may cover fewer than four notes: 53 notes give 14 chords, the last covering a single beat.

### 5.1.2 Tension tiers

The *colour* of each chord depends on $\bar{d}$, the mean of $|d_i|$ over its four beats (Table 5.2).

| Mean $|d|$ of the group | Tier | Chord played | Sound | Velocity |
|---|---|---|---|---|
| below 12% | consonant | the progression's own chord | settled | 34 |
| 12% to below 25% | tense | a **diminished triad** on the same root (intervals 0, 3, 6; for C: C E♭ G♭) | suspense | 44 |
| 25% and above | chaotic | a **cluster** of root, minor second and tritone (intervals 0, 1, 6; for C: C D♭ G♭) | unsettled and harsh | 54 |

*Table 5.2. Tension tiers (`TENSE_AT = 0.12`, `CHAOTIC_AT = 0.25`, `CHORD_SHAPES`, `CHORD_VELOCITY`).*

A diminished triad (a tritone between the outer notes) is the conventional sound of unease; the cluster has no stable interval. The chords get louder as they sour, still soft compared with the melody (Section 5.4.3). When AFib steadies for a group, the progression returns, so the harmony can *recover*.

### 5.1.3 Calibration of the thresholds

The thresholds were set by looking at the clips. In the normal clips the four-beat mean deviation never exceeded 5.5%; in AFib its median was 14%, so the 12% threshold is well clear of the normal range and just below the AFib median. This is a *calibration on the clips the harmony is then scored on*, so the statistics in Table 5.3 are partly a product of it. The same applies to the emotion model's ranges (Chapter 6; Chapter 13).

### 5.1.4 What the harmony does to the clips

Table 5.3 gives the chord counts for the 14 clips.

| Recording | Rhythm | Consonant | Tense | Chaotic | Total |
|---|---|---|---|---|---|
| afdb 04015 | normal | 10 | 0 | 0 | 10 |
| afdb 04015 | AFib | 5 | 9 | 3 | 17 |
| afdb 04043 | normal | 14 | 0 | 0 | 14 |
| afdb 04043 | AFib | 6 | 10 | 0 | 16 |
| afdb 04126 | normal | 10 | 0 | 0 | 10 |
| afdb 04126 | AFib | 3 | 12 | 5 | 20 |
| afdb 06995 | normal | 10 | 0 | 0 | 10 |
| afdb 06995 | AFib | 6 | 7 | 1 | 14 |
| afdb 08455 | normal | 10 | 0 | 0 | 10 |
| afdb 08455 | AFib | 11 | 4 | 0 | 15 |
| mitdb 201 | normal | 6 | 0 | 0 | 6 |
| mitdb 201 | AFib | 3 | 9 | 1 | 13 |
| mitdb 202 | normal | 7 | 0 | 0 | 7 |
| mitdb 202 | AFib | 9 | 5 | 2 | 16 |
| **All normal** | | **67** | **0** | **0** | **67** |
| **All AFib** | | **43** | **56** | **12** | **111** |

*Table 5.3. Chords per tier for the 14 clips, from `output/examples_summary.csv`. The totals are our sums.*

All 67 chords under the normal pieces are consonant. Of the 111 under the AFib pieces, 56 are tense and 12 chaotic, so 68 (61%) are tense or worse and 43 (39%) stay consonant.

**The harmony is more forgiving than the melody.** The tier depends on the *mean* of four absolute deviations, so one large deviation is diluted. In the AFib clip of record 08455, 31% of the melody notes are chromatic (Chapter 4) yet 11 of 15 chords are consonant, part of why it lands near the centre of the emotion plane (Chapters 8 and 10).

## 5.2 The pulse: "lub-dub"

Every heartbeat triggers a soft pair of bass-drum hits (General MIDI drum kit, program 0).

| Hit | Drum | Timing | Velocity |
|---|---|---|---|
| "Lub" | 35 | On the R-peak | 30–70, following the velocity of the same beat's melody note |
| "Dub" | 36 | After 35% of the beat's interval, at most 0.30 s | 60% of the lub's velocity |

*Table 5.4. The pulse (`LUB_DRUM`, `DUB_DRUM`, `DUB_DELAY_FRACTION`, `DUB_DELAY_MAX`, `DUB_VELOCITY_RATIO`, `PULSE_VELOCITY_RANGE`). Each hit lasts 0.1 s.*

The pulse carries **no pitch information**, so it is the only part of the arrangement that does not respond to the deviation rule; it is even in normal rhythm and stumbles in AFib.

## 5.3 Choosing the melody instrument

The melody instrument in the *arrangement* is chosen by the emotion that Stage 4 reads from the melody (Table 5.5).

| Emotion | Instrument | General MIDI program |
|---|---|---|
| calm / relaxed | Acoustic guitar (nylon) | 24 |
| tense / anxious | Distortion guitar | 30 |
| happy / excited | Marimba | 12 |
| sad / depressed | Cello | 42 |

*Table 5.5. Instrument by emotion (`QUADRANTS` in cell 6).*

This is the only feedback in the pipeline; the melody is never affected. A pretrained model hearing the *arrangement* (Chapter 9) partly hears an instrument our model chose, so results on it do not show that our model was right, and the listening study uses the plain piano melody (Chapter 12).

## 5.4 From notes to sound

### 5.4.1 Two files per piece

- **`melody.mid`:** the melody alone, always on **piano** (program 0); the file the listening study uses.
- **`arrangement.mid`:** melody on the emotion-chosen instrument, strings and drum pulse.

Both are written with `pretty_midi`.

### 5.4.2 Rendering to audio

The MIDI is rendered by **FluidSynth** with the **FluidR3 General MIDI soundfont**, at 44.1 kHz. A raw render peaks at only about 5% of full scale, so each render is **normalised** to 85% (`PEAK_LEVEL = 0.85`). This does not equalise *perceived* loudness, since a faster heart packs more notes into 30 seconds (see Chapter 12). The soundfont path defaults to a Linux location (`/usr/share/sounds/sf2/FluidR3_GM.sf2`) and can be overridden with `ECGMUSIC_SOUNDFONT`. The reference run used FluidSynth 2.4.8 under Python 3.14 (Chapter 11).

### 5.4.3 The mix

On record 04043, rendering the parts on their own, the strings sit about **7–9 dB** below the melody and the pulse about **12–17 dB** below it. The velocities follow from this balance, measured on one record only.

## 5.5 The score plot

A **score plot** (`plot_score`) lines up three panels on one time axis: the ECG with detected beats; each beat's deviation, with dashed lines at ±12%; and the generated notes (blue in the scale, red when chromatic) and chords (green consonant, orange tense, purple chaotic). Figures 5.1 and 5.2 show the two clips of record 04043.

![Figure 5.1](../figures/fig_score_04043_N.png)

*Figure 5.1. Score plot for the normal clip of record 04043 (RMSSD 8.5 ms). The deviation panel stays well inside the ±12% lines, the melody is a straight line on C4, and the chords are green throughout. From `output/examples/04043_N/score.png`, or notebook cell 41.*

![Figure 5.2](../figures/fig_score_04043_AFIB.png)

*Figure 5.2. Score plot for the AFib clip of the same recording (RMSSD 134.9 ms). The deviations cross the dashed lines repeatedly, the melody spreads from C2 to C♯5 with red notes outside the scale, and the chords are mostly orange (tense) and green (consonant) with no purple chord in this clip. The six green chords are those where four beats happened to be steady enough to restore the progression. Notebook cell 42.*

## 5.6 Assumptions and limits

- **No parameter was tuned by ear** (Chapter 13); the mix was measured on one record (Section 5.4.3) and the chord thresholds calibrated on the scored clips (Section 5.1.3).
- **One soundfont** is used; another would change timbre and possibly the loudness balance, for the listening study and pretrained models alike.
- **Western harmonic conventions** (Chapter 4) underlie the tense and harsh labels.

## 5.7 Parameters of the arrangement

| Parameter | Value | Role |
|---|---|---|
| `PROGRESSION` | C (48), Am (45), F (41), G (43) with intervals | Chord roots and qualities |
| `BEATS_PER_CHORD` | 4 | Beats per chord |
| `TENSE_AT`, `CHAOTIC_AT` | 0.12, 0.25 | Tier thresholds on mean absolute deviation |
| `CHORD_SHAPES` | tense (0, 3, 6); chaotic (0, 1, 6) | Replacement chords |
| `CHORD_VELOCITY` | 34, 44, 54 | By tier |
| `PIANO_PROGRAM`, `STRINGS_PROGRAM`, `DRUM_KIT_PROGRAM` | 0, 48, 0 | Instruments for melody-only file, harmony and pulse |
| `LUB_DRUM`, `DUB_DRUM` | 35, 36 | Drum numbers |
| `DRUM_HIT_SECONDS` | 0.1 | Length of each hit |
| `DUB_DELAY_FRACTION`, `DUB_DELAY_MAX` | 0.35, 0.30 s | Placement of the dub |
| `DUB_VELOCITY_RATIO` | 0.6 | Dub loudness against lub |
| `PULSE_VELOCITY_RANGE` | (30, 70) | Lub velocity limits |
| `SAMPLE_RATE`, `PEAK_LEVEL` | 44100, 0.85 | Audio rendering |

*Table 5.6. Arrangement and audio parameters (notebook cell 6).*

---

Table 5.3 totals and the 61% (68/111) are our sums; the calibration facts and mix levels are from `README.md` §5.2 and `Progress.md`, not re-measured.
