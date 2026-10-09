import numpy as np
from scipy import stats

np.random.seed(42)

true_mean = 410
true_sd = 100
null_mean = 400
num_simulations = 5000
alpha = 0.05

for n in [30,100]:
    rejections = 0
    for _ in range(num_simulations):
        sample = np.random.normal(loc=true_mean, scale=true_sd,size=n)
        _,p_value = stats.ttest_1samp(sample,popmean=null_mean)

        if p_value < alpha:
            rejections+=1
    power = rejections / num_simulations
    print(f"Sample size {n}, estimated power: {power:.3f}")