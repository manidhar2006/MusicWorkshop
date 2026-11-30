# 1. Introduction

## 1.1 Motivation

A heart does not beat like a metronome. The interval between consecutive beats, the R-R interval, shifts continuously, steered by the autonomic nervous system (sympathetic branch accelerates, parasympathetic slows). Because the same system moves with emotional arousal, heart-rate variability (HRV) is a research marker of stress and emotion regulation. It is usually examined visually and rarely *heard*, though the ear notices a stumbling pulse.

This project turns a person's electrocardiogram (ECG) into music and reads the emotion that the music expresses. The chain is

> **ECG data → Heartbeats → Music → Emotion**

and rests on two observations. First, musical emotion is commonly described on two axes, *valence* (unpleasant to pleasant) and *arousal* (calm to energetic) [Russell1980]. Second, irregular rhythm and wide pitch range raise perceived arousal, and dissonance lowers perceived valence [Gabrielsson2010]. The heartbeat is thereby *audible*, and a music-emotion model can *estimate* the emotion expressed.

## 1.2 Intended uses

The system is a proof of concept, not a medical device; intended uses and their support are in Chapter 13.

## 1.3 Problem statement

Three questions:

1. **Faithfulness.** Can a rule-based mapping from R-R timing to music give pieces whose structure differs reliably between a steady and an irregular heart?
2. **Emotion.** Can the emotion expressed by those pieces be estimated from musical cues, consistently with the rhythm?
3. **Correspondence.** Does the emotion of the music correspond to what the person *feels*?

Questions 1 and 2 are tested on public ECG recordings; question 3 cannot be, as these hold no emotion reports (Chapter 13).

## 1.4 Approach in brief

| Stage | Input → output | Method |
|---|---|---|
| 1. ECG data | A recording → a 30 s clip | PhysioNet records (`afdb`, `mitdb`), streamed on demand; any WFDB or CSV file is also accepted |
| 2. Heartbeats | ECG → R-peaks, R-R intervals, RMSSD | Database annotations, or the XQRS detector when none exist |
| 3. Music | Heartbeats → melody, harmony, pulse | One note per beat; pitch from the deviation of the R-R interval from its recent mean; C–Am–F–G strings that sour with irregularity; a "lub-dub" drum pair on every beat |
| 4. Emotion | Music → valence, arousal, quadrant | Three musical cues on Russell's circumplex; cross-checked by two pretrained music-emotion models |

```
 ECG data ─► Heartbeats ─► Music ─► Emotion        Emotion ─► melody instrument ─► Music
```

*Figure 1.1. The four stages. The one feedback edge: the emotion read from the melody chooses the melody instrument (Chapter 5).*

Most records of the MIT-BIH Atrial Fibrillation Database contain both normal rhythm and atrial fibrillation (AFib); comparing the two *within one recording* holds the person constant. The experiment uses 7 recordings from 6 people (`mitdb` 201 and 202 are one man's tape): 14 thirty-second clips, one normal and one AFib per recording. A further record, `mitdb` 219, is held out (Chapter 10).

## 1.5 Contributions

The current code reproduced every published number on all 14 clips (8 October 2026).

1. **An inspectable pipeline**, every mapping choice a stated parameter (Chapters 4–6).
2. **A same-person comparison of normal and AFib music.** In all 7 recordings the AFib clip has 3–17 times the RMSSD of the normal clip. Every normal melody stays inside the pentatonic scale and all 67 normal-clip chords are consonant; every AFib melody leaves the scale for 31–66% of its notes, and 68 of its 111 chords are tense or chaotic. The emotion model reads 7 of 7 normal clips as calm and 6 of 7 AFib clips as tense (Chapter 8).
3. **A data-quality finding that changed the method.** Taking the first 30 s of each record made two "normal" clips *more* irregular than their AFib counterparts (record 04015: 199 ms against 105 ms RMSSD); choosing the steadiest and best-detected windows resolved this but favours separation (Chapters 3, 11 and 13).
4. **A control record that disagrees with its label.** In `mitdb` 219 the steadiest "normal" window has an RMSSD of 270.6 ms, nearly twice its AFib clip (145.9 ms), with 133 non-conducted P-waves the label misses (Chapter 10).
5. **Evidence that pretrained music-emotion models disagree here.** Our model, Essentia and music2emo all hear a difference, but no two agree on both axes: Essentia rates the AFib piece higher in valence in 7 of 7 recordings, music2emo lower in 6 of 7. These numbers were not re-run with the current code (Chapter 9).
6. **A blinded listening-study design** (16 clips, the 14 plus both 219 clips as hidden control; four questions per clip), built but with **no listener recorded** (Chapter 12).

## 1.6 What this report does not claim

- **It does not detect atrial fibrillation**; R-R-based algorithms do that better.
- **It does not show that listeners hear the difference**; all results measure the system's own output.
- **It does not show that the detected emotion matches a person's feelings.** The recordings (1975–1983) carry no emotion data; a calm person with AFib would yield tense music.
- **It does not establish that the mapping holds for healthy hearts**, where relaxed breathing *raises* variability (Chapter 13).
- **Its emotion model was calibrated on the clips it is scored on**, so 7-of-7 calm and 6-of-7 tense is not out-of-sample (Chapters 6, 13).
- **It does not show that music adds anything beyond plain HRV.**

## 1.7 Organisation of the report

Chapters 2 and 3: background and data; 4 to 6: mapping and emotion model; 7 to 9: protocol and results; 10 to 12: case studies, verification, listening study; 13: discussion.
