# Lecture 3 - Mini-Unit 2 - Exercise 3
# Print words longer than 2 characters that do not start with x.

words = ["hi", "xerox", "", "python", "xy", "code", "x", "algorithm"]

for word in words:
    if word == "":
        continue
    if len(word) <= 2:
        continue
    if word[0] == "x":
        continue
    print(word)
