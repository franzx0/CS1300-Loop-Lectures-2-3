# Lecture 3 - Mini-Unit 2 - Exercise 2
# Average only scores from 0 to 100.

scores = [85, -5, 92, 150, 78, 45, 200]
total = 0
count = 0

for score in scores:
    if score < 0 or score > 100:
        continue
    total += score
    count += 1

print("Average:", total / count)
