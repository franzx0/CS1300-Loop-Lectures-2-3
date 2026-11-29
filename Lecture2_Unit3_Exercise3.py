# Lecture 2 - Mini-Unit 3 - Exercise 3
# A while loop works best because we stop when the user chooses 3.

choice = ""

while choice != "3":
    print("1. Add two numbers")
    print("2. Subtract two numbers")
    print("3. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        first = float(input("First number: "))
        second = float(input("Second number: "))
        print("Result:", first + second)
    elif choice == "2":
        first = float(input("First number: "))
        second = float(input("Second number: "))
        print("Result:", first - second)
    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid choice.")
    print()
