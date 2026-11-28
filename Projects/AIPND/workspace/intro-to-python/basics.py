# Variables & input: declare variables of different types,
# then use input() to receive a name and age
# from the user and print a personalised greeting.
int_var = 5
string_var = "Sie sind sehr schön"

name = input("Wer sind Sie?\n")
age = input("Wie alt Sind Sie?\n")

print(f"greetings : {name} ist {age} Jahre alt und {string_var}")

# Type conversion: convert the age string to an integer and calculate the birth year.
# Handle a wrong input type with a clear error message.
try:
    age_int = int(age)
    birth_year = 2026 - age_int
    name = name.upper()
    name = name.replace("O", "0")
    name = name.lower()
    oindex = string_var.find("ö")
    string_var = string_var[:oindex] + string_var[oindex:]
    f_greeting = f"f_greeting : {name} sind {age} Jahre alt und {string_var} "
    formated_greetings = "formated_greetings : {} sind {} Jahre alt und {}".format(
        name, age, string_var
    )
    print(f_greeting)
    print(formated_greetings)
except:
    print("Wrong age type.age shall be intger number")
