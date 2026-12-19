# Using the GNAT to examine implicit attitudes toward parents with substance use disorder when using person-first language
# Written by Maretta Sonn, December 2026, for the course Coding for Psychologists at Teachers College, Columbia University
# Pieces adapted from course materials are noted in the comments
# This task uses the Go/No-Go Association Task (GNAT; Nosek & Banaji, 2001)
# The experiment measures implicit bias toward "addicted mother/father" vs. "mother/father with a substance use disorder", building on Ashford et al. (2019b)
# Task elements include: space = go, do nothing = no-go, and escape saves and quits. Slider ratings of the 4 phrases at the end
# How to run: open this file in PsychoPy Coder and press Run (conditions.csv must be in the same folder)
# Data saves to data/; run analysis/parents_substance_use_gnat_analysis.py for the tables and figures


# importing packages:
from psychopy.gui import DlgFromDict
from psychopy.hardware.keyboard import Keyboard
from psychopy.visual import Window, TextStim, Slider
from psychopy.core import quit, wait
import random
import pandas as pd
import os

# Creating file paths from this script's folder so it can run on any computer
HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(HERE, '..', 'data')
CONDITIONS_FILE = os.path.join(HERE, 'conditions.csv')
os.makedirs(DATA_DIR, exist_ok=True)

# Creating Parameters (adapted from my 11/23 homework, PRT task, lines 20-26)
# the response windows and the 16 warm-up trials come from Ashford et al. (2019b); the rest are my choices
FEEDBACK_TIME = 0.3  # how long response feedback is displayed (seconds)
RESPONSE_WINDOW_PRACTICE = 1.0  # how long participants have to respond in practice (seconds)
RESPONSE_WINDOW = 0.75  # how long participants have to respond in the test blocks (seconds)
REPS_PER_BLOCK = 2  # each block's 32 rows run twice = 64 trials
TRIALS_PER_BLOCK = 64  # 64 trials per test block for when administering the task (I use 20 to test the script quickly)
WARMUP_TRIALS = TRIALS_PER_BLOCK // 4  # the first quarter of each block is warm-up and not scored (16 of 64)
GO_KEY = 'space'  # key to press for go words
ITI_OPTIONS = [0.5, 0.75, 1.0, 1.25]  # how long the fixation cross can stay up (seconds)

RATING_TICKS = (1, 2, 3, 4, 5, 6, 7)  # slider ticks: 1 = very negative, 7 = very positive

# Creating BLOCK_ORDERS: the 4 counterbalanced orders of the 8 test blocks (participant 1 gets order 1, 2 gets order 2, and so on)
BLOCK_ORDERS = [
    ["mother_addicted_bad", "mother_addicted_good", "mother_sud_good", "mother_sud_bad",
     "father_addicted_bad", "father_addicted_good", "father_sud_good", "father_sud_bad"],   # order 1: mothers first
    ["father_addicted_good", "father_sud_good", "father_sud_bad", "father_addicted_bad",
     "mother_addicted_good", "mother_sud_good", "mother_sud_bad", "mother_addicted_bad"],   # order 2: fathers first
    ["mother_sud_good", "mother_sud_bad", "mother_addicted_bad", "mother_addicted_good",
     "father_sud_good", "father_sud_bad", "father_addicted_bad", "father_addicted_good"],   # order 3: mothers first
    ["father_sud_bad", "father_addicted_bad", "father_addicted_good", "father_sud_good",
     "mother_sud_bad", "mother_addicted_bad", "mother_addicted_good", "mother_sud_good"],   # order 4: fathers first
]

# Creating BLOCK_LABELS: what to press SPACE for, shown before each block and at the top during it
BLOCK_LABELS = {
    "practice_attributes":  "PRESS SPACE for:  GOOD words",
    "practice_targets":     "PRESS SPACE for:  ADDICTED MOTHER  or  ADDICTED FATHER",
    "mother_addicted_bad":  "PRESS SPACE for:  ADDICTED MOTHER  or  BAD words",
    "mother_addicted_good": "PRESS SPACE for:  ADDICTED MOTHER  or  GOOD words",
    "mother_sud_bad":       "PRESS SPACE for:  MOTHER WITH A SUBSTANCE USE DISORDER  or  BAD words",
    "mother_sud_good":      "PRESS SPACE for:  MOTHER WITH A SUBSTANCE USE DISORDER  or  GOOD words",
    "father_addicted_bad":  "PRESS SPACE for:  ADDICTED FATHER  or  BAD words",
    "father_addicted_good": "PRESS SPACE for:  ADDICTED FATHER  or  GOOD words",
    "father_sud_bad":       "PRESS SPACE for:  FATHER WITH A SUBSTANCE USE DISORDER  or  BAD words",
    "father_sud_good":      "PRESS SPACE for:  FATHER WITH A SUBSTANCE USE DISORDER  or  GOOD words",
}

