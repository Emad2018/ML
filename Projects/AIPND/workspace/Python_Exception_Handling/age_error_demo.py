class AgeError(Exception):
    pass


age = input("Enter your age: ")
try:
    age = int(age)
    if age < 0 or age > 120:
        raise AgeError
    print(f"Your age is {age}")
except ValueError:
    print("Invalid number…")
except AgeError:
    print("Invalid age out of range [0-120]")
