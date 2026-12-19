# Analysis for parents_substance_use_gnat_task.py
# Written by Maretta Sonn, December 2026, for the course Coding for Psychologists at Teachers College, Columbia University
# Pieces adapted from course materials are noted in the comments

# This goes through every participant's file in data/, keeps only the scored test trials, and works out d' for each block
# It drops blocks with d' of 0 or below (Ashford et al., 2019b) and makes a bias score: d'(BAD) - d'(GOOD)
# It makes 4 tables in results/tables/ and 3 figures in results/figures/
# To run it: open it in PsychoPy Coder and press Run (like the DotStim homework)

# importing packages: 
import pandas as pd
import matplotlib.pyplot as plt
import os
import glob
from statistics import NormalDist   # built into Python: NormalDist().inv_cdf turns a rate (like 0.84) into a z-score (about 1), which d' needs

# Creating file paths
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, '..', 'data')
TABLE_DIR = os.path.join(HERE, '..', 'results', 'tables')
FIG_DIR = os.path.join(HERE, '..', 'results', 'figures')

# makedirs makes the results folders if they don't exist yet
os.makedirs(TABLE_DIR, exist_ok=True) 
os.makedirs(FIG_DIR, exist_ok=True)

# Creating lists of the parents and kinds of language, so the loops can go through all 4 phrases
PARENTS = ['mother', 'father']
LANGUAGES = ['addicted', 'sud']      # sud = substance use disorder (person-first)


# Creating a function that works out d' for one block
# d' = z(hit rate) - z(false alarm rate), from signal detection theory (how Nosek & Banaji, 2001, score the GNAT)
def get_dprime(block_data):
    go_trials = block_data[block_data['is_go'] == 1]
    nogo_trials = block_data[block_data['is_go'] == 0]
    hit_rate = go_trials['responded'].mean()      # how often they pressed for a go word
    fa_rate = nogo_trials['responded'].mean()     # how often they pressed for a no-go word (false alarm)

    # a rate of 0 or 1 gives infinity, so it is moved in a little, like in the GNAT study by Gregg & Sedikides (2010)
    if hit_rate > 0.995:
        hit_rate = 0.995
    if hit_rate < 0.005:
        hit_rate = 0.005
    if fa_rate > 0.995:
        fa_rate = 0.995
    if fa_rate < 0.005:
        fa_rate = 0.005

    return NormalDist().inv_cdf(hit_rate) - NormalDist().inv_cdf(fa_rate)


# Creating Data Frames that I fill in one row at a time (like in the PRT homework)
dprime_table = pd.DataFrame(columns=['participant', 'block', 'dprime'])
bias_table = pd.DataFrame(columns=['participant', 'parent', 'addicted_bias', 'sud_bias'])

# Creating empty lists for the box plot (Figure 3) and for the participants
addicted_scores = []
sud_scores = []
participants = []
dropped = 0      # counts how many blocks get dropped


# 1. Loading every participant's file   (adapted from class file trialHandlerFCT9.py, line 14)
files = glob.glob(os.path.join(DATA_DIR, "sub-*_gnat.csv"))
if len(files) == 0:
    print("No data files in data/ yet. Run parents_substance_use_gnat_task.py first.")
    quit()
print(f"Found {len(files)} participant files")

