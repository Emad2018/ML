# Task 1
number = input("Enter a number: ")
try:
    number = int(number)
    print(f"You have entered number {number}")
except ValueError:
    print("Invalid number…")
