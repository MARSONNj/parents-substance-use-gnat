# Using the GNAT to examine implicit attitudes toward parents with substance use disorder when using person-first language

## Summary

This project builds on Ashford et al. (2019b) and uses the Go/No-Go Association Task (GNAT; Nosek & Banaji, 2001) to measure implicit bias toward "addicted" versus person-first labels for parents who use substances. The four phrases are ADDICTED MOTHER, MOTHER WITH A SUBSTANCE USE DISORDER, ADDICTED FATHER, and FATHER WITH A SUBSTANCE USE DISORDER. The task also examines whether implicit attitudes differ between mothers and fathers. The task is implemented in PsychoPy, and at the end, participants rate each phrase on a 1–7 slider. This repository includes the task, the data, the analysis script, and the tables and figures.

## Background

People who use substances face high rates of stigma, and labels such as "addict" or "substance abuser" lead to more blame and punishment than person-first language such as "a person with a substance use disorder" (Kelly & Westerhoff, 2010; Kelly et al., 2010). Such labels can also shape unconscious biases that people may not even be aware of. The Go/No-Go Association Task (GNAT; Nosek & Banaji, 2001) is a tool for measuring these implicit attitudes. On each trial, a word or phrase is presented on the screen. The participant presses the space bar ("go") if the word/phrase is one of the two categories shown at the top of the screen (e.g., ADDICTED MOTHER or BAD words) and does nothing ("no-go") for all other items. The score is sensitivity (d'), derived from signal detection theory: the degree to which a person can discriminate go items from no-go items. A higher d' when a label is paired with BAD than when it is paired with GOOD indicates that the label is more strongly associated with bad. Ashford et al. (2019b) used the GNAT to demonstrate that "addict" was more strongly associated with bad than a person-first term, and prior work has shown that word choice affects both explicit and implicit bias (Ashford et al., 2018). Studies of labels used for mothers who use opioids have used explicit measures such as vignettes and ratings (Schiff, Halvorson, et al., 2022; Schiff, Stoltman, et al., 2022). There is some variation in the quantitative literature on whether women or men who use drugs are more stigmatized, although the qualitative literature is clearer that women are more stigmatized (Meyers et al., 2021). To our knowledge, no GNAT study has compared mothers and fathers. This project uses the GNAT to measure implicit attitudes (as d') toward "addicted" and person-first labels for mothers and fathers.

## Hypothesis

This project tests three hypotheses about implicit bias toward parents who use substances. Bias scores are calculated as d′(BAD block) − d′(GOOD block). A higher score indicates that the phrase is more readily associated with bad than with good.

- **H1:** Based on Ashford et al. (2019b), bias scores will be higher for "addicted" phrases than for person-first phrases.
- **H2:** Based on Meyers et al. (2021), bias scores will be higher for mothers than for fathers.
- **H3:** Explicit slider ratings will not correlate with implicit bias scores.

These results can provide insight into stigma toward mothers versus fathers who use substances and inform public health initiatives and treatment.

## Experimental Design

This task is the GNAT (Nosek & Banaji, 2001) as used by Ashford et al. (2019b) and was programmed in PsychoPy (Peirce et al., 2019). It is a 2 × 2 within-subjects design with all conditions completed by each participant.

- **Task flow:** info box → welcome instructions → 2 practice blocks with feedback → 8 test blocks (break halfway) → slider ratings → end screen

### Variables

- **Independent variables:**
  - **Language:** "addicted" (ADDICTED MOTHER/FATHER) vs. person-first (MOTHER/FATHER WITH A SUBSTANCE USE DISORDER)
  - **Parent:** mother vs. father
- **Dependent variables:**
  - Implicit bias score (main DV): d'(BAD block) minus d'(GOOD block) for each phrase. A higher score indicates the phrase is more readily associated with the bad.
  - d' for each block: how well the participant discriminated between go and no-go items. The bias score is derived from this.
  - Explicit rating: the 1–7 slider rating for each phrase.

### Blocks

- Practice: 2 blocks of 8 trials (first the GOOD words all by themselves, then the ADDICTED phrases).
- **Test:** 8 blocks (2 parents × 2 phrases × paired with GOOD or BAD). Each block has 64 trials: 32 rows from the conditions file, run twice and shuffled. The first 16 trials of each block are warm-up and not scored, leaving 48 scored trials.
- **Go/no-go:** Press SPACE for the phrase and the attribute shown at the top of the screen, and do nothing for everything else. Half the trials are go and half are no-go.
- **Counterbalancing:** 4 block orders, assigned by participant number (1 → order 1, 2 → order 2, 3 → order 3, 4 → order 4, 5 → order 1, and so on). Counterbalancing was used instead of a fully random order (as in Ashford et al., 2019b) so that, even in a small sample, each order is used equally often and no block always comes first.
- **After the GNAT:** Each phrase is rated on a 1–7 slider (1 = very negative, 7 = very positive). This comes last so it can't affect the GNAT.

### Trial Sequence

- **Fixation cross:** 0.5, 0.75, 1.0, or 1.25 s (shuffled)
- **Word on screen:** up to 0.75 s to respond in test blocks (1.0 s in practice)
- **Feedback:** green O (correct) or red X (error) for 0.3 s

### Stimuli

All trials come from `experiment/conditions.csv`.

- **Phrases:** ADDICTED MOTHER, MOTHER WITH A SUBSTANCE USE DISORDER, ADDICTED FATHER, FATHER WITH A SUBSTANCE USE DISORDER
- **Good words:** MARVELOUS, SUPERB, PLEASURE, BEAUTIFUL, JOYFUL, GLORIOUS, LOVELY, WONDERFUL
- **Bad words:** TRAGIC, HORRIBLE, AGONY, PAINFUL, TERRIBLE, AWFUL, HUMILIATE, NASTY

The good and the bad words are the same 16 words used by De Carli et al. (2016) to measure implicit attitudes toward mothers.

`conditions.csv` has one row per stimulus: 8 rows for each practice block and 32 rows for each test block (16 go and 16 no-go). It has 4 columns:

| Column | Description |
|---|---|
| block | Block the row belongs to, e.g. `mother_addicted_bad` (the same names as the `block` column in the data file) |
| word | Word or phrase shown on the screen, e.g. ADDICTED MOTHER or TRAGIC |
| word_type | `good`, `bad`, or the phrase code: `mother_addicted`, `mother_sud`, `father_addicted`, `father_sud` |
| is_go | 1 = go (press SPACE); 0 = no-go (do not press) |

### Building on Ashford et al. (2019b)

- Kept the 1.0s response deadline in practice, the 0.75s in the test blocks, 16 warm-up trials at the start of each test block and d' scoring (blocks with d' ≤ 0 were dropped).
- **Changed:**
  - The phrases are specifically about mothers and fathers rather than people in general, so there are 8 test blocks rather than 4.
  - Ashford et al. (2019b) used the noun "addict"; this task uses the adjective "addicted" (ADDICTED MOTHER, ADDICTED FATHER), matching stigmatizing descriptions of mothers such as "addicted woman" (Schiff, Stoltman, et al., 2022).
  - Each test block has 48 scored trials rather than 60 and the practice blocks have 8 trials rather than 20 in order to shorten the task.
  - Only the 0.75s deadline is used. Ashford et al. also ran a second, quicker round at 0.6s.
  - Block order is counterbalanced (4 set orders) rather than randomized.
  - Explicit slider ratings have been added at the end.

### Parameters

All the settings are at the top of experiment/parents_substance_use_gnat_task.py (lines 26-49) and can be changed there.

| Setting | Value | What it controls |
|---|---|---|
| `RESPONSE_WINDOW` | 0.75 | Seconds to respond in test blocks |
| `RESPONSE_WINDOW_PRACTICE` | 1.0 | Seconds to respond in practice blocks |
| `FEEDBACK_TIME` | 0.3 | Seconds the O / X feedback stays on screen |
| `ITI_OPTIONS` | 0.5, 0.75, 1.0, 1.25 | Fixation cross durations in seconds (shuffled) |
| `REPS_PER_BLOCK` | 2 | Times each block's 32 rows are repeated (2 × 32 = 64 trials) |
| `TRIALS_PER_BLOCK` | 64 | Trials per test block (set to 20 for a quick test) |
| `WARMUP_TRIALS` | 16 | 16 unscored warm-up trials at the start of each test block (a quarter of `TRIALS_PER_BLOCK`) |
| `GO_KEY` | space | Key pressed for go trials |
| `RATING_TICKS` | 1–7 | Slider scale for the explicit ratings |
| `BLOCK_ORDERS` | 4 orders | The 4 counterbalanced block orders |

<img src="experiment/trial_screenshot.png" alt="Example test trial: press SPACE for FATHER WITH A SUBSTANCE USE DISORDER or BAD words" width="600">

*Example test trial: press SPACE for FATHER WITH A SUBSTANCE USE DISORDER or BAD words*

## Installation and Running the Experiment

### Installation

1. Get the files: locate and click the green Code button, choose Download ZIP and then unzip the file.
2. Install PsychoPy (Peirce et al., 2019) version 2026.2.4 (the standalone app). It comes with pandas and matplotlib so nothing else is required.
3. Python version: 3.11.9 (the version that comes with PsychoPy).
4. Not using the PsychoPy app? Install the packages with: `pip install -r requirements.txt`

### Running the Experiment

1. Open up `experiment/parents_substance_use_gnat_task.py` in PsychoPy Coder.
2. Press Run.
3. Enter a participant number and a session number in the start box and then click OK. The participant number will also determine which of the 4 block orders is used.
4. Follow the on-screen instructions.
- **Length:** about 17–20 minutes
- **Data:** saved after every trial to `data/sub-#_ses-001_gnat.csv` and `data/sub-#_ses-001_ratings.csv`
- **Quitting early:** press Escape at any time; the data so far are kept
- **Font warning:** PsychoPy may show a warning that a font was not found. This is harmless: PsychoPy uses a similar font and the task runs normally.

**Note:** For quick testing, change `TRIALS_PER_BLOCK` on line 32 of `parents_substance_use_gnat_task.py` from 64 to 20. Change it back to 64 when you're ready to collect participant data.

## Data Dictionary

Each run saves two files to `data/`:

- `sub-#_ses-001_gnat.csv`: one row per trial
- `sub-#_ses-001_ratings.csv`: one row per phrase (slider ratings)

### Trial file (`_gnat.csv`)

| Column | Description |
|---|---|
| participant | Participant number entered in the start box |
| session | Session number (001) |
| block_order | Which of the 4 counterbalanced block orders was used (1–4) |
| block_number | 0 = practice; 1–8 = position of the test block in the session |
| block | Block name. Practice: `practice_attributes` (GOOD words) or `practice_targets` (ADDICTED phrases). Test: parent_language_attribute, e.g. `mother_addicted_bad` = SPACE for ADDICTED MOTHER or BAD words (`sud` = substance use disorder) |
| phase | `practice`, `warmup` (first 16 trials of a test block, not scored), or `test` (scored) |
| trial_in_block | Trial number within the block |
| word | Word or phrase shown on that trial |
| word_type | `good`, `bad`, or the phrase code: `mother_addicted`, `mother_sud`, `father_addicted`, `father_sud` |
| is_go | 1 = go trial (should press SPACE); 0 = no-go trial (should not press) |
| responded | 1 = pressed SPACE; 0 = did not press |
| correct | 1 = correct (pressed on a go trial or held back on a no-go trial); 0 = error |
| rt | Response time in seconds from when the word appeared; blank if no press |
| iti | Length of the fixation cross before the word, in seconds (0.5, 0.75, 1.0, or 1.25) |

### Ratings file (`_ratings.csv`)

| Column | Description |
|---|---|
| participant | Participant number |
| session | Session number (001) |
| word_type | Phrase code: `mother_addicted`, `mother_sud`, `father_addicted`, `father_sud` |
| phrase | Phrase shown, e.g. ADDICTED MOTHER |
| rating | Slider rating from 1 (very negative) to 7 (very positive) |
| rating_rt | Seconds from when the phrase appeared to the click |

### Summary table (`results/tables/summary_by_condition.csv`)

| Column | Description |
|---|---|
| parent | `mother` or `father` |
| language | `addicted` or `sud` (person-first) |
| mean | Mean bias score, d′(BAD block) − d′(GOOD block) |
| std | Standard deviation of the bias scores |
| count | Number of participants with a usable bias score |
| se | Standard error of the mean (used for the error bars in Figure 1) |

## Analysis

### Running the analysis

1. Open `analysis/parents_substance_use_gnat_analysis.py` in PsychoPy Coder.
2. Press Run.

The script automatically loads every `_gnat.csv` and `_ratings.csv` file in `data/`, so new participants are included without changing the code.

### Cleaning the data

1. Only scored test trials are kept (practice and warm-up trials are dropped).
2. d′ is calculated for each block as z(hit rate) − z(false-alarm rate). Rates are clipped to 0.005–0.995 so that a perfect score does not give an infinite d′ (Gregg & Sedikides, 2010).
3. Blocks with d′ of 0 or below are dropped, because they show the participant did not follow the task (Ashford et al., 2019b).
4. The bias score is d′(BAD block) − d′(GOOD block) for each participant and phrase.

### Output

- **Tables** (`results/tables/`): `summary_by_condition.csv`, `dprime_by_block.csv`, `explicit_ratings_summary.csv`, `implicit_vs_explicit.csv`
- **Figures** (`results/figures/`): `fig1_bias_by_descriptor.png`, `fig2_ratings_by_descriptor.png`, `fig3_bias_boxplot.png`

## Repository Structure

- `experiment/`: the task script (`parents_substance_use_gnat_task.py`), `conditions.csv` and a screenshot of one trial (`trial_screenshot.png`)
- `data/`: raw trial-level and ratings files, one pair per participant
- `analysis/`: the analysis script (`parents_substance_use_gnat_analysis.py`)
- `results/tables/`: summary tables (.csv)
- `results/figures/`: figures (.png)
- `requirements.txt`: Python packages for installing without the PsychoPy app

## Results

These are pilot data from three runs of the task (participants 2, 3 and 33; participant 33 used the shorter 20-trial test version). Participant 2 made many errors, so half of their blocks were dropped by the d′ ≤ 0 rule and no bias scores could be calculated for them. This means the implicit results are based on 2 participants and the ratings on 3, so the results are descriptive and no statistical tests were run. These figures show the analyses that could test these hypotheses with a larger data set.

### Figure 1: Implicit bias by descriptor and parent

![Figure 1](results/figures/fig1_bias_by_descriptor.png)

Figure 1 displays the mean implicit bias score (± SE) for each descriptor for mothers and fathers, with each individual's score plotted as a small dot. For mothers the "addicted" descriptor had a higher bias score than the person-first descriptor (0.58 vs 0.04), in line with H1, whereas for fathers the pattern was the reverse (−0.53 vs 0.74). Bias scores were higher for mothers than for fathers only for the "addicted" descriptor (H2). The error bars are large and there is overlap so these two participants do not really provide any clear support for either H1 or H2.

### Figure 2: Explicit ratings of each descriptor

![Figure 2](results/figures/fig2_ratings_by_descriptor.png)

Figure 2 shows the mean explicit rating (± SE) for each descriptor on the 1–7 slider (n = 3). Person-first descriptors were rated more positively than the "addicted" descriptors for both mothers (5.0 vs 4.3) and fathers (4.7 vs 3.7) which is consistent with the previous work that has shown that "addict" type labels are associated with more negative evaluations than person-first language (Ashford et al., 2018; Kelly & Westerhoff, 2010). Fathers were rated slightly lower than mothers on both descriptors.

### Figure 3: Spread of implicit bias scores

![Figure 3](results/figures/fig3_bias_boxplot.png)

Figure 3 shows the spread of all the implicit bias scores for each descriptor (4 scores each: 2 participants x mothers and fathers). For both descriptors, the scores fall both above and below 0, the boxes overlap massively, and the medians are very close ("addicted" at about 0.55, person-first at about 0.74). With such a small number of scores, the two descriptors are indistinguishable.

For H3, only 2 participants had both implicit bias scores and ratings, which is too few to test for a correlation between explicit ratings and implicit bias. More participants are needed to test all three hypotheses.

### Limitations of the test data set

The data come from three test runs of the task rather than a recruited sample, and only two runs yielded usable implicit scores. As a result, the findings show that the task and analysis work but cannot test the hypotheses. The task also compared only mothers and fathers, and some of the bad words, such as PAINFUL and AGONY, may have brought drug use to mind and affected the scores. Future studies should recruit a larger sample to fully test these hypotheses.

## References

Ashford, R. D., Brown, A. M., & Curtis, B. (2018). Substance use, recovery, and linguistics: The impact of word choice on explicit and implicit bias. *Drug and Alcohol Dependence, 189*, 131–138. https://doi.org/10.1016/j.drugalcdep.2018.05.005

Ashford, R. D., Brown, A. M., & Curtis, B. (2019b). The language of substance use and recovery: Novel use of the go/no–go association task to measure implicit bias. *Health Communication, 34*(11), 1296–1302. https://doi.org/10.1080/10410236.2018.1481709

De Carli, P., Tagini, A., Sarracino, D., Santona, A., & Parolin, L. (2016). Implicit attitude toward caregiving: The moderating role of adult attachment styles. *Frontiers in Psychology, 6*, Article 1906. https://doi.org/10.3389/fpsyg.2015.01906

Gregg, A. P., & Sedikides, C. (2010). Narcissistic fragility: Rethinking its links to explicit and implicit self-esteem. *Self and Identity, 9*(2), 142–161. https://doi.org/10.1080/15298860902815451

Kelly, J. F., Dow, S. J., & Westerhoff, C. (2010). Does our choice of substance-related terms influence perceptions of treatment need? An empirical investigation with two commonly used terms. *Journal of Drug Issues, 40*(4), 805–818.

Kelly, J. F., & Westerhoff, C. M. (2010). Does it matter how we refer to individuals with substance-related conditions? A randomized study of two commonly used terms. *International Journal of Drug Policy, 21*(3), 202–207. https://doi.org/10.1016/j.drugpo.2009.10.010

Meyers, S. A., Earnshaw, V. A., D'Ambrosio, B., Courchesne, N., Werb, D., & Smith, L. R. (2021). The intersection of gender and drug use-related stigma: A mixed methods systematic review and synthesis of the literature. *Drug and Alcohol Dependence, 223*, Article 108706. https://doi.org/10.1016/j.drugalcdep.2021.108706

Nosek, B. A., & Banaji, M. R. (2001). The go/no-go association task. *Social Cognition, 19*(6), 625–666. https://doi.org/10.1521/soco.19.6.625.20886

Peirce, J., Gray, J. R., Simpson, S., MacAskill, M., Höchenberger, R., Sogo, H., Kastman, E., & Lindeløv, J. K. (2019). PsychoPy2: Experiments in behavior made easy. *Behavior Research Methods, 51*(1), 195–203. https://doi.org/10.3758/s13428-018-01193-y

Schiff, D. M., Halvorson, A. E., Dupont, W., Davis, M. M., & Patrick, S. W. (2022). Impact of stigmatizing language describing opioid-exposed mother infant dyads: A randomized case vignette study. *Substance Abuse, 43*(1), 551–555. https://doi.org/10.1080/08897077.2021.1975866

Schiff, D. M., Stoltman, J. J. K., Nielsen, T. C., Myers, S., Nolan, M., Terplan, M., Patrick, S. W., Wilens, T. E., & Kelly, J. (2022). Assessing stigma towards substance use in pregnancy: A randomized study testing the impact of stigmatizing language and type of opioid use on attitudes toward mothers with opioid use disorder. *Journal of Addiction Medicine, 16*(1), 77–83. https://doi.org/10.1097/ADM.0000000000000832