for f in sorted(files): # goes through the files in order
    data = pd.read_csv(f)

    # 2. Cleaning: keeping only the scored test trials (drops practice and warm-up)
    data = data[data['phase'] == 'test']
    if len(data) == 0:
        continue      # skips runs that stopped before any scored trials

    participant = data['participant'].values[0] # takes the participant number from the first row
    participants.append(participant)

    # 3. Working out d' for each of this person's 8 blocks (with the get_dprime function at the top)
    dprimes = {}      # a dictionary to keep each block's d'
    # goes through all 8 blocks: 2 parents x 2 kinds of language x bad/good
    for parent in PARENTS:
        for language in LANGUAGES:
            for attribute in ['bad', 'good']:
                block = f"{parent}_{language}_{attribute}"      # e.g. "mother_addicted_bad"
                block_data = data[data['block'] == block]
                if len(block_data) == 0:
                    continue      # skips blocks that weren't done
                dprime = get_dprime(block_data)
                dprime_table.loc[len(dprime_table)] = [participant, block, dprime]

                # 4. Cleaning rule from Ashford et al. (2019b): dropping blocks with d' of 0 or below (no better than chance)
                if dprime > 0:
                    dprimes[block] = dprime
                else:
                    dropped += 1

    # 5. Making the bias scores: d'(BAD block) - d'(GOOD block), one row per person per parent
    for parent in PARENTS:
        row = [participant, parent]
        for language in LANGUAGES:
            bad_block = f"{parent}_{language}_bad"
            good_block = f"{parent}_{language}_good"
            if bad_block in dprimes and good_block in dprimes:
                bias = dprimes[bad_block] - dprimes[good_block]      # above 0 = the descriptor goes more easily with BAD words
                row.append(bias)
                if language == 'addicted':
                    addicted_scores.append(bias)
                else:
                    sud_scores.append(bias)
            else:
                row.append(float('nan'))      # blank (nan) if one of the two blocks was dropped or not done
        bias_table.loc[len(bias_table)] = row

print(f"Dropped {dropped} blocks with d' of 0 or below")

# making sure the bias scores are saved as numbers
bias_table['addicted_bias'] = bias_table['addicted_bias'].astype(float)
bias_table['sud_bias'] = bias_table['sud_bias'].astype(float)


# 6. Saving the summary tables to results/tables/
dprime_table.to_csv(os.path.join(TABLE_DIR, 'dprime_by_block.csv'), index=False)

# summary table: mean, SD, number of people and SE of the bias score for each parent x language
summary = pd.DataFrame(columns=['parent', 'language', 'mean', 'std', 'count', 'se'])
for parent in PARENTS:
    for language in LANGUAGES:
        scores = bias_table[bias_table['parent'] == parent][language + '_bias']
        count = scores.count()                      # count leaves out the missing scores
        se = scores.std() / count ** 0.5            # SE = SD / square root of n  #PEMDAS
        summary.loc[len(summary)] = [parent, language, scores.mean(), scores.std(), count, se]
summary.to_csv(os.path.join(TABLE_DIR, 'summary_by_condition.csv'), index=False)
print(summary)


# 7. Explicit ratings from the slider (1 = very negative, 7 = very positive)
rating_files = glob.glob(os.path.join(DATA_DIR, "sub-*_ratings.csv"))
if len(rating_files) == 0:
    print("No ratings files yet, so skipping the explicit ratings")
else:
    # putting all the ratings in one table, one row at a time
    ratings = pd.DataFrame(columns=['participant', 'parent', 'language', 'rating'])
    for f in sorted(rating_files):
        one_person = pd.read_csv(f)
        for i, row in one_person.iterrows():
            parent, language = row['word_type'].split('_')      # "mother_addicted" -> "mother", "addicted"
            ratings.loc[len(ratings)] = [row['participant'], parent, language, row['rating']]
    ratings['rating'] = ratings['rating'].astype(float)

    # summary table: mean, SD, n and SE of the rating for each parent x language
    explicit_summary = pd.DataFrame(columns=['parent', 'language', 'mean', 'std', 'count', 'se'])
    for parent in PARENTS:
        for language in LANGUAGES:
            scores = ratings[(ratings['parent'] == parent) & (ratings['language'] == language)]['rating']
            count = scores.count()
            se = scores.std() / count ** 0.5
            explicit_summary.loc[len(explicit_summary)] = [parent, language, scores.mean(), scores.std(), count, se]
    explicit_summary.to_csv(os.path.join(TABLE_DIR, 'explicit_ratings_summary.csv'), index=False)
    print(explicit_summary)

    # one explicit score and one implicit score per person (averaged over mothers and fathers),
    # both pointed the same way: above 0 = more negative toward the "addicted" descriptor
    both = pd.DataFrame(columns=['participant', 'explicit_bias', 'implicit_bias'])
    for participant in participants:
        person_ratings = ratings[ratings['participant'] == participant]
        if len(person_ratings) == 0:
            continue      # skips people with no ratings
        explicit_bias = (person_ratings[person_ratings['language'] == 'sud']['rating'].mean() # higher rating = more positive, so sud minus addicted is above 0 when "addicted" is rated worse
                         - person_ratings[person_ratings['language'] == 'addicted']['rating'].mean())
        person_bias = bias_table[bias_table['participant'] == participant]
        if person_bias['addicted_bias'].count() == 0 or person_bias['sud_bias'].count() == 0:
            continue      # skips people with no usable bias score
        implicit_bias = person_bias['addicted_bias'].mean() - person_bias['sud_bias'].mean()
        both.loc[len(both)] = [participant, explicit_bias, implicit_bias]
    both.to_csv(os.path.join(TABLE_DIR, 'implicit_vs_explicit.csv'), index=False)

    # corr gives Pearson's r between explicit and implicit bias
    r = both['explicit_bias'].astype(float).corr(both['implicit_bias'].astype(float))
    print(f"Explicit vs. implicit bias: r = {r:.2f} (n = {len(both)})")


