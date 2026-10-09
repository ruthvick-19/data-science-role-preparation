import numpy as np

def normal_sampling():
    np.random.seed(42)

    population = np.random.normal(loc=400, scale=100, size = 10000)

    sample_means = []

    for _ in range(1000):
        sample = np.random.choice(population,size=30)
        sample_means.append(np.mean(sample))
    print(f"Population mean: {np.mean(population)}")
    print(f"Mean of sample means: {np.mean(sample_means)}")
    print(f"SD of sample means: {np.std(sample_means)}" )

def changing_samples():
    np.random.seed(42)
    population = np.random.normal(loc=400, scale=100, size = 10000)
    for n in [5,30,100]:
        sample_means=[]
        for _ in range(1000):
            sample = np.random.choice(population,size=n)
            sample_means.append(np.mean(sample))
        print(
            f"Sample size: {n:3d} | "
            f"Mean: {np.mean(sample_means):.2f} | "
            f"Observed SE: {np.std(sample_means):.2f} | "
            f"Theoretical SE: {100/np.sqrt(n):.2f}"
        )

changing_samples()