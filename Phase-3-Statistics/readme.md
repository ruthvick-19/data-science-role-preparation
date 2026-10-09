# 3.1 Descriptive statistics
## Central Tendency
- Describe the center or typical value
- Mean, Median, Mode
### Mean
- Commonly called as average
- For values x1, x2, x3,.. ,xn: the mean is sum(xi)/n
- Mean is sensitive to extreme values, so we need median
### Median
- The median is the middle value after sorting the data.
- Eg: [50,52,54,55,56], median = 54 ; [50,52,54,55,56,60], median=(54+55)/2 = 54.5
- Median is much more resistant to outliers
### Mode
- The value that occurs most frequently
- Eg: [10,12,12,15,18,12,20], mode = 12 (occurs 3 times)
- Dataset can have one, two, multiple, or no mode (if every value occurs equally often)
- Particularly useful for categorical data

## Dispersion/spread
- Describes how much the observation vary
- Range, Variance, Standard Deviation, Percentiles, Quartiles, IQR
### Range
- Simplest way to measure range is Maximum - Minimum
- Eg: [10,20,30,40,50,60], Range = 60 - 10 = 50
- Problem with range is it uses only 2 observations, so we need better measure of spread
### Variance
- Variance measures how far observations tend to be from the mean
- var = ∑(​(xi​−μ)^2)/N
μ is the mean
### Standard Deviation
- Variance is squared, so if we are measuring in kg, variance is in kg^2, and thats difficult to interpret
- So we take the square root:
- SD = sqrt(var)
- Standard deviation tells us roughly how spread out are the observations around their mean.
- Small SD:  ......
- Large SD: .        .       .         .      .        .
### Percentile
- It tells us where an observation lies relative to the rest of the data
- Eg: if the score is at the 90th percentile, this means approximately the score is higher that about 90% of the observations. It doesnt mean you scored 90%.
### Quartile
- Quartile divides ordered data into approximately 4 parts
- Commonly, 
    Q1 -> 25th percentile
    Q2 -> 50th percentile/median
    Q3 -> 75th percentile
### Interquartile Range - IQR
- The IQR measures the spread of the middle 50% of the data.
- IQR = Q3-Q1
- Eg: Q1=60, Q3 = 75, then IQR = 75-60 = 15
- IQR is useful becacuse it ignores the extreme 25% of data on each side, so it is much less affected by outliers than the range

# 3.2 Data Distributions
- Nothing to add

# 3.3 Probability Basics
- Nothing to add

# 3.4 Bayes' Theorem
- Sensitivity: Among people who actually have the condition, how often does the test detect it.
    Sensitivity = P(+|D)
- Specificity: Among people who dont have the condition, how often does the test correctly return negative
    Sensitivity = P(-|D_bar)
- Accuracy: Of all transactions, what proportion did the model classify correctly?
- Precision: Of all transactions predicted to be fraudulent, what proportion actually were fraudulent?
- Recall: Of all genuinely fraudulent transactions, what proportion did the model detect?

# 3.5 Random Variables
- Nothing to add

# 3.6 Common Distributions
## Bernoulli Distribution
- Bernoulli experiment is an experiment that has only 2 possible outcomes.
- Eg: Customer churn - Suppose we randomly select one customer and ask, "Did this customer churn?". Two possiblilites: Yes -> 1 ; No -> 0
- X ~ Bernoulli(p) ; p -> probability of success
- P(X=x) = (p^x)(1-p)^(1-x) ; x in {0,1}
- E[X] = p
- Var(X) = p(1-p)

## Binomial Distribution:
- This gives us the number of successes in multiple bernoulli trails
- X ~ Binomial(n,p) ; n -> number of trails ; p -> probability of success on each trail
- P(X=k) = (nCk)(p^k)(1-p)^(n-k) ; n -> number of trails ; k -> number of successes we are interest in ; p -> probability of success
- E[X] = np
- Var(X) = np(1-p)

## Normal Distribution:
- Commonly used to model continuous measurements; bell curve
- X ~ N(mu,sigma^2) ; mu -> mean(center of the distribution) , sigma^2 -> variance
- 68-95-99.7 rule: 
    within 1 SD ->  mu - sigma <= X <= mu + sigma -> 68%
    within 2 SD ->  mu - 2sigma <= X <= mu + 2sigma -> 95%
    within 3 SD ->  mu - 3sigma <= X <= mu + 3sigma -> 99.7%
