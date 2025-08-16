#question 2
''' Write a function to estimate the probability of getting at least one "6" in 10 rolls of a fair die.
  Steps
      a. Simulate rolling a die 10 times using a loop.
      b. Track trials where at least one "6" occurs.
      c. Calculate the proportion of successful trials.'''

import random
def prob_at_least_one_six(trials=10000):
    success = 0
    for _ in range(trials):
        got_six = False
        for _ in range(10):
            roll = random.randint(1, 6)
            if roll == 6:
                got_six = True
                break
        if got_six:
            success += 1
    return success / trials
print("Estimated probability:", prob_at_least_one_six(10000))