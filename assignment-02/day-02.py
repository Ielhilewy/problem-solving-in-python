# Question 2: Find the value in a random 10-number array closest to a number the user enters.
import numpy as np

#num2
arr = np.random.randint(1, 101, size=10)
x = int(input("Please enter a number"))
distance = np.abs(arr - x)
near = np.argmin(distance)

print("Array:", arr)
print("X =", x)
print("Closest value:", arr[near])

# Output:
# Array: [45 23 28 87 67 80  9 20 51 22]
# X = 90
# Closest value: 87
