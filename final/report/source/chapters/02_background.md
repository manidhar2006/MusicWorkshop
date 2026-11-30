# 2. Background

## 2.1 The heartbeat, R-R intervals and heart-rate variability

### 2.1.1 What an ECG records

An electrocardiogram (ECG) records the heart's electrical activity through electrodes on the skin. The sharpest deflection of each beat, the **R-peak**, marks ventricular contraction and is the easiest feature to find automatically. The time between consecutive R-peaks is the **R-R interval**, typically 0.6–1.0 s at rest (60 to 100 beats per minute); heart rate is 60 divided by the mean R-R interval in seconds. In Figure 2.1 the R-peaks are evenly spaced in the upper trace, not in the lower.

![Figure 2.1](../figures/fig_ecg_beats_04043.png)

*Figure 2.1. Thirty seconds of ECG from `afdb` record 04043, with R-peaks marked (red crosses). Top: normal rhythm, RMSSD 8.5 ms. Bottom: atrial fibrillation in the same person, RMSSD 134.9 ms. Produced by the notebook's `plot_clip`.*

### 2.1.2 Why the intervals vary

The R-R interval varies even in a healthy resting heart. The sinus node, the natural pacemaker, is under continuous autonomic influence: the **sympathetic** branch shortens the interval and the **parasympathetic** branch (vagus nerve) lengthens it, the balance shifting with breathing, effort, stress and emotion. The standard reference on this **heart-rate variability** (HRV) is the Task Force report [TaskForce1996]. Two properties matter here.

1. **It has more than one source.** Breathing-linked variability, respiratory sinus arrhythmia (RSA), is a normal sign of vagal activity: the heart speeds up on inhaling and slows on exhaling. The Task Force report places it at roughly 0.15–0.4 Hz [TaskForce1996]. A healthy, relaxed person can have *more* variability than a tense one, so the irregular-means-tense mapping cannot be assumed to hold for healthy hearts (Chapter 13).
2. **It is also produced by disease.** Rhythm disorders such as atrial fibrillation make intervals irregular regardless of autonomic balance (Section 2.2).

### 2.1.3 RMSSD

The project measures beat-to-beat variability with **RMSSD**, the root mean square of successive differences between R-R intervals, a standard time-domain HRV measure [TaskForce1996; Shaffer2017]:

$$\mathrm{RMSSD} = \sqrt{\frac{1}{N-1}\sum_{i=1}^{N-1}\left(RR_{i+1} - RR_i\right)^2}$$

RMSSD responds to *changes from one beat to the next*, not to slow drift. It only describes each clip; the music is driven by each interval's deviation from its recent mean (Chapter 4).

HRV research often uses recordings of about five minutes, and norms for short, ultra-short and 24-hour recordings are not interchangeable [Shaffer2017]. The clips here are 30 seconds (Section 3.5, Chapter 13), so RMSSD only *compares clips of equal length from the same recording*.

## 2.2 Atrial fibrillation

In atrial fibrillation (AFib), the most common sustained heart-rhythm disorder, the atria quiver instead of contracting in an organised way, so the ventricles receive impulses at irregular moments and the R-R intervals are irregular; the regular P-wave before each beat is lost. AFib is useful here for three reasons.

- **It is expert-labelled** in both PhysioNet databases used, so the label is not ours [MoodyMark1983; MoodyMark2001].
- **It is irregular by definition.**
- **It occurs in the same person as normal rhythm**, because the condition is usually intermittent, so a person can be compared with themselves (counts in Chapter 3).

R-R irregularity was the basis of early automatic AFib detection [MoodyMark1983], so the music is not claimed to *detect* AFib; it is a labelled, natural irregular heart. AFib is an *electrical* condition, not an emotion: someone calm can have it.

## 2.3 Emotion and music

The project describes emotion with **Russell's circumplex model of affect** [Russell1980], with two axes: **valence**, from unpleasant to pleasant, and **arousal**, from calm to energetic. The quadrants are named as in Table 2.1 (our labels).

| | Low arousal | High arousal |
|---|---|---|
| **Positive valence** | calm / relaxed | happy / excited |
| **Negative valence** | sad / depressed | tense / anxious |

