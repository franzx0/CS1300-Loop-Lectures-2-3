# Lecture 3 - Mini-Unit 3 - Exercise 3
# Same output as the original, using while and a flag.
# No break, continue, or loop-else.

data = [10, -5, 20, 0, 30, -15, 40]
total = 0
index = 0
stopped = False

while index < len(data) and not stopped:
    value = data[index]
    if value > 0:
        total += value
        print(f"Added {value}, total: {total}")
    elif value == 0:
        print("Zero encountered — stopping.")
        stopped = True
    # Negative values are skipped.
    index += 1

if not stopped:
    print("Processed all items.")
print(f"Final total: {total}")
