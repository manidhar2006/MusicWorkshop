# 13. Discussion, limitations, ethics, conclusion and future work

This chapter states what was shown and not shown (13.1–13.2), consolidates the limitations (13.3), assesses each intended use (13.4), discusses ethics (13.5), concludes (13.6), and lists future work (13.7).

## 13.1 What was shown

| | Question | What the evidence supports |
|---|---|---|
| RQ1 | Does a steady heart produce clearly different music from an irregular one? | **Yes, in structure.** On 14 clips from 7 recordings, every normal melody stays on the scale and every AFib melody leaves it for 31–66% of its notes. All 67 normal-clip chords are consonant and 68 of 111 AFib chords are tense or chaotic (Chapters 4, 5, 8). **Not shown for a listener** (Chapter 12) |
| RQ2 | Does the emotion read from the music move consistently with the heart's rhythm? | **Yes, for our model, on these clips.** 7 of 7 normal clips read as calm and 6 of 7 AFib clips as tense, and every AFib clip has lower valence and higher arousal than its recording's normal clip (Chapter 8). The model's ranges were fitted on these clips, so this is not a held-out test |
| RQ3 | Do independent models hear the same emotion? | **Partly.** All three hear a difference in every recording, and no two agree on both axes (Chapter 9). These cross-model numbers were not re-run |
| RQ4 | Does the emotion of the music match how the person felt? | **Not tested.** The data contains no emotion reports |

*Table 13.1. Research questions (Chapter 7) and evidence.*

## 13.2 What was not shown

1. **That any listener can hear any of this** (Chapter 12).
2. **That the music's emotion reflects the person's.** The databases hold no emotional data, and a calm person with AFib would produce tense music.
3. **That the mapping is safe for healthy hearts** (13.3.1).
4. **That routing through music adds anything beyond plain HRV** (Section 6.6); no comparison with any HRV statistic was made.
5. **That the results generalise:** fourteen clips from seven recordings of six people, one hospital, 1975–1983.
6. **That the model is right where the pretrained models disagree.** There is no ground truth apart from what listeners say.
7. **That the separation does not owe to the design** (Sections 3.4.3 and 6.7.1); the extent is unmeasured.

## 13.3 Limitations

### 13.3.1 The healthy-heart problem

The mapping reads irregularity as tension, which fits an arrhythmia and may not fit a healthy heart. Respiratory sinus arrhythmia, a normal sign of vagal activity, *raises* beat-to-beat variability at roughly 0.15–0.4 Hz [TaskForce1996], while acute stress tends to *lower* it. A calm, healthy person breathing slowly could therefore produce tense music, the reverse of what the person feels. No healthy recording has been run, so this is a stated limitation and not a measured one; its size depends on how the five-beat running mean (Section 4.3.1) absorbs breathing-rate variability, which is unexamined (item 5 of 13.7).

### 13.3.2 Consolidated limitations

| Group | Limitation | Section |
|---|---|---|
| **Data** | 14 clips, 7 recordings, 6 people; adult cardiac patients, one hospital, 1975–1983 | 3.6, 7.2 |
| | Only 5 of 21 eligible `afdb` records used | 3.6 |
| | Records 201 and 202 are one man on heart-slowing drugs | 3.4.4, 10.3 |
| | `afdb` beat marks unaudited; marks in 08455 sit off the R apex | 3.1, 10.2.2 |
| | 30-second clips, short by HRV-research standards | 2.1.3, 3.5 |
| | First ECG lead only | 3.6 |
| **Selection** | Steadiest normal window favours separation; no comparison with other rules | 3.4.3 |
| | Record 219 held out after inspection | 3.4.5 |
| **Rhythm and rate** | AFib clips are faster in every recording; irregularity and rate cannot be separated | 3.5, 6.4, 9.5 |
| **Model** | Ranges and chord thresholds fitted on the scored clips; no held-out test | 5.1.3, 6.7.1 |
| | Parameters chosen, never swept or tuned by ear; sensitivity unknown | 4.6, 5.6 |
| | Output is a function of the R-R intervals alone; cannot tell causes of variability apart | 6.6 |
| | Sharp quadrant rule, no uncertainty; both axes saturate | 6.7.2 |
| | Mapping needs one-beat lookahead, so cannot run live as built | 4.2 |
| | Healthy hearts untested | 13.3.1 |
| **Music** | Western tonal conventions throughout | 4.6, 6.7.3 |
| | Whole-scale consonance over the whole progression assumed, not tested | 4.3.4 |
| | One soundfont; mix measured on one record | 5.4.3, 5.6 |
| **Cross-model** | Pretrained models used outside their domain; they disagree | 9.5 |
| | Essentia and music2emo results not re-run | 7.6, 9 |
| | Arrangement results partly circular | 5.3, 9.2.2 |
| **Evaluation** | No listener; every result is a measurement of the system's own output | 12 |
| | No comparison with plain HRV; no baselines | 13.2 |
| | Study design has weaknesses (chance level, test floor, fixed order) | 12.6 |
| **Engineering** | No automated tests; open defects (Windows soundfont path, `essentia-tensorflow` pin, gallery images) | 11.4 |

*Table 13.2. Limitations.*

### 13.3.3 A note on what the report could not do

Remedies are in 13.7.

## 13.4 How far each intended use is supported

