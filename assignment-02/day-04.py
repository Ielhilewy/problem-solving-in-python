# Question 4: Print the indexes of the rows in a 6x4 matrix whose sum is even.
import numpy as np

#num4
matrix = np.random.randint(1, 100, size=(6, 4))
sums = matrix.sum(axis=1)
even = sums % 2 == 0

print("matrix=", matrix)
print("sums =", sums)
print("Even of sum rows:", np.where(even)[0])

# Output:
# matrix= [[62 48 63 92]
#  [59 70 76 88]
#  [91 74 28 32]
#  [17 58 48 73]
#  [67 45 81 46]
#  [82 47 29 81]]
# sums = [265 293 225 196 239 239]
# Even of sum rows: [3]