- Standard Normal distribution: Z ~ N(0,1)
- Any normal random variable can be converted into standard form using z-score:    Z = (X-mu)/sigma
- Z-score tells us how mand SD is a value away from the mean.
- P(Z<=0) = 0.50; P(Z<=1) = 0.8413; P(Z<=2) = 0.9772

## Poisson Distribution:
- This usually answers how many events occur during a fixed time, distance, area, or volume. We have a fixed interval and count the events occuring within it.
- X ~ Poisson(lambda)
- E[X] = lambda
- Var(X) = lambda
- P(X = k) = (e^(-lambda)) * (lambda^k) / k! ; k -> number of events that are likely to occur
- if given lambda is for an hour and we need to find distribution for 2 hours: if the process stays consistent, the probability function becomes 
    X ~ Poisson(2*lambda)
the lambda just scales

## Uniform Distribution:
- Every value in a specified range is equally likely
- X ~ Uniform(a,b) ; a -> lower bound ; b -> upper bound
- Probability Density Function(PDF) is constant: f(x) = 1/(b-a); for a <= x <= b
- E[X] = a+b / 2
- Var(X) = ((b-a)^2)/12

## Exponential Distribution:
- This tries to answer how long do we wait until the next event occurs.
- X ~ Exponential(lambda) ; lambda -> rate paramter
- f(x) = lambda * e^(lambda*x) ; x >= 0
- High density near zero and long right tail.
- E[X] = 1/lambda
- Var(X) = 1/lamda^2


# 3.7 Covariance & Correlation
- Covariance tells us how 2 variables vary together
- Population covariance: Cov(X,Y) = (1/N) * Sigma [(X_i - mu_X)(Y_i - mu_Y)]
- Sample covariance: s_xy = (1/(n-1)) * Sigma [(X_i - X_bar)(Y_i - Y_bar)] 
- Positive covariance -> if X increases, Y tends to increase
- Negative covariance -> if X increases, Y tends to decrease
- Covariance near 0 -> There is little linear co-movement between the variables, There could be non-linear relationship
- Covariance depends on units of the variable, changing the units can change the value of the covariance, which wouldnt help in the strength of the relationship
- Correlation helps in understanding how strongly and in which direction are the two cariables linearly related - Commonly called Pearson correlation
- r = Cov(X,Y) / (SD_X * SD_Y)
- -1 <= r <= 1 ; r = 1 -> Perfectly linear relation ; r = -1 -> perfectly negative relation ; r = 0 -> no linear correlation

# 3.8 Sampling
## Simple Random Sampling:
- Randomly select individuals from the entire population
## Stratified Sampling:
- Divide the population into groups(strata) and sample from each group
## Cluster Sampling:
- Divide the population into naturally occuring groups called clusters, then randomly select some entire clusters.
## Systematic Sampling:
- Choose every k-th individual after a random starting point.

# 3.9 Sampling Distributions
- The distribution of a statistic calculated from many samples.
- E[X_bar] = mu ; mu -> population mean
- SD(X_bar) = SD(X)/sqrt(n) ; SD -> Population SD, n -> sample size , SD of sampling distribution of the sample mean (Also called "Standard Error of the mean")

# 3.10 Central Limit Theorem (CLT)
- When sufficiently large random samples from a population are taken, the sampling distribution of the sample mean becomes approximately normal, regardless of the population's original distribution, provided relavent conditions are satisfied.
- Usually sample size, n >= 30 gives a large enough sampling distribution but it is not a universal number.
- CLT only talks about the sampling distribution, not necessarily the population.
- In real world, data is often messy and skewed. So we can often use CLT toreason about sample means.

# 3.11 Confidence Intervals (CI)
- Suppose we dont know the population mean, and because of sampling variability, the sample mean keeps changing. So we'd like to say the population mean lies between 'a' and 'b'. This is the idea of Confidence Interval.
- It is a range of plausible values for an unknown population parameter calculated from sample data.
- It has 2 parts:
    - Point Estimate: Our best single estimate
    - Interval Estimate: A range around that estimate.
