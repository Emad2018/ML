string_list = [
    "This is the first line.",
    "This is the second line.",
    "This is the third line.",
]

try:
    with open("output.txt", "w") as file:
        for line in string_list:
            file.write(line + "\n")
        print("Lines written to output.txt successfully.")
except PermissionError as e:
    print(f"Permission denied: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
