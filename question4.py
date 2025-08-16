'''

4. Generate a sample of size 1000 from a discrete random variable with the following distribution:
  - P(X=1) = 0.25
  - P(X=2) = 0.35
  - P(X=3) = 0.4
  Compute the empirical mean, variance, and standard deviation of the sample.
  Steps
      a. Use numpy.random.choice() to generate the sample.
      b. Use numpy methods to calculate mean, variance, and standard deviation.
'''

import numpy as np
def discrete_rv_stats(n=1000):
    values = [1, 2, 3]
    probs = [0.25, 0.35, 0.4]
    sample = np.random.choice(values, size=n, p=probs)
    mean = np.mean(sample)
    var = np.var(sample)
    std = np.std(sample)
    return mean, var, std
mean, var, std = discrete_rv_stats(1000)
print("Empirical mean:", mean)
print("Empirical variance:", var)
print("Empirical std deviation:", std)
