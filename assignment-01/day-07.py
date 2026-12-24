# Question: Find the peak elements in a list.
# Approach: Compare each interior element with its two neighbors.

#num13
nums = [1, 5, 2, 6, 3]
peaks = []

for i in range(1, len(nums) - 1):
    if nums[i] > nums[i - 1] and nums[i] > nums[i + 1]:
        peaks.append(nums[i])

print("Peaks:", peaks)
# Question: Group dictionary keys by their values.
# Approach: Collect each key in a list under its value.

#num14
l = {'A': 1, 'B': 2, 'C': 1}
f = {}

for key, value in l.items():
    if value in f:
        f[value].append(key)
    else:
        f[value] = [key]

print(f)
