# Question 7: Sum the digits of a two-digit number, then sum the result's digits if needed.
# Approach: Add the two digits, then add the resulting digits when the sum has two digits.

#num7
num = input("Enter a number of multiple digits: ")

if len(num) > 2 or len(num)<2 :
    print("Please enter a number with  2 digits.")
else:
    result = 0
    for i in num:
        result += int(i)
    print(result)
    total=0
    for i in str(result) :
        if len(str(result))==2 :
            total+=int(i)
    print(total)        
        
# Question 8: List each number alongside its frequency in the list.
# Approach: Track each unique number and pair it with its count.

#num8

numbers = [5, 5, 5, 7, 8, 8, 9]

result = []
unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

        frequency = numbers.count(i)

        result.append((i, frequency))

print(result)
