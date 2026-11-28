string_list = [
    "This is the first line.",
    "This is the second line.",
    "This is the third line.",
]

try:
    with open("input.txt", "r") as file:
        content = file.read()
        content = content.upper()
        with open("modified.txt", "w") as output_file:
            output_file.write(content)
        print("Content read from input.txt and written to modified.txt successfully.")
except FileNotFoundError:
    print("File not found.")
except PermissionError as e:
    print(f"Permission denied: {e}")
except Exception as e:
    print(f"An error occurred: {e}")