- CI generally looks like: point estimate +- margin of error
- A larger SE means the sample mean is more variable, so we generally need a wider interval.
- Margin of Error = z* * SE ; z* -> critical value determined by our confidence level
- CI = X_bar +- Margin of error
- 95% Confidence: If we repeatedly took random samples and constructed a 95% confidence interval using the same procedure each time, approx 95% of those intervals would contain the true population parameter.
- z* for 95% confidence level is 1.96; higher the confidence => wider the interval
- 90% -> z* = 1.645 ; 95% -> z* = 1.96 ; 99% -> z* = 2.576
- In real life we do not know the population variance, so we use sample variance for calculation.
- CI = X_bar +- t* * s/sqrt(n) ; 
- t* depends on confidence level and degrees of freedom
- For a one sample mean, df = n - 1

# 3.12 Hypothesis Testing
- Null Hypothesis, H0: It represents the default position or the claim we're testing.
- Alternate Hypothesis, H1: It represents what we're looking for evidence for
- We start by assuming the null hypothesis is true, and we try to find how unusual is the data we observerd
- Test Statistic = (Observed result - Null hypothesis value)/Standard Error
- For a sample mean when population sigma is known: 
    z = (X_bar - mu_0) / (sigma/sqrt(n))
- When sigma is unknown, we use s:
    t = (X_bar - mu_0) / (s/sqrt(n))
- If z = 0: X_bar = mu_0 => Very little evidence against H0
- If z = 1: Result is 1 standard error away, not unusual.
- If z = 4: Result is 4 standard error away, stronger evidence against H0
- As |z| or |t| increases => stronger evidence against H0
- To quantify how unusual the result is we use p-value
- p-value is the probability of observing a result atleast as extreme as the one we observed, assuming null hypothesis is true
- Before performing a hypothesis test, we typically choose a significance level, alpha. Common choices are 0.05 and 0.01
- alpha is our threshold for deciding whether the evidence against H0 is sufficiently strong
- For eg: alpha = 0.05:
    if p < 0.05, we reject H0
    if p >= 0.05, we fail to reject H0 (we only fail to reject as we dont have enough evidence to reject H0, doesnt mean H0 is true)
- Right tailed: We are simply looking for an increase. H0: mu = 100 ; H1: mu > 100; Only unusally large values count as evidence against H0
- Left tailed: We are simply looking for a decrease. H0: mu = 100 ; H1: mu < 100; Only unusally small values count as evidence against H0
- Two tailed: We are looking for any difference. H0: mu = 100 ; H1: mu != 100; Both unusally high and unusually low values count as evidence against H0
- Suppose we test: H0 : mu=100 at alpha=0.05, a corresponding 95% confidence interval gives us another way to think about the same evidence. If 100 is outside the 95% confidence interval, that's evidence against H0 at the 5% significance level for the corresponding two-sided test. If 100 is inside the interval, we fail to reject H0.

# 3.13 Type I & II Errors
- In reality, there are 2 possibilities: H0 is actually true; H0 is actually false. And 2 possible decisions: Reject H0; Fail to reject H0. This gives us 4 possible situations
| Reality  |  Our decision  |    Result     |
+----------+----------------+---------------+
| H0 true  | Fail to reject |   Correct     |
| H0 true  |    Reject      | Type I error  |
| H0 false |    Reject      |   Correct     |
| H0 false | Fail to reject | Type II error |
- Type I error: This occurs when we reject H0 when H0 is actually true. This is a False Positive. 
- Type II error: This occurs when we fail to reject H0 when H0 is actually false. This is a False Negative.
- Significance level, alpha = P(Type I error)
- beta = P(Type II error)
    Power = 1-beta
- Power is the probability that the test correctly detects an effect when a real effect exists
    Power = P(Reject H0 | H0 is false)
- Generally larger sample size => higher power => lower type II error probability, assuming other relevant factors remain fixed.

# 3.14 Effect size
- Effect size measures the magnitude of a difference or relationship. This tells us "How much?" rather than just "Is there evidence of a difference?"
- Absolute difference: Difference between the new and old value.
- Relative increase: Percent difference between the new and old value
- We standardize the difference so we can compare the effect with other experiments with different units.
- Cohen's d:
    d = (X1_bar - X2_bar) / s_pooled ; s_pooled -> typical amount of variation within the groups
