from statsmodels.stats.proportion import proportions_ztest
from statsmodels.stats.proportion import proportion_confint
import numpy as np

purchases = np.array([100,130])
visitors = np.array([1000,1000])

# one-sided test: is B better than A?
z_stat, p_value = proportions_ztest(count=purchases,nobs=visitors,alternative="smaller")

rate_A = purchases[0] / visitors[0]
rate_B = purchases[1] / visitors[1]
difference = rate_B - rate_A
print("Conversion rate A:", rate_A)
print("Conversion rate B:", rate_B)
print("Absolute increase: ", difference)
print("Relative lift:", difference/rate_A)
print("z_statistic:", z_stat)
print("p-value:", p_value)

se_ci = np.sqrt(
    rate_A * (1-rate_A) / 1000
    + rate_B * (1-rate_B) / 1000
)

lower = difference - 1.96 * se_ci
upper = difference + 1.96 * se_ci
print("95% CI:", (lower,upper))
print("95% CI in percentage points:", (lower*100 , upper*100))

ci_low, ci_high = proportion_confint(count=purchases,nobs=visitors,alpha = 0.05,method="normal")
print("Lower 95% CI using confint", ci_low)
print("Upper 95% CI using confint", ci_high)

from statsmodels.stats.proportion import confint_proportions_2indep

low, high = confint_proportions_2indep(
    count1=130, nobs1=1000,
    count2=100, nobs2=1000,
    method="newcomb",
    compare="diff",
    alpha=0.05
)

print("95% CI for B - A:", (low, high))
print("In percentage points:", (low * 100, high * 100))