# Question 5: Calculate each student's average and identify honor-roll students.
# Approach: Average the scores, then mark averages of at least 90 as Honor Roll.

#num5
students = {
    'Ibrahim': [95, 90, 92],
    'mohamed': [80, 85, 70],
}
for name , score in students.items():
    ave= sum(score)/3
    if ave >= 90 :
            print(name , "=", ave, " - Honor Roll")
    else:
             print(name , "=", ave)

                  
# Question 6: Interleave two words when they have the same length.
# Approach: Check the lengths, then alternate characters from each word.

#num6
t1 = input("Enter the first word: ")
t2 = input("Enter the second word: ")

if len(t1) != len(t2):
    print("The words must be the same length.")
else:
    result = ""
    for i in range(len(t1)):
        result += t1[i]
        result += t2[i]
    print(result)