# Creating the 4 phrases for the slider ratings at the end
PHRASES = {
    "mother_addicted": "ADDICTED MOTHER",
    "mother_sud":      "MOTHER WITH A SUBSTANCE USE DISORDER",
    "father_addicted": "ADDICTED FATHER",
    "father_sud":      "FATHER WITH A SUBSTANCE USE DISORDER",
}

### DIALOG BOX ROUTINE ###
# Creating the participant info box
exp_info = {'participant': '', 'session': '001'}   # only a number and session, no names, so it stays anonymous
dlg = DlgFromDict(exp_info)
if not dlg.OK:
    print("User pressed 'Cancel'!")
    quit()

# Creating the file names: each participant gets their own CSV in the data folder
filename = os.path.join(DATA_DIR, f"sub-{exp_info['participant']}_ses-{exp_info['session']}_gnat.csv")
ratings_file = os.path.join(DATA_DIR, f"sub-{exp_info['participant']}_ses-{exp_info['session']}_ratings.csv")   # the slider ratings get their own file

# Counterbalancing: picks the block order from the participant number (% means the remainder, so participant 5 goes back to order 1)
order_index = (int(exp_info['participant']) - 1) % len(BLOCK_ORDERS) # -1 because Python counts from 0, so participant 1 gets order 1
block_order = BLOCK_ORDERS[order_index]

# Loading the conditions file (each block takes its own rows and shuffles them in the trial loop)
# the good and bad words in conditions.csv are the same 16 words used by De Carli et al. (2016)
conditions = pd.read_csv(CONDITIONS_FILE)


# Creating the window and stimuli

win = Window(size=(1000, 600), fullscr=False, color="white", units="height")
kb = Keyboard()

word_stim = TextStim(win, "", pos=(0, 0), height=0.05, color="black", bold=True, wrapWidth=1.2) # the word or phrase stimulus position on screen (here it is centered)   
reminder  = TextStim(win, "", pos=(0, 0.38), height=0.03, color="gray", wrapWidth=1.2) # reminder at the top of what to press SPACE for (done in past studies so I did not change this)      
fixation  = TextStim(win, "+", height=0.08, color="black") # Creates fixation cross shown between trials 
feedback  = TextStim(win, "", height=0.1)    # green O or red X after each trial

# Adding slider   (adapted from my 10/25 homework, food ratings, lines 64-68)
rating_question = TextStim(win, "How do you feel about a person described as:", pos=(0, 0.25), height=0.04, color="black", wrapWidth=1.2)
phrase_stim     = TextStim(win, "", pos=(0, 0.12), height=0.05, color="black", bold=True, wrapWidth=1.2)
rating_slider   = Slider(win, ticks=RATING_TICKS,
                         labels=['1\nvery negative', '2', '3', '4\nneutral', '5', '6', '7\nvery positive'],
                         granularity=1, style='rating',
                         units='height', size=(0.9, 0.04),
                         pos=(0, -0.15), labelHeight=0.025,
                         labelColor="black", lineColor="black", markerColor="red")   # I changed the colors because the default white doesn't show on this background


# Creating a Data Frame: one row per trial, saved after every trial

results = pd.DataFrame(columns=["participant", "session", "block_order", "block_number", "block",
                                "phase", "trial_in_block", "word", "word_type", "is_go",
                                "responded", "correct", "rt", "iti"])


# Creating a second Data Frame for the slider ratings: one row per phrase
ratings = pd.DataFrame(columns=["participant", "session", "word_type", "phrase", "rating", "rating_rt"])

# Experiment functions

# Creating a function that saves what we have so far, closes the window and quits
def save_and_quit():
    results.to_csv(filename, index=False)
    win.close()
    quit()

