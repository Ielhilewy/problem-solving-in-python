# Question 1: Extract letters from a string and add up its digits.
# Approach: Collect letters and digits separately, then join the letters and sum the digits.

#num1=>
x = input("Enter a string: ")

letters = []
numbers = []

for i in x:
    if i.isalpha():
        letters.append(i)
    elif i.isdigit():
        numbers.append(int(i))

word = "".join(letters)
total = sum(numbers)

print(f'Word: "{word}", Sum: {total}')

# Question 2: Validate a password's 8-16 character length, uppercase, and special-character requirements.
# Approach: Scan for uppercase and @#$ characters, then combine those checks with the length check.

#num2
pas=input("Enter your passward")
special=("@#$")
upper= False
specialcase=False
for i in pas:
    if i.isupper():
        upper = True
    if i in special: 
        specialcase= True

if len(pas)>= 8 and len(pas)<=16 and upper and specialcase:
    print("Passward is secure")
else:
        print("Passward is not secure")
