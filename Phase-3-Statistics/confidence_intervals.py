import numpy as np
from scipy import stats

np.random.seed(42)

spending = np.random.normal(loc=400,scale=100,size=100)
n = len(spending)

sample_mean = np.mean(spending)
sample_sd = np.std(spending,ddof=1)
standard_error = sample_sd/np.sqrt(n)

# 95% confidence interval using the t-distribution
t_critical = stats.t.ppf(0.975,df=n-1)
margin_of_error = t_critical * standard_error

lower = sample_mean - margin_of_error
upper = sample_mean + margin_of_error

print(f"Sample mean: {sample_mean}")
print(f"Sample SD: {sample_sd}")
print(f"Standard error: {standard_error}")
print(f"Critical t-value: {t_critical}")
print(f"95% CI: {(lower,upper)}")
