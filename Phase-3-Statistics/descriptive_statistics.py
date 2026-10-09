import statistics
import numpy as np
import pandas as pd

# using statistics
def using_statistics():
    spending = [200, 250, 250, 300, 1000]
    print(f"Mean: {statistics.mean(spending)}")
    print(f"Median: {statistics.median(spending)}")
    print(f"Mode: {statistics.mode(spending)}")
    print(f"Range: {max(spending) - min(spending)}")
    print(f"Population variance: {statistics.pvariance(spending)}")
    print(f"Population SD: {statistics.pstdev(spending)}")

# using numpy
def using_numpy():
    spending = [200, 250, 250, 300, 1000]
    print(f"Mean: {np.mean(spending)}")
    print(f"Median: {np.median(spending)}")
    print(f"Population variance: {np.var(spending)}")
    print(f"Population SD: {np.std(spending)}")
    for p in [25, 50, 75, 90]:
        print(f"{p}th percentile: {np.percentile(spending,p)}")

# using pandas
def using_pandas():
    data = {
        "customer_id": [101, 102, 103, 104, 105],
        "spending": [200, 250, 250, 300, 1000],
        "visits": [2, 3, 3, 4, 8]
    }

    df = pd.DataFrame(data)
    print(df)
    print("\nSummary statistics")
    print(df.describe())
    print(f"Average spending: {df["spending"].mean()}")
    print(f"Median spending: {df["spending"].median()}")
    print(f"Total spending: {df["spending"].sum()}")

    print("Customers who spent more than 250")
    print(df[df["spending"] > 250])
    
    print(f"Average visits: {df["visits"].mean()}")

    df["segment"] = ["Regular", "Regular", "Regular", "Frequent", "Frequent"]
    print(df)
    print("\nAverage spending by segment")
    print(df.groupby("segment")["spending"].mean())

using_pandas()