# 8. Figure 1: main effect (big dots = average bias, error bars = SE, small dots = each participant)
# (this code is adapted from the group assignment for class 14, Linking Clinical Symptoms and Cognition, lines 212-222)
plt.rcParams['font.size'] = 12   # makes all the text in the figures bigger so they are readable
ADDICTED_COLOR = "tab:orange"   # orange = "addicted" descriptors (same color in all 3 figures)
SUD_COLOR = "tab:blue"        # blue = person-first descriptors

fig, ax = plt.subplots(figsize=(7, 6))
for parent in PARENTS:
    if parent == 'mother':
        x = 0      # placing mothers on the left
    else:
        x = 1      # placing fathers on the right
    spots = []
    means = []
    for language in LANGUAGES:
        if language == 'addicted':
            color = ADDICTED_COLOR
            spot = x - 0.15     # placing "addicted" descriptor on left
            label = '"Addicted" descriptor'
        else:
            color = SUD_COLOR
            spot = x + 0.15     # placing person-first descriptor on right
            label = 'Person-first descriptor'
        if parent != 'mother':
            label = None        # this makes each descriptor appear only once in the legend
        row = summary[(summary['parent'] == parent) & (summary['language'] == language)]
        mean = row['mean'].values[0]
        se = row['se'].values[0]
        scores = bias_table[bias_table['parent'] == parent][language + '_bias']
        ax.scatter([spot] * len(scores), scores, color=color, alpha=0.3, s=25)   # plotting participant data
        # drawing the error bar: a line from (mean - SE) up to (mean + SE), with a short line at each end
        ax.plot([spot, spot], [mean - se, mean + se], color=color, linewidth=2)
        ax.plot([spot - 0.04, spot + 0.04], [mean + se, mean + se], color=color, linewidth=2)
        ax.plot([spot - 0.04, spot + 0.04], [mean - se, mean - se], color=color, linewidth=2)
        ax.scatter(spot, mean, color=color, s=90, edgecolor='white', zorder=3, label=label)   # the average
        spots.append(spot)
        means.append(mean)
    ax.plot(spots, means, color='gray', zorder=2)   # a gray line joining the two averages of each gender category
ax.axhline(0, linestyle='--', color='gray', label='No bias')
ax.set_xticks([0, 1])
ax.set_xticklabels(['Mothers', 'Fathers'])
ax.set_xlim(-0.5, 1.5)
ax.set(xlabel='Who the phrase describes', ylabel="Implicit bias (d' bad - d' good)",
       title='Implicit bias toward each descriptor')
ymin, ymax = ax.get_ylim()
ax.set_ylim(ymin, ymax + 0.8)   # extra room at the top for the legend
ax.legend(fontsize=9, loc='upper center', ncol=3)   # legend inside the plot, like the group assignment
plt.tight_layout()   # makes room so the labels aren't cut off
plt.savefig(os.path.join(FIG_DIR, 'fig1_bias_by_descriptor.png'), dpi=300)
plt.close()


