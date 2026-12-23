# Question 11: Check whether a word or phrase is a palindrome, ignoring case and spaces.
# Approach: Lowercase the text, remove spaces, reverse it, and compare the two strings.

#num 11
w = input("Enter a word: ")

clean = w.lower().replace(" ", "")

reversed_text = ""
for i in clean:
    reversed_text = i + reversed_text
print(w)
print(clean == reversed_text)
# Question 12: Print a square pattern where row i contains i repeated n times.
# Approach: Use nested loops to print each row number n times.

#num12
n = int(input("Enter a number"))

for i in range(1, n + 1):
    for j in range(n):
        print(i, end=" ")
    print()