| Intended use | What the evidence supports | What is missing |
|---|---|---|
| **Inner-emotion awareness** (Chapter 1) | **Not supported.** RQ4 is untested; the healthy-heart concern is unresolved | Emotion-labelled data and a subject-independent evaluation (13.7) |
| **Teaching**: recognising rhythm disorders by ear | **Plausible, untested.** The music differs structurally between normal and AFib in every recording | A study with learners (the listening study would show whether untrained ears separate the clips); a comparison with existing teaching aids |
| **Accessibility** for visually impaired clinicians and technicians | **Untested.** Only 30-second clips of two rhythms from public databases were made | Clinical recordings, more rhythms, a study with the intended users, and a comparison with existing ECG auditory tools (Chapter 2) |
| **Eyes-free monitoring**, like a pulse-oximeter beep with more information | **Untested.** The mapping needs one beat of lookahead and was only run on 30-second clips | A live mode, a study of continuous listening, and an assessment of alarm fatigue |

*Table 13.3. Intended uses and the evidence for each.*

The work supports the claim that *the music differs*, not yet what that difference does for a person.

## 13.5 Ethics

### 13.5.1 The data

All example recordings are public, from adult heart patients at one Boston hospital, 1975–1983, under the Open Data Commons Attribution License 1.0, with attribution to PhysioNet [Goldberger2000] and the database papers [MoodyMark1983; MoodyMark2001]. They contain no names or emotion data.

### 13.5.2 A person's own recording

An ECG is personal health data. Analyse someone's recording only with their consent; outputs for a person's own files belong in `output/analysis/`, kept out of version control, and must never be committed or shared without permission. The repository holds public-database results only.

### 13.5.3 The risk of a label

Calling a person's music "tense" can be taken as a statement about the person. It cannot tell a cause of irregularity from an emotion (Chapters 2 and 10), is unvalidated against what anyone felt (RQ4), and could err systematically for healthy hearts (13.3.1). The detected emotion is the *character of the heart's rhythm as music*, never a verdict on how someone feels. This is a proof of concept, not a medical device, and nothing in it is validated for diagnosis.

### 13.5.4 Use with a specific group

One motivation was a non-verbal window into emotion for, say, autistic people who find it hard to describe their feelings; research in this direction (see References) works from HRV measures validated in that population. Before use with any specific group it must be validated in that group (the model was calibrated on 14 clips from cardiac patients); compared with plain HRV, which should be used for any assistive purpose if it does as well; and covered by ethical review, consent and, for children, assent, designed with the people concerned.

### 13.5.5 The listening study

The form is anonymous and voluntary. No ethical review is recorded; any review the course requires should come first. Responses are kept out of version control.

## 13.6 Conclusion

We built a complete, transparent system that turns a heartbeat into music, and a rule-based model that reads an emotion from the melody. On 14 clips from seven recordings of six heart patients, every AFib clip's music differed from its recording's normal clip in the intended direction, our model read all seven normal clips as calm and six of seven AFib clips as tense, and two pretrained models heard a difference in every recording without agreeing on what it meant.

The system does less than the title suggests. **It detects how calm or agitated the heart's rhythm sounds, and names that with the vocabulary of music emotion.** Whether that matches the person's inner emotion is a hypothesis, not a finding, and the data here cannot test it; whether a listener hears the difference is untested too.

Two strengths do not depend on the untested claims: every decision is checkable and the chain reproduces exactly, and mistakes are recorded openly (Chapter 11). The music reports only beat timing, so it can help *notice* what a label may not carry (Chapter 10). The claim is not that it detects atrial fibrillation, which dedicated algorithms already do, but that.

## 13.7 Future work

Items 1–8 are from the project's plans; 9–13 were identified here and not carried out.

1. **Run the listening study** (Chapter 12, with Section 12.7's changes).
2. **Re-run Essentia and music2emo** on the regenerated audio.
3. **Widen the evidence:** 21 of 23 signal-bearing `afdb` records have 30 s of both rhythms; 5 are used.
4. **Tune by ear:** the 12% threshold, 85% note length, chord thresholds and instruments were never judged by sound.
5. **A mapping for healthy hearts** separating breathing-locked from erratic variability by time scale (13.3.1).
6. **Validate against self-reported emotion** (WESAD [Schmidt2018], DREAMER [Katsigiannis2018] and AMIGOS [Miranda2021]) with plain HRV as baseline and held-out participants; beyond a single course.
7. **A live mode** with a chest strap, needing a solution to the one-beat lookahead of Section 4.2.
8. *(From the proposal, optional)* Let a language model suggest alternative mappings.
9. **Compare window-selection rules** (steadiest, random, first) to measure how much separation comes from selection (Section 3.4.3).
10. **Calibrate the model out of sample** (leave one recording out), replacing Section 6.7.1's circular calibration.
11. **Compare with HRV statistics directly** (RMSSD, coefficient of variation, pNN50): does the route through music add anything?
12. **Sweep the parameters** (12% threshold, five-beat window, weights).
13. **Repair the open defects** of Table 11.3 and add tests, starting with the rule demonstration table of Section 4.3.3.

---

**Source check.** Table 13.3 is this report's own judgement. The healthy-heart reasoning is from `README.md` §8.2, `project_description.md` §12 and §16 and [TaskForce1996]; the dependence on the five-beat mean is our untested inference. Nothing was run.
