# 9. Cross-model comparison

This chapter asks whether two independent, pretrained music-emotion models, Essentia and music2emo, hear the same emotion as our own model (research question RQ3, Chapter 7).

**The numbers in this chapter are saved outputs of the first implementation (`project_description.md` §11.2–§11.4, with the one correction in Section 9.1) and were NOT re-run with the current code** (Section 7.6).

## 9.1 The two models and the setup

**Essentia** [Bogdanov2013] was run on two renders of every piece: the plain piano melody and the full arrangement. It gives four mood probabilities from 0 to 1 (happy, sad, relaxed, aggressive), computed from Discogs-EffNet embeddings [AlonsoJimenez2022], and a valence and arousal estimate on a 1–9 scale (5 is neutral) from a regressor trained on the DEAM dataset [Aljanaki2017], computed from MusiCNN embeddings.

**music2emo** [Kang2025] was run on the plain piano melody only. It gives valence and arousal on a 1–9 scale and mood and theme tags, and ran in its own environment of about 2.3 GB.

**The correction.** Each Essentia mood classifier outputs two probabilities in a model-specific order (`happy, non_happy`; `non_sad, sad`; `non_relaxed, relaxed`; `aggressive, not_aggressive`). The first implementation always read the first column, which gave the opposite of the mood for *sad* and *relaxed*. The saved values were corrected on 1 October 2026 as one minus the saved value (Section 7.6); the valence/arousal regressor was already correct, and two published claims that depended on the inversion were withdrawn (Chapter 11). All Essentia values here are the corrected ones.

## 9.2 Essentia

### 9.2.1 The plain melody

Table 9.1 gives Essentia's reading of the plain melody.

| Recording | Rhythm | Happy | Sad | Relaxed | Aggressive | Valence | Arousal |
|---|---|---|---|---|---|---|---|
| afdb 04015 | normal | 0.055 | 0.705 | 0.920 | 0.053 | 3.64 | 3.75 |
| afdb 04015 | AFib | 0.139 | 0.504 | 0.815 | 0.135 | 4.18 | 4.20 |
| afdb 04043 | normal | 0.039 | 0.629 | 0.881 | 0.079 | 3.72 | 3.79 |
| afdb 04043 | AFib | 0.119 | 0.462 | 0.764 | 0.156 | 4.07 | 4.12 |
| afdb 04126 | normal | 0.062 | 0.674 | 0.913 | 0.055 | 3.56 | 3.69 |
| afdb 04126 | AFib | 0.127 | 0.522 | 0.819 | 0.139 | 4.51 | 4.36 |
| afdb 06995 | normal | 0.057 | 0.681 | 0.918 | 0.058 | 3.59 | 3.68 |
| afdb 06995 | AFib | 0.101 | 0.404 | 0.813 | 0.189 | 3.92 | 4.17 |
| afdb 08455 | normal | 0.052 | 0.710 | 0.922 | 0.046 | 3.56 | 3.74 |
| afdb 08455 | AFib | 0.104 | 0.531 | 0.798 | 0.144 | 3.91 | 3.94 |
| mitdb 201 | normal | 0.041 | 0.676 | 0.896 | 0.121 | 3.25 | 3.67 |
| mitdb 201 | AFib | 0.095 | 0.488 | 0.805 | 0.154 | 3.76 | 3.83 |
| mitdb 202 | normal | 0.042 | 0.619 | 0.894 | 0.115 | 3.37 | 3.66 |
| mitdb 202 | AFib | 0.124 | 0.374 | 0.684 | 0.256 | 4.14 | 4.21 |

*Table 9.1. Essentia on the plain melody (mood probabilities 0–1; valence and arousal 1–9, corrected values). From `project_description.md` §11.2.*

- **Essentia hears every piece as mostly calm.** "Relaxed" is the strongest of the four moods in all 28 renders (14 melodies and 14 arrangements), and for every melody the valence and arousal are below the neutral 5.
- **Every AFib melody sounds livelier than the same recording's normal melody.** In all 7 recordings the AFib melody is happier, more aggressive, less sad, less relaxed, higher in valence and higher in arousal. That is 42 of 42 comparisons. The ranges are happy 0.10–0.14 for AFib against 0.04–0.06 for normal, aggressive 0.14–0.26 against 0.05–0.12, sad 0.37–0.53 against 0.62–0.71, and relaxed 0.68–0.82 against 0.88–0.92.
- **The differences are modest.** The AFib melodies remain mostly "relaxed" (0.68 or more), and the valence and arousal differences are at most about one point on the 9-point scale.

### 9.2.2 The full arrangement

Table 9.2 gives Essentia's reading of the arrangement.

