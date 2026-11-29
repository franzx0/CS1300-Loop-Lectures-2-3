# Lecture 2 - Mini-Unit 3 - Exercise 2
# First conversion: for to while.
# The for version is better because the number of steps is known.

i = 10
while i >= 1:
    print(i)
    i -= 1

print()

# Second conversion: while to for.
# It is possible here because this example needs 10 doublings.
# But the while version is better if the stopping limit changes.
value = 1
for i in range(10):
    value *= 2
    print(value)
