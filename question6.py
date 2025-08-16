# Question 6
# Central Limit Theorem simulation

import numpy as np
import matplotlib.pyplot as plt

# a. Generate 10,000 random numbers from a uniform distribution [0, 1]
uniform_data = np.random.uniform(0, 1, 10000)

# b. Draw 1000 samples of size n = 30
n = 30
sample_means = []
for _ in range(1000):
    sample = np.random.choice(uniform_data, size=n, replace=True)
    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

# c. Visualization
plt.figure(figsize=(12, 5))

# left: original uniform distribution
plt.subplot(1, 2, 1)
plt.hist(uniform_data, bins=30, color="skyblue", edgecolor="black", density=True)
plt.title("Uniform Distribution [0,1]")

# right: distribution of sample means
plt.subplot(1, 2, 2)
plt.hist(sample_means, bins=30, color="salmon", edgecolor="black", density=True)
plt.title("Distribution of Sample Means (n=30)")

plt.show()