# 9. Figure 2: the slider ratings (bars = average rating, error bars = SE, dots = each participant)
if len(rating_files) > 0:   # only if there are ratings files
    fig, ax = plt.subplots(figsize=(7, 6))
    for parent in PARENTS:
        if parent == 'mother':
            x = 0      # mothers go on the left
        else:
            x = 1      # fathers go on the right
        for language in LANGUAGES:
            if language == 'addicted':
                color = ADDICTED_COLOR
                spot = x - 0.18
                label = '"Addicted" descriptor'
            else:
                color = SUD_COLOR
                spot = x + 0.18
                label = 'Person-first descriptor'
            if parent != 'mother':
                label = None        # this makes each descriptor appear only once in the legend
            row = explicit_summary[(explicit_summary['parent'] == parent) & (explicit_summary['language'] == language)]
            # one bar: height = mean, error bar = SE (yerr is how our class textbook adds error bars, Dalmaijer, 2017)
            ax.bar(spot, row['mean'], width=0.34, yerr=row['se'], color=color, alpha=0.5, capsize=5, label=label)
            scores = list(ratings[(ratings['parent'] == parent) & (ratings['language'] == language)]['rating'])
            for i in range(len(scores)):      # plotting participant slider ratings
                nudge = (i - (len(scores) - 1) / 2) * 0.03   # puts the dots side by side so people with the same rating don't cover each other
                ax.scatter(spot + nudge, scores[i], color=color, s=25, zorder=3)   # zorder=3 puts the dots on top of the bars
    ax.set_xticks([0, 1])
    ax.set_xticklabels(['Mothers', 'Fathers'])
    ax.set_yticks([1, 2, 3, 4, 5, 6, 7])
    ax.set_ylim(0, 8.5)   # extra room at the top for the legend
    ax.set(xlabel='Who the phrase describes', ylabel='Rating (1 = very negative, 7 = very positive)',
           title='Explicit ratings of each descriptor')
    ax.legend(fontsize=9, loc='upper center', ncol=2)   # placing legend inside the plot
    plt.tight_layout() # makes room so the labels aren't cut off
    plt.savefig(os.path.join(FIG_DIR, 'fig2_ratings_by_descriptor.png'), dpi=300)
    plt.close()


# 10. Figure 3: box plots of the bias scores (the distribution plot), with every score as a dot
# (adapted from our group assignment, Linking Clinical Symptoms and Cognition, line 136)
fig, ax = plt.subplots(figsize=(7, 6))
ax.boxplot([addicted_scores, sud_scores], widths=0.5, medianprops={'color': 'black'})   # box 1 = "addicted", box 2 = person-first; median line in black
x = 1      # the boxes are at x = 1 and x = 2
for scores in [addicted_scores, sud_scores]:
    if x == 1:
        color = ADDICTED_COLOR
    else:
        color = SUD_COLOR
    ax.scatter([x] * len(scores), scores, color=color, s=30, zorder=3)   # plotting bias scores
    x += 1
ax.axhline(0, linestyle='--', color='gray', label='No bias')
ax.set_xticks([1, 2])
ax.set_xticklabels([f'"Addicted"\n(n = {len(addicted_scores)})', f'Person-first\n(n = {len(sud_scores)})'])
ax.set(xlabel='Descriptor', ylabel="Implicit bias (d' bad - d' good)",
       title='Spread of implicit bias scores')
ymin, ymax = ax.get_ylim()
ax.set_ylim(ymin, ymax + 0.5)   # extra room at the top for the legend
ax.legend(fontsize=9, loc='upper center')   # placing legend inside the plot
plt.tight_layout()
plt.savefig(os.path.join(FIG_DIR, 'fig3_bias_boxplot.png'), dpi=300)   # saves the figure instead of plt.show()
plt.close()

print(f"Tables saved to {TABLE_DIR}")
print(f"Figures saved to {FIG_DIR}")
