# Question 5
# Simulate 2000 samples from an exponential distribution with mean = 5
# Visualize using a histogram and overlay the theoretical PDF.

import numpy as np
import matplotlib.pyplot as plt

# parameters
mean = 5
lam = 1/mean  # λ = 1/mean

# generate samples
samples = np.random.exponential(scale=mean, size=2000)

# create histogram
count, bins, _ = plt.hist(samples, bins=30, density=True, alpha=0.6, color='skyblue', edgecolor='black')

# overlay theoretical PDF
x = np.linspace(0, max(samples), 200)
pdf = lam * np.exp(-lam * x)
plt.plot(x, pdf, 'r-', lw=2, label='Theoretical PDF')

plt.title("Exponential Distribution (mean=5)")
plt.xlabel("Value")
plt.ylabel("Density")
plt.legend()
plt.show()