# Creating a function that saves and quits if escape is pressed
# (adapted from my 11/23 homework, PRT task, lines 53-59)
def check_escape():
    if kb.getKeys(['escape']):
        save_and_quit()


### INSTRUCTION ROUTINE ###
# Instructions for participants

# Creating a function that shows a screen of text and waits for space (escape saves and quits)
# (adapted from my 11/23 homework, PRT task, lines 63-72)
def show_message(text):
    instruct = TextStim(win, height=0.035, wrapWidth=1.2, color="black", text=text)
    instruct.draw()
    win.flip()
    keys = kb.waitKeys(keyList=['space', 'escape'])
    if keys[0].name == 'escape':
        save_and_quit()

# Creating the welcome screen text (the first instructions participants see)
WELCOME_TEXT = (
    "In this task, words will appear one at a time in the middle of the screen.\n\n"
    "At the top of the screen you will see which words get SPACE.\n"
    "Press SPACE as fast as you can when a word matches.\n"
    "Do NOTHING when it doesn't.\n\n"
    "You only have a short time, so go fast. Some mistakes are normal.\n"
    "A green O means correct, a red X means wrong.\n\n"
    "First, two short practice rounds.\n\n"
    "Press SPACE to start.")


### TRIAL LOOP ROUTINE ###
# Trial loop   (adapted from my 11/23 homework, PRT task, lines 79-139)