| Recording | Rhythm | Happy | Sad | Relaxed | Aggressive | Valence | Arousal |
|---|---|---|---|---|---|---|---|
| afdb 04015 | normal | 0.024 | 0.900 | 0.968 | 0.013 | 3.90 | 3.75 |
| afdb 04015 | AFib | 0.231 | 0.521 | 0.683 | 0.161 | 5.30 | 4.46 |
| afdb 04043 | normal | 0.027 | 0.905 | 0.966 | 0.020 | 4.06 | 3.79 |
| afdb 04043 | AFib | 0.198 | 0.556 | 0.712 | 0.171 | 4.71 | 4.60 |
| afdb 04126 | normal | 0.023 | 0.911 | 0.969 | 0.017 | 3.87 | 3.71 |
| afdb 04126 | AFib | 0.157 | 0.597 | 0.755 | 0.118 | 4.99 | 4.49 |
| afdb 06995 | normal | 0.018 | 0.925 | 0.973 | 0.013 | 3.99 | 3.69 |
| afdb 06995 | AFib | 0.208 | 0.484 | 0.697 | 0.151 | 5.42 | 4.57 |
| afdb 08455 | normal | 0.019 | 0.919 | 0.973 | 0.012 | 3.88 | 3.76 |
| afdb 08455 | AFib | 0.013 | 0.802 | 0.985 | 0.012 | 3.76 | 3.43 |
| mitdb 201 | normal | 0.019 | 0.908 | 0.977 | 0.011 | 3.67 | 3.68 |
| mitdb 201 | AFib | 0.131 | 0.590 | 0.776 | 0.155 | 4.65 | 4.35 |
| mitdb 202 | normal | 0.019 | 0.906 | 0.976 | 0.013 | 3.72 | 3.53 |
| mitdb 202 | AFib | 0.344 | 0.439 | 0.587 | 0.195 | 5.30 | 4.53 |

*Table 9.2. Essentia on the full arrangement (corrected values). From `project_description.md` §11.2.*

- **The arrangement widens the gap.** The normal arrangements are the calmest pieces of all: relaxed 0.97–0.98, sad 0.90–0.93, and happy and aggressive at most 0.03.
- **Six of the seven AFib arrangements stay lively.** Against the normal arrangements they are 7 to 15 times more aggressive (0.12–0.20 against 0.01–0.02) and 7 to 18 times happier (0.13–0.34 against 0.02–0.03). Three of them pass the neutral valence of 5 (04015, 06995 and 202).
- **The exception is again record 08455.** Its mild AFib clip got a marimba and mostly consonant chords, and every one of its four moods is at or below the normal arrangement's, except relaxed, which is higher (0.985 against 0.973).

**Caveat.** The arrangement results are partly circular, because our own model chose the melody instrument (Chapter 5): they show that the arrangement carries the intended character, not that our model's reading was right.

## 9.3 music2emo

Table 9.3 gives music2emo's reading of the plain melody.

| Recording | Rhythm | Valence | Arousal | Mood and theme tags |
|---|---|---|---|---|
| afdb 04015 | normal | 4.88 | 3.94 | dark, film, game, sad, slow |
| afdb 04015 | AFib | 4.24 | 3.86 | commercial, film, fun, funny, game, movie, sad |
| afdb 04043 | normal | 5.19 | 4.78 | dark, fun, game, powerful, slow |
| afdb 04043 | AFib | 3.90 | 3.23 | commercial, film, fun, funny, game, love, sad |
| afdb 04126 | normal | 5.00 | 4.40 | dark, fun, game, love, sad, slow |
| afdb 04126 | AFib | 4.61 | 3.87 | adventure, commercial, documentary, film, fun, funny, game, love, sad |
| afdb 06995 | normal | 5.15 | 4.49 | dark, fun, game, sad, slow |
| afdb 06995 | AFib | 4.15 | 3.28 | fun, game, love, sad |
| afdb 08455 | normal | 5.48 | 4.82 | dark, fun, game, slow |
| afdb 08455 | AFib | 4.09 | 3.40 | film, fun, game, love, sad |
| mitdb 201 | normal | 4.07 | 3.32 | dark, film, fun, game, sad, slow |
| mitdb 201 | AFib | 4.51 | 3.73 | commercial, fun, funny, game, love, sad |
| mitdb 202 | normal | 4.62 | 3.83 | dark, fun, game, sad, slow |
| mitdb 202 | AFib | 4.39 | 3.81 | commercial, film, fun, funny, game, happy, love, sad |

*Table 9.3. music2emo on the plain melody (valence and arousal 1–9). From `project_description.md` §11.3.*

