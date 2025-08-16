#question 1
# number a
# Tossing a coin 10,000 times and calculating the experimental probability of heads and tails.

import random
heads=0
tails=1

for i in range(10000):
    toss=random.randint(0,1)
    if toss==0:
        heads+=1
    else:
        tails+=1
print("Probability of heads is", heads/10000)
print("Probability of tails is", tails/10000)

# number b
# Rolling two dice and computing the probability of getting a sum of 7.
success=0
trials=10000
for i in range(trials):
    die1= random.randint(1, 6)
    die2= random.randint(1, 6)
    if die1 + die2 == 7:
        success += 1
print("Probability of getting a sum of 7 is", success/trials)
