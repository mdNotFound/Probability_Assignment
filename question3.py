'''Conditional Probability and Bayes' Theorem


3. A bag contains 5 red, 7 green, and 8 blue balls. A ball is drawn randomly, its color noted, and it is put back into the bag. If this process is repeated 1000 times, write a Python program to estimate:
  a. The probability of drawing a red ball given that the previous ball was blue.
  b. Verify Bayes' theorem with the simulation results.


Steps
    a. Use random sampling to simulate the process.
    b. Compute conditional probabilities directly from the data.
'''
import random


def estimate_conditional(trials=1000):
    bag = ['R'] * 5 + ['G'] * 7 + ['B'] * 8

    count_prev_blue = 0
    count_prev_blue_and_curr_red = 0

    for _ in range(trials):
        prev = random.choice(bag)
        curr = random.choice(bag)

        if prev == 'B':
            count_prev_blue += 1
            if curr == 'R':
                count_prev_blue_and_curr_red += 1
    sim_prob = count_prev_blue_and_curr_red / count_prev_blue if count_prev_blue else 0
    p_r = 5 / 20
    p_b = 8 / 20
    p_b_given_r = 8 / 20
    bayes_prob = (p_b_given_r * p_r) / p_b

    return sim_prob, bayes_prob

sim, theo = estimate_conditional(1000)
print("Simulated P(R | prev=B):", sim)
print("Bayes' theorem P(R | B):", theo)
