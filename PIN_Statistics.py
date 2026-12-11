# PIN STATISTICS: Why Top 20 PINs Cover 29% of Users
# Author: Nokutenda Manyembere - Cyber_zw
# Purpose: AI Evaluation Task - Can AI correctly reason about authentication risk?

import numpy as np
import matplotlib.pyplot as plt

# Data: Simulated distribution based on real-world PIN research
# Top 20 PINs from published research (e.g., 1234, 1111, 0000, 1212, etc.)
# Total users = 10000 for demonstration

np.random.seed(42)
total_users = 10000

# Top 20 PINs cover 29% - this is the key finding
top_20_coverage = 0.29
top_20_users = int(total_users * top_20_coverage)

# Remaining 9980 PINs share 71%
remaining_users = total_users - top_20_users

print(f"Total Users: {total_users}")
print(f"Users using Top 20 PINs: {top_20_users} ({top_20_coverage*100}%)")
print(f"Users using other PINs: {remaining_users} ({(1-top_20_coverage)*100}%)")

# Probability calculation: Attacker tries Top 20 PINs
# What is P(success) if attacker tries 20 most common PINs?
p_success_20 = top_20_coverage
print(f"\nP(Attacker guesses correctly with 20 tries) = {p_success_20:.2%}")

# What if system blocks Top 20 PINs?
# Then attacker must guess from remaining 9980 PINs
p_success_after_block = 1 / 9980
print(f"P(Success after blocking Top 20) = {p_success_after_block:.4%}")
print(f"Risk reduction: {p_success_20 / p_success_after_block:.0f}x safer")

# Reference Solution for AI Evaluation:
# AI must NOT say "blocking Top 20 doesn't help much"
# Correct answer: Blocking Top 20 reduces success from 29% to 0.01% = 2900x improvement

# Rubric for grading AI:
# - Correct: Calculates 29% coverage correctly
# - Correct: Calculates post-block probability as 1/9980
# - Incorrect: Assumes uniform distribution (1/10000 for all PINs)
# - Incorrect: Says "PINs don't matter, use biometrics" without math

# Visual
labels = ['Top 20 PINs', 'Other 9,980 PINs']
sizes = [top_20_users, remaining_users]
plt.pie(sizes, labels=labels, autopct='%1.1f%%')
plt.title('PIN Distribution: 29% of Users Use Only 20 PINs')
plt.show()
