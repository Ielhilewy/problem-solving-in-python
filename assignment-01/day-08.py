# Question: Find the positions of lowercase vowels in a word.
# Approach: Store each lowercase vowel's index in a dictionary.

#num15
t = input("Enter a word: ")
v = "aeiou"
result = {}

for i in range(len(t)):
    ch = t[i]
    if ch in v:
        if ch in result:
            result[ch].append(i)
        else:
            result[ch] = [i]

print(result)
