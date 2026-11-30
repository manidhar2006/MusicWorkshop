# 12. Listening study design

**No listener has been recorded. This chapter describes a study that has been designed and built, and has not been run.** There are no results in it, and none are implied.

## 12.1 Why the study exists

Everything in Chapters 8 and 9 measures the system's own output; no person has been asked whether any of it is audible, so "the music carries the character of the rhythm" is still an inference. The study separates two claims.

1. **Can listeners hear the irregularity?** Do they rate the AFib melody as less steady than the same recording's normal melody?
2. **Does it change how they feel?** Do they rate it lower in pleasantness and higher in energy, as our model predicts?

If only the first holds, the mapping is audible but not affective; if neither, it is measurable but not perceptible.

## 12.2 How the study is built

### 12.2.1 The clips

- **Sixteen clips:** the 14 published pieces plus both record 219 clips as a hidden control (Chapter 10).
- **Plain melody on piano,** never the arrangement or the instrument our model chose, which would make the test circular (Section 5.3).
- **Renamed** `clip_01` to `clip_16` in one fixed random order (`presentation_order`, seeded with 20261008): no two clips from one record adjacent, no rhythm four deep.
- **Level-matched** to −23 LUFS by a single gain per clip (Section 11.2.5, Table 11.2).
- **Format:** mono MP3 at 96 kbps, about 380 KB per clip, 8.6 minutes in total.
- **Key:** `output/listening_study/KEY.csv` (recording, rhythm, model verdict), never shown to participants.

| Clip | Recording | Rhythm | Clip | Recording | Rhythm |
|---|---|---|---|---|---|
| 01 | mitdb 219 (control) | labelled normal | 09 | mitdb 219 (control) | labelled AFib |
| 02 | mitdb 202 | AFib | 10 | afdb 06995 | AFib |
| 03 | afdb 04015 | AFib | 11 | afdb 04126 | normal |
| 04 | afdb 08455 | AFib | 12 | mitdb 202 | normal |
| 05 | afdb 04043 | normal | 13 | afdb 04043 | AFib |
| 06 | mitdb 201 | normal | 14 | afdb 04126 | AFib |
| 07 | afdb 08455 | normal | 15 | afdb 06995 | normal |
| 08 | mitdb 201 | AFib | 16 | afdb 04015 | normal |

*Table 12.1. The blinded clip order, from `output/listening_study/KEY.csv`. The key is shown here because the report is not a participant document.*

### 12.2.2 The form

A Google Form (`listening_study_questions.md`) asks for headphones, says answers are anonymous and voluntary, and withholds the origin of the music. It opens with years of formal musical training (0 to 40) and the listening device, then gives sixteen sections, each with a link to a clip and the four questions below, and ends with a debrief. Participants are told nothing about hearts until they finish. Every question is required, no emails are collected, and the clips are to be hosted on Google Drive ("Anyone with the link, Viewer"). The question file is complete, but the log lists building and circulating the form as remaining steps (`Progress.md`), and we have no record that it has been built.

## 12.3 The four questions

| # | Question | Scale | What it measures |
|---|---|---|---|
| 1 | How pleasant does it sound? | 1 (very unpleasant) to 9 (very pleasant) | Valence |
| 2 | How energetic does it sound? | 1 (very calm) to 9 (very energetic) | Arousal |
| 3 | Which word fits best? | calm, tense, happy, sad | Quadrant, forced choice |
| 4 | How steady was the rhythm? | 1 (very irregular) to 9 (very steady) | Perceived irregularity |

*Table 12.2. The four questions (`listening_study_questions.md` §4 and §6).*

The 1–9 scales are those of DEAP, DREAMER and MAHNOB-HCI, and the words are the project's quadrant labels. Question 4 separates "can they hear it" from "does it move them". Ratings convert to the model's scale by $(x - 5)/4$, so 1 to 9 becomes −1 to +1.

## 12.4 How the responses would be analysed

The notebook reads a Google Forms export (`responses.csv`; cell 56, `analyse_ratings`) and reports four things.