- Common Cohen's d guidelines (but universal):
    |  |d|  | Rough interpretation       |
    +-------+----------------------------+
    |  0.2  | Small standardized effect  |
    |  0.5  | Medium standardized effect |
    |  0.8  | Large standardized effect  |
- Effect and p-value:
| Effect size | p-value | Interpretation                                                         |
+-------------+---------+------------------------------------------------------------------------+
|    Small    |  Small  | Real but potentially practically unimportant                           |
|    Large    |  Small  | Strong evidence of an important effect                                 |
|    Small    |  Large  | Weak evidence; may need more data                                      |
|    Large    |  Large  | Potentially important effect, but insufficient evidence/noisy estimate |

# 3.15 A/B Testing
- A/B test is a controlled experiment where we randomly divide users into groups and expose them to different versions of something.
- Usually, A = Control => existing/current version; B = Treatment => new version
- Conversion rate = metric that you want to measure, for eg:, Puchases/Eligible users
- Absolute treatment effect: delta = conversion rate in treatment - conversion rate in control
- Absolute treatment effect * 100 gives us the percentage-point change
- Relative lift = Absolute treatment effect / conversion rate of control
- General flow if A/B test:
    - Define the question
    - Define the metric
    - Define hypotheses
    - Randomly assign users
    - Run the experiment
    - Compare groups
    - Make a decision
- Even if treatment is better under one metric, it might cause other metrics to perform poorly, so launching treatment could be a mistake. These additional metrics are called Gaurdrail metrics.
- Minimum Detectable Effect (MDE): Suppose current conversion is 10% and business says we only care about improvement of atleast 1 percentage point, then 10% -> 11% is our minimum detectable effect or MDE. Smaller effect requires larger samples to detect reliably.
- Eg: 
    pA = 0.10 ; pB = 0.12 ; nA = nB = 10000 ; MDE = 1 percentage point
    H0: pB = pA ; H1: pB > pA
    - Step 1: Observe difference:
        pB - pA = 0.02 ; now we find how large this is relative to the amount of random variation we'd expect under H0
    - Step 2: Standard error under H0:
        For 2-proportion test, when null hypothesis says pA = pB, we estimate the common conversion rate using pooled proportion
        Total purchases = 2200
        total users = 20000
        p_pooled = 2200/20000 = 0.11
        So under H0 we are treating common conversion rate as approx 11%
        SE of the difference:
            SE = sqrt(   p * (1-p) * ( (1/nA) + (1/nB) )   )
            SE = sqrt( 0.11 * 0.89 * (1/10000 + 1/10000))
            SE = 0.00443
        So our observed difference of 0.02 is about 0.00445 standard errors per unit difference.
    - Step 3: Test statistic:
        z = (pb - pa) / SE
        z = 4.51
        This is very large z-score. The farther the test statistic is from 0, the more unusual the observed result is under H0.
        Observed difference is about 4.5 standard errors above the null expectation.
    - Step 4: p-value:
        z-score 4.51 gives very small p-value = 3e-6 
        So p < 0.05
        So we reject H0 at 5% significance level
    - Step 5: Confidence Interval:
        For difference is 2 proportions, the approximate 95% CI is
        CI = (pB - pA) +- 1.96 * sqrt( (pA(1 - pA)/nA) + (pB(1 - pB)/nB) )
        CI = 0.02 +- 0.0065
        CI = [0.0135, 0.0265]
        CI = [1.35, 2.65] percentage points
        The data are consistent with an improvement somewhere in that range.
        Entire interval is above zero. That agrees with out hypothesis test: data provides strong evidence that treatment conversion is higher than control conversion.
        Even lower bound is above the business 1-percentage-point MDE
    - Step 6: Conclusion:
        The new recommendation algorithm increased observed conversion from 10% to 12%, an absolute increase of 2 percentage points and a 20% relative lift. The difference was statistically significant (p ~ 3e-6). The approximate 95% CI for the improvement is 1.35–2.65 percentage points, which is above the predefined 1-point practical threshold.
