# Question 1: Normalize a random 3x3 array to the 0-1 range with min-max scaling.
import numpy as np

#num1
x = np.random.randint(1, 101, size=(3, 3))
norm = (x - x.min()) / (x.max() - x.min())

print("Original array:")
print(x)
print("Normalized array:")
print(norm)

# Output:
# Original array:
# [[41 18 91]
#  [55 65 83]
#  [16 62 59]]
# Normalized array:
# [[0.33333333 0.02666667 1.        ]
#  [0.52       0.65333333 0.89333333]
#  [0.         0.61333333 0.57333333]]
