# Lecture 3 - Mini-Unit 3 - Exercise 2
# Find the first vowel, or report that there are none.

word = "rhythm"
vowels = "aeiouAEIOU"

for letter in word:
    if letter in vowels:
        print(letter)
        break
else:
    print("No vowels found.")
