import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

# Step 1: Create two samples
np.random.seed(42)

sample1 = np.random.normal(10, 2, 30)
sample2 = np.random.normal(12, 2, 30)

# Step 2: Perform two-sample t-test
t_statistic, p_value = stats.ttest_ind(sample1, sample2)

# Step 3: Set significance level
alpha = 0.05

# Step 4: Display results
print("T-statistic:", t_statistic)
print("P-value:", p_value)

# Step 5: Check the hypothesis
if p_value < alpha:
    print("Reject the Null Hypothesis")
    print("There is a significant difference between the two samples.")
else:
    print("Accept the Null Hypothesis")
    print("There is no significant difference between the two samples.")

# Step 6: Plot the samples
plt.hist(sample1, alpha=0.5, label="Sample 1")
plt.hist(sample2, alpha=0.5, label="Sample 2")

plt.xlabel("Values")
plt.ylabel("Frequency")
plt.title("Two-Sample t-Test")
plt.legend()
plt.show()
