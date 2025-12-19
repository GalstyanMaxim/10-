import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

data = pd.read_csv("ab_load_times.csv")
group_a = data[data["group"] == "A"]["load_time"].values
group_b = data[data["group"] == "B"]["load_time"].values

alpha = 0.05

mean_a = np.mean(group_a)
mean_b = np.mean(group_b)
std_a = np.std(group_a, ddof=1)
std_b = np.std(group_b, ddof=1)
n_a, n_b = len(group_a), len(group_b)

print(f"Среднее время загрузки A: {mean_a:.3f} c")
print(f"Среднее время загрузки B: {mean_b:.3f} c")


t_stat, p_value_two_sided = stats.ttest_ind(group_a, group_b, equal_var=False)


if mean_b < mean_a:
    p_value_one_sided = p_value_two_sided / 2
else:
    p_value_one_sided = 1 - p_value_two_sided / 2

print(f"t-статистика: {t_stat:.3f}")
print(f"p-value (односторонний тест B<A): {p_value_one_sided:.5f}")


def mean_confidence_interval(sample, confidence=0.95):
    m = np.mean(sample)
    s = np.std(sample, ddof=1)
    n = len(sample)
    t_crit = stats.t.ppf((1 + confidence) / 2, df=n-1)
    half_width = t_crit * s / np.sqrt(n)
    return m - half_width, m + half_width

ci95_a = mean_confidence_interval(group_a, confidence=0.95)
ci95_b = mean_confidence_interval(group_b, confidence=0.95)

ci99_a = mean_confidence_interval(group_a, confidence=0.99)
ci99_b = mean_confidence_interval(group_b, confidence=0.99)

print(f"95% ДИ для A: ({ci95_a[0]:.3f}, {ci95_a[1]:.3f})")
print(f"95% ДИ для B: ({ci95_b[0]:.3f}, {ci95_b[1]:.3f})")
print(f"99% ДИ для A: ({ci99_a[0]:.3f}, {ci99_a[1]:.3f})")
print(f"99% ДИ для B: ({ci99_b[0]:.3f}, {ci99_b[1]:.3f})")


plt.figure(figsize=(10, 6))
plt.hist(group_a, bins=30, alpha=0.6, label="Версия A", color="red", density=True)
plt.hist(group_b, bins=30, alpha=0.6, label="Версия B", color="green", density=True)

plt.axvline(mean_a, color="red", linestyle="--", label=f"Mean A = {mean_a:.2f} c")
plt.axvline(mean_b, color="green", linestyle="--", label=f"Mean B = {mean_b:.2f} c")

plt.title("Распределение времени загрузки страниц (A/B-тест)")
plt.xlabel("Время загрузки, с")
plt.ylabel("Плотность")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()