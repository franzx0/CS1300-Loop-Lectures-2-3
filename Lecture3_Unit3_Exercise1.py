# Lecture 3 - Mini-Unit 3 - Exercise 1
# The else runs only if no negative number was found.

numbers = [1, 2, 3, 4, 5]
print("Test 1:")
for num in numbers:
    if num < 0:
        print(f"Found negative number: {num}")
        break
else:
    print("All numbers are positive!")

numbers = [1, 2, -3, 4, 5]
print("Test 2:")
for num in numbers:
    if num < 0:
        print(f"Found negative number: {num}")
        break
else:
    print("All numbers are positive!")
