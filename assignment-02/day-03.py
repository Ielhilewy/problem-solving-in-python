# Question 3: Find the second largest value in each column of a random 5x5 array.
import numpy as np

#num3
arr = np.random.randint(1, 101, size=(5, 5))
second_largest = np.sort(arr, axis=0)[-2]

print("Array=",arr)
print("Second largest in each column:", second_largest)

# Output:
# Array= [[ 50  48  46  48  55]
#  [ 86   1 100  44  99]
#  [ 27  49  93  18  39]
#  [ 81  73  71  14  36]
#  [ 16  59  90  35  91]]
# Second largest in each column: [81 59 93 44 91]
