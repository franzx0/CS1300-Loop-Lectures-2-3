# Lecture 3 - Mini-Unit 1 - Exercise 3
# Give the user up to three password attempts.

correct_password = "secure123"

for attempt in range(3):
    password = input("Enter password: ")
    if password == correct_password:
        print("Access granted!")
        break
    if attempt == 2:
        print("Account locked.")
