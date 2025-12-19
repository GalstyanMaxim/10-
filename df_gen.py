import numpy as np
import pandas as pd

np.random.seed(42)
n = 300
mean_a, mean_b = 3.5, 2.5
std_a, std_b = 1.0, 1.0


load_time_a = np.random.normal(loc=mean_a, scale=std_a, size=n)
load_time_b = np.random.normal(loc=mean_b, scale=std_b, size=n)


df = pd.DataFrame({
    "group": ["A"] * n + ["B"] * n,
    "load_time": np.concatenate([load_time_a, load_time_b])
})


df.to_csv("ab_load_times.csv")