- **Valence and arousal go the other way from Essentia's.** music2emo rates the AFib piece *lower* on both axes in 6 of 7 recordings. The exception is record 201 (more pleasant and more energetic). The arousal differences for 04015 (−0.08) and 202 (−0.02) are tiny.
- **Its tags point away from its own numbers.** Every normal piece is tagged "dark" and "slow", and no AFib piece carries either tag. The AFib pieces collect "love" (6 of 7), "funny" (5 of 7) and "commercial" (5 of 7), which is not consistent with their lower valence.

## 9.4 Do the three methods agree?

Table 9.4 shows the AFib-minus-normal difference per recording for each method.

| Recording | Ours: valence | Ours: arousal | Essentia: valence | Essentia: arousal | music2emo: valence | music2emo: arousal |
|---|---|---|---|---|---|---|
| afdb 04015 | −1.67 | +1.73 | +0.55 | +0.46 | −0.63 | −0.08 |
| afdb 04043 | −1.51 | +1.41 | +0.35 | +0.34 | −1.29 | −1.55 |
| afdb 04126 | −1.82 | +1.64 | +0.95 | +0.67 | −0.38 | −0.52 |
| afdb 06995 | −1.38 | +1.12 | +0.33 | +0.49 | −1.00 | −1.21 |
| afdb 08455 | −0.93 | +0.98 | +0.35 | +0.20 | −1.39 | −1.42 |
| mitdb 201 | −1.47 | +1.45 | +0.51 | +0.16 | +0.45 | +0.41 |
| mitdb 202 | −0.96 | +1.09 | +0.76 | +0.55 | −0.24 | −0.02 |

*Table 9.4. AFib minus normal, per recording. Positive means the AFib piece scores higher. Our model is on a −1 to 1 scale, the other two on 1 to 9, so only the signs are comparable. From `project_description.md` §11.4.*

Table 9.5 counts the direction of each method.

| Method | Valence, AFib vs normal | Arousal, AFib vs normal |
|---|---|---|
| Our model | lower in 7 of 7 | higher in 7 of 7 |
| Essentia | **higher** in 7 of 7 | higher in 7 of 7 |
| music2emo | lower in 6 of 7 | **lower** in 6 of 7 |

*Table 9.5. Direction of the AFib-versus-normal difference.*

- **All three methods hear a difference between the steady and the irregular heart, in every recording.** None returns the same reading for the two clips of a recording.
- **They disagree about which emotion that difference is.** Our model and music2emo agree on valence (AFib is less pleasant); our model and Essentia agree on arousal (AFib is more energetic); Essentia and music2emo agree on neither.
- **No two methods agree on both axes.**

Counted per recording (our own count from Table 9.4; saved differences can differ from the rounded entries by 0.01), our model and Essentia agree on arousal in 7 of 7 recordings and on valence in 0 of 7. Our model and music2emo agree on valence in 6 of 7 and on arousal in 1 of 7 (record 201). Essentia and music2emo agree on valence in 1 of 7 and on arousal in 1 of 7, both times record 201.

## 9.5 Why the models might disagree

The project description offers reasons 1 to 3 (`project_description.md` §12); reason 4 is ours. None was tested.

1. **Each model learned from different music and listeners** (DEAM, PMEmo, EMOMusic, MTG-Jamendo). Weak agreement between music-emotion models is a known open problem; we have not reviewed the literature on it.
2. **None of them has heard music like this.** The pieces are sparse, slow and synthetic; Essentia calls every piece "relaxed" and music2emo's tags contradict its numbers (Chapter 13).
3. **The pretrained models hear tempo, and ours deliberately does not.** In every recording the AFib clip is the faster one (101–160 bpm against 50–108), and faster music is classically heard as more energetic and often happier (Table 2.2). Essentia may be responding to rate, not irregularity; nothing in this data separates the two, because they move together in every recording.
4. **Sparse piano may not carry what these models read.** The plain melody is one piano note per heartbeat, 24 to 79 notes in 30 seconds. This is a possibility and no more.

**None of the three methods can be taken as the right answer.** There is no ground truth for the emotion of this music apart from what listeners say, and that study has not been run (Chapter 12). The emotion read from sonified heartbeats depends heavily on the reader, and our model is one reading among several.

## 9.6 What this chapter does and does not show

- **It shows** that all three methods respond to the difference between a recording's normal and AFib clips, and that they do not agree on its emotional meaning.
- **It does not show** that any is right, that tempo causes the disagreement, or that re-running the models would give the same results.
- **It does not validate our model,** nor does disagreement refute it. Our model is a transparent function of the R-R intervals (Chapter 6); the pretrained models are black boxes trained on other music.

---

**Sources.** Tables 9.1 to 9.5 are transcribed from `project_description.md` §11.2 to §11.4. The ratios "7 to 15 times more aggressive" and "7 to 18 times happier" are the project description's figures. Model descriptions: `README.md` §6.2 and `project_description.md` §9.3–§9.4. No model was run for this chapter.
