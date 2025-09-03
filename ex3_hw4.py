import math as m
from scipy.stats import t as student

# Student's test statistics function:
def statistic_test_student(μ1, μ2, σ1, σ2, n1, n2):

  Sp = m.sqrt(((n1 - 1) * σ1 ** 2 + (n2 - 1) * σ2 ** 2) / (n1 + n2 - 2))
  t = (μ1 - μ2) / (Sp * m.sqrt(1 / n1 + 1 / n2))

  return t

a  = 0.05 # Level of significance
μ1 = 1.07 # Mean value for Machine I
μ2 = 1.18 # Mean value for Machine II
σ1 = 0.10 # Standard deviation for Machine I
σ2 = 0.12 # Standard deviation for Machine II
n1 = 100  # Number of packages for Machine I (sample size)
n2 = 100  # Number of packages for Machine II (sample size)
n  = 100  # Degrees of freedom (n = n1 = n2)

# For the two machines:
t = statistic_test_student(μ1, μ2, σ1, σ2, n1, n2)
print(f"t = {t}")

# Critical region: 
quantile = student.ppf(a/2, n-1)
print(f"The critical region is: (-inf, {-abs(quantile)}) U ({abs(quantile)}, +inf)")

if t > abs(quantile) or t < -abs(quantile):
    print("The t value is into the critical region.")
    print(f"Therefore, the two machines function differently in significance level a = {a}")
else:
    print("The t value is out of the critical region.")

# Ιf the mean value μ2 = μ1 + δ, we find the δ values for being into the critical region:
δmax = abs(quantile) / (statistic_test_student(μ1, μ2, σ1, σ2, n1, n2) / (μ1 - μ2)) 

print(f"If μ2 = μ1 + δ, then must be δ < {δmax} with significance level a = {a}")

