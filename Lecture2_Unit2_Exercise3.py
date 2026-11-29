# Lecture 2 - Mini-Unit 2 - Exercise 3
# Double a value until it exceeds 1000.

value = 1
doublings = 0
print(value)

while value <= 1000:
    value *= 2
    doublings += 1
    print(value)

print(f"It took {doublings} doublings to exceed 1000.")
