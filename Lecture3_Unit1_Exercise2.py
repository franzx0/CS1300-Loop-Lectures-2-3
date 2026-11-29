# Lecture 3 - Mini-Unit 1 - Exercise 2
# Print the first even number and stop searching.

numbers = [3, 7, 9, 2, 11, 4, 13]

for num in numbers:
    if num % 2 == 0:
        print(num)
        break