1. **Spearman correlation** between the model's valence and arousal and the listeners' mean ratings across clips.
2. **Paired comparison per recording** (219 excluded): AFib minus normal on pleasantness, energy and steadiness, with a Wilcoxon signed-rank test when there are at least five recordings. Expected directions: lower, higher, lower.
3. **Forced-choice hit rate** against the 25% chance level, by a one-sided exact binomial test.
4. **The 219 control:** mean steadiness of the clip labelled normal against the one labelled AFib.

The code was exercised only on **synthetic listeners** (Table 11.2) and never on real responses. The project's documents recommend 20 to 30 listeners because the main test is paired; no power calculation was done.

## 12.5 What each outcome would mean

| Outcome | What it would mean |
|---|---|
| Listeners track the model on both axes, and hear the AFib clips as less steady | The translation works end to end. The sonification reaches an untrained ear |
| Listeners hear the irregularity, but their emotion ratings do not move | The mapping is audible but not affective. The break is located precisely |
| Listeners hear nothing reliable | The mapping is measurable but not perceptible. A real finding about sonification design. Plausible culprits: 30 seconds is too short, or the pentatonic constraint flattens the difference |
| Only trained musicians separate the clips | The information is there but needs a trained ear |

*Table 12.3. Outcomes of the study.*

The training question lets the fourth outcome be checked. If listeners rate the clip labelled *normal* as the less steady of the two 219 clips, the finding upgrades from "our algorithm disagreed with a database label" to "human listeners agreed with our algorithm against the label" (an expectation recorded before any listener was heard); if not, it stays an observation about the algorithm.

## 12.6 Weaknesses of the design

Reading the analysis code against the key shows weaknesses the project's documents do not discuss. None was fixed.

1. **The 25% chance level is the wrong baseline.** The model's quadrant for the 16 clips is calm for 8, tense for 7, happy for 1 and sad for none. Answering "calm" throughout matches the model on 8 of 16, or 50%, and "tense" throughout on 7 of 16, or 44%, while hearing nothing.
2. **The paired test has a floor.** With seven recordings the smallest attainable two-sided exact Wilcoxon p is 2/128 = 0.0156 (our arithmetic, assuming no ties or zeros), reached only if all seven differences share a sign. More listeners do not lower it, and one recording going the other way loses p below 0.05.
3. **The seven recordings are six people** (records 201 and 202, Chapter 10), so the differences are not independent.
4. **The Spearman correlation mixes** between-recording and between-rhythm effects, can be driven by the normal-versus-AFib split alone, and includes the two 219 clips, whose model values run opposite to the others.
5. **One fixed order,** so order and fatigue effects cannot be averaged out.
6. **Uneven word use:** "calm" and "sad" are plausible defaults for slow piano, and the model produces no sad clip, so every "sad" answer is a miss.
7. **Uncontrolled conditions:** online listening on the listener's own device, one soundfont's piano, a Western recruiting pool and mapping (Chapter 4).
8. **Ethics:** anonymous and voluntary, but no ethical review is recorded (Section 13.5.5).

## 12.7 What would make the study more informative

These changes were not made: a contingency analysis of listener word against rhythm, or against the model's quadrant with listeners' own base rates removed, in place of the hit rate; a plot of every per-recording difference and counterbalanced clip order; treating records 201 and 202 as one unit, which leaves six differences and a minimum two-sided exact p of 2/64 = 0.031; and stating in advance what counts as success on each of the four outcomes.

---

**Source check.** Design from `listening_study_questions.md`, `README.md` §8.3 and §9.5, `project_description.md` §13.1, `Plan.md` §6 and `Progress.md`; Table 12.1 from `KEY.csv`, whose `model_quadrant` column gives the counts in 12.6; analysis from notebook cell 56. The p-values are arithmetic, 2 × (1/2)⁷ and 2 × (1/2)⁶ with no ties. That the form may not have been built is an inference from the log, and 12.6 is this report's own reading. Nothing was run.