*Table 2.1. The four quadrants of the valence-arousal plane and the labels used in this project.*

The circumplex is the standard space in music-emotion research; datasets such as DEAM use these scales [Aljanaki2017]. It also suits the data: Chapter 8 shows a clip (record 08455, AFib) near the centre.

"The emotion of a piece of music" can mean the emotion it *expresses*, the character a listener perceives, or the emotion it *induces*, what the listener feels. The two can differ [Juslin2008]. This project concerns the expressed emotion, estimated from the music's structure; it makes no claim about what any listener feels (Chapter 12). The relevant structural features, in the general terms of Gabrielsson and Lindström's review [Gabrielsson2010], are in Table 2.2.

| Musical feature | Tends to be heard as |
|---|---|
| Irregular or unpredictable rhythm | more tense, more energetic (higher arousal) |
| Wide pitch range and large pitch leaps | more energetic, less settled |
| Consonant harmony and scale-based melody | more pleasant (higher valence) |
| Dissonance (tritones, minor seconds, clusters) | less pleasant, more tense |
| Fast tempo | more energetic, and often more positive |
| Loud dynamics | more energetic |

*Table 2.2. General relationships between musical features and perceived emotion, after [Gabrielsson2010]. The table summarises a large literature at a coarse level; effect sizes and exceptions are in the source.*

Rhythmic irregularity, pitch spread and consonance drive the emotion model (Chapter 6). Tempo and loudness are left out (Section 6.3), but matter in Chapter 9, as the pretrained models almost certainly respond to tempo.

Two pretrained models serve as independent cross-checks. **Essentia** is an open-source audio analysis library [Bogdanov2013]; its mood classifiers (happy, sad, relaxed, aggressive) use embeddings from a network trained on Discogs metadata [AlonsoJimenez2022], and a regressor trained on DEAM predicts valence and arousal on a 1–9 scale [Aljanaki2017]. **music2emo** is built on the MERT music foundation model and predicts valence, arousal and mood tags [Kang2025]. Neither was trained on sonified heartbeats (Chapters 9, 13).

## 2.4 Sonification of physiological signals

**Sonification** conveys information with non-speech sound [Hermann2011]. The technique here is **parameter mapping**: each measured quantity controls one property of the sound (onset, pitch, loudness, timbre). Two earlier works on sonifying heartbeats are:

- **Ballora and colleagues** turned heartbeat intervals into an electroacoustic soundtrack, proposed as a diagnostic aid [Ballora2004].
- **Kather and colleagues** built a parameter-mapping sonification of multi-channel ECG with time-variant oscillators, applied it to four pathologies including atrial fibrillation, and reported that it could be understood after a short training session [Kather2017].

These are a small selection, not a survey (checked against abstracts only); no novelty is claimed for sonifying heartbeats. The project differs in three choices.

1. **The output is tonal music, not abstract sound** (a scale, chord progression and pedal tone; Chapters 4 and 5), because the literature in Section 2.3 applies only to music.
2. **One note per heartbeat**, with no quantisation (Chapter 4).
3. **A fourth stage reads an emotion from the result** (Chapter 6), the part least supported by evidence (Chapter 13).

## 2.5 How the background shapes the project

| From the background | Becomes |
|---|---|
| R-R intervals carry the rhythm; RMSSD measures beat-to-beat variability | The clip descriptor, and the check that normal and AFib clips differ (Chapter 3) |
| AFib is labelled, irregular, and occurs alongside normal rhythm in one person | The same-person normal-versus-AFib design (Chapters 3 and 7) |
| Irregular rhythm and dissonance map to tension in music | The melody and harmony rules (Chapters 4 and 5) |
| Expressed emotion can be estimated from structural cues | The three-cue emotion model on the circumplex (Chapter 6) |
| Pretrained models learned from different music and listeners | Their use as cross-checks only, with their disagreement reported (Chapter 9) |
| RSA raises HRV in healthy, relaxed people | A stated limitation: the mapping is untested on healthy hearts (Chapter 13) |

*Table 2.3. From background to design.*
