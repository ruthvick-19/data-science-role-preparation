import numpy as np
from scipy import stats

np.random.seed(42)

n = 20
p = 0.1
num_simulations = 10000

clicks_counts = np.random.binomial(n,p,num_simulations)

print("Simulated average clicks", np.mean(clicks_counts))
print("Theoretical average clicks", n*p)

print("Simulated variance", np.var(clicks_counts))
print("Theoretical variance", n*p*(1-p))

print("Simulated P(X=0):", np.mean(clicks_counts==0))
print("Theoretical P(X=0):", stats.binom.pmf(0,n,p))