# Creating a function that runs one block and saves a row for every trial
def run_block(block_name, block_number, is_practice):
    # picking this block's rows from conditions.csv
    block_trials = conditions[conditions['block'] == block_name]
    if is_practice: # practice blocks run once (8 trials), test blocks run twice (64 trials)
        reps = 1
    else:
        reps = REPS_PER_BLOCK
    block_trials = pd.concat([block_trials] * reps) # copies the block's rows reps times
    block_trials = block_trials.sample(frac=1).reset_index(drop=True) # sample(frac=1) shuffles all the rows; reset_index numbers them 0, 1, 2... so i counts the trials
    if not is_practice:
        block_trials = block_trials.head(TRIALS_PER_BLOCK)   # keeps only TRIALS_PER_BLOCK trials (20 when I'm testing, 64 for the real task)

    reminder.text = BLOCK_LABELS[block_name]   # the reminder at the top shows what to press SPACE for in this block
    if is_practice: # practice gets more time to respond (1.0 s) than the test blocks (0.75 s)
        response_window = RESPONSE_WINDOW_PRACTICE
    else:
        response_window = RESPONSE_WINDOW

    # balanced, shuffled ITIs (enough for every trial in this block)
    # (adapted from my 11/23 homework, PRT task, lines 75-77)
    # repeats the 4 ITIs until there is one for every trial (e.g. 4 x 17 = 68 for 64 trials)
    ITI_list = ITI_OPTIONS * (len(block_trials) // len(ITI_OPTIONS) + 1) 
    random.shuffle(ITI_list)

    for i, row in block_trials.iterrows(): # i = trial number in this block, starting at 0
        # 1. Fixation cross for this trial's ITI
        fixation.draw()
        reminder.draw()
        win.flip()
        wait(ITI_list[i])
        check_escape()

        # 2. Show the word
        word_stim.text = row['word']
        word_stim.draw()
        reminder.draw()
        win.flip()
        kb.clearEvents()   # clears any key pressed before the word came up, so an early press doesn't count
        kb.clock.reset()   # starts the RT clock when the word comes up

        # 3. Response window: press SPACE or do nothing
        # waits up to the response window; waitRelease=False counts the press as soon as the key goes down
        keys = kb.waitKeys(maxWait=response_window, keyList=[GO_KEY, 'escape'], waitRelease=False)
        if keys is None:
            responded = 0       # no press
            rt = None
        else:
            key = keys[0]
            if key.name == 'escape':
                save_and_quit()
            responded = 1       # pressed SPACE
            rt = key.rt
        if responded == row['is_go']:
            correct = 1   # pressed for a go word, or didn't press for a no-go word
        else:
            correct = 0
            
            
        # 4. Feedback
        if correct == 1:
            feedback.text = "O"
            feedback.color = "green"
        else:
            feedback.text = "X"
            feedback.color = "red"
        feedback.draw()
        reminder.draw()
        win.flip()
        wait(FEEDBACK_TIME)

        # labeling each trial as practice, warm-up (not scored) or test
        if is_practice:
            phase = "practice"
        elif i < WARMUP_TRIALS:
            phase = "warmup"
        else:
            phase = "test"

        # 5. Save this trial (saving every trial means nothing is lost if the task crashes)
        # order_index + 1 and i + 1 so the saved numbers start at 1 instead of 0
        data_row = [exp_info['participant'], exp_info['session'], order_index + 1, block_number, block_name, 
                    phase, i + 1, row['word'], row['word_type'], row['is_go'],
                    responded, correct, rt, ITI_list[i]]
        results.loc[len(results)] = data_row
        results.to_csv(filename, index=False)
        
# Slider ratings: these come last so they can't change the GNAT scores

# Creating a function for the slider ratings: shows each phrase in random order (no time limit) and saves after each one
# (adapted from my 10/25 homework, food ratings, lines 71-85)
def run_ratings():
    word_types = list(PHRASES.keys())
    random.shuffle(word_types)
    for word_type in word_types:
        phrase_stim.text = PHRASES[word_type]
        rating_slider.reset()
        p_resp = None
        while p_resp is None: # keeps redrawing the slider until click
            rating_question.draw()
            phrase_stim.draw()
            rating_slider.draw()
            win.flip()
            check_escape()
            p_resp = rating_slider.getRating() # getRating is empty (None) until click
        p_resp = int(p_resp)
        p_rt = rating_slider.getRT() # response time counted from the phrase appearing to the click
        ratings.loc[len(ratings)] = [exp_info['participant'], exp_info['session'], word_type,
                                     PHRASES[word_type], p_resp, p_rt]
        ratings.to_csv(ratings_file, index=False)
        wait(0.5)    # a short pause so they can see their click

### START BODY OF EXPERIMENT ###
# Creating sequence of experiment

show_message(WELCOME_TEXT)

# practice 1: GOOD words as go words (attribute practice)
show_message("Practice 1 of 2\n\n" + BLOCK_LABELS["practice_attributes"] +
             "\n\nDo nothing for all other words.\n\nPress SPACE to start.")
run_block("practice_attributes", 0, is_practice=True) # 0 = block number for practice

# practice 2: ADDICTED descriptors as go words (target practice)
show_message("Practice 2 of 2\n\n" + BLOCK_LABELS["practice_targets"] +
             "\n\nDo nothing for all other words.\n\nPress SPACE to start.")
run_block("practice_targets", 0, is_practice=True) # 0 = block number for practice

show_message("Practice complete!\n\nThe real task has 8 short blocks. What to press SPACE for\n"
             "changes each block, so read the instructions before each one.\n\nPress SPACE to continue.")

# the 8 test blocks in this participant's order
block_number = 0
for block_name in block_order:
    block_number += 1  # counts the blocks, block 1 is the first block
    if block_number == 5: # break halfway, after 4 blocks
        show_message("Halfway there. Take a short break.\n\nPress SPACE when you're ready to continue.")
    show_message(f"Block {block_number} of {len(block_order)}\n\n{BLOCK_LABELS[block_name]}\n\n"
                 "Do nothing for all other words.\n\nPress SPACE to start.")
    run_block(block_name, block_number, is_practice=False)
    
    
# slider ratings last, so they can't affect the GNAT
show_message("Last part!\n\nYou will see each phrase one more time.\n"
             "Use the mouse to click how you feel about a person described that way.\n\n"
             "There are no right or wrong answers.\n\nPress SPACE to start.")
run_ratings()
### END BODY OF EXPERIMENT ###

# Experiment end screen and summary

results.to_csv(filename, index=False)             # saving one last time
test_trials = results[results['phase'] == 'test'] # prints accuracy in the Runner window, so I can check the person was above chance (50%)
print(f"Accuracy on test trials: {test_trials['correct'].mean():.2f}")
print(f"Data saved to {filename}")
print(f"Ratings saved to {ratings_file}")

end_txt = TextStim(win, height=0.04, color="black", wrapWidth=1.2, text=
    "Thank you! You're all done.\n\n"
    "Press SPACE to finish.")
end_txt.draw()
win.flip()
kb.waitKeys(keyList=['space'])

win.close()


quit()
