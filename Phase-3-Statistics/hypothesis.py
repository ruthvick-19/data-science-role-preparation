from scipy import stats
import numpy as np

def basic_hypothesis():
    np.random.seed(42)

    mu0 = 400
    spendings = np.random.normal(loc=400,scale=100,size=400)


    t_statistic, p_value = stats.ttest_1samp(spendings,popmean=mu0)

    print(f"Sample mean: {np.mean(spendings)}")
    print("Sample size:", len(spendings))
    print(f"null mean: {mu0}")
    print(f"t-statistic: {t_statistic}")
    print(f"p-value: {p_value}")

    alpha = 0.05

    if p_value < alpha:
        print("Reject H0")
    else:
        print("Fail to reject H0")

def type1_error():
    np.random.seed(42)

    true_mean = 400
    true_sd = 100
    sample_size = 30
    num_simulations = 100000
    alpha = 0.05

    false_positives = 0

    for _ in range(num_simulations):
        sample = np.random.normal(loc = true_mean,scale = true_sd, size = sample_size)
        _ , p_value = stats.ttest_1samp(sample, popmean=true_mean)

        if p_value < alpha:
            false_positives +=1

    false_positive_rate = false_positives / num_simulations

    print(f"Simulations: {num_simulations}")
    print(f"False positives: {false_positives}")
    print(f"Observed false-positive rate: {false_positive_rate}")

type1_error()