import numpy as np
import scipy as sp
import matplotlib.pyplot as plt
from tqdm import tqdm

# define global variables
num_runs = 10000
# these change every run, but it's easy to keep them global and reset them
dice_left = 10
dice_held = 10-dice_left
dice_value = 0
# recorders
roll_counts = np.zeros(num_runs)

def one_roll():

    # get all the necessary variables
    global dice_left
    global dice_held
    global dice_value

    # roll the dice that are left
    rolls = np.random.randint(low=1, high=7, size=dice_left)

    # which value has the greatest count, and what value?
    mode_count = sp.stats.mode(rolls).count
    mode_val = sp.stats.mode(rolls).mode

    # how many held dice would we have if we didn't pivot strategy?
    old_count = dice_held + np.count_nonzero(rolls==dice_value)

    # should we pivot?
    ## yes?
    if (mode_count>old_count) and (dice_value!=mode_val):
        dice_value = mode_val
        dice_held = mode_count
        dice_left = 10-dice_held
    ## no?
    else:
        dice_held += np.count_nonzero(rolls==dice_value)
        dice_left = 10-dice_held 

def one_run(run_num):

    # get all the necessary variables and reset them
    global dice_left
    global dice_held
    global dice_value
    global roll_counts
    dice_left = 10
    dice_held = 10-dice_left
    dice_value = 0

    # roll until we get all the same value
    num_rolls = 0
    while dice_left>0:
        one_roll()
        num_rolls += 1

    # record run
    roll_counts[run_num] = num_rolls

#####################
# start main script #
#####################

# do runs
for rr in tqdm(range(num_runs)):
    one_run(rr)

# calculate statistics
mean = np.mean(roll_counts)
median = np.median(roll_counts)
print("Expected value:",mean)
print("Median:",median)

# plot
plt.hist(roll_counts, density=True, bins=20, color='#d68c87', histtype='stepfilled')
plt.axvline(mean, c='black', ls='solid', label='expected value')
plt.axvline(median, c='black', ls='dashed', label='median')
plt.legend()
plt.yticks([])
plt.xlabel('# rolls')
plt.show()
