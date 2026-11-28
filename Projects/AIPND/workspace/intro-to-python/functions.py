# Task 1
def sum(x, y):
    result = x + y
    return result


print(f"5 + 4 = {sum(5,4)}")
print(f"9 + 12 = {sum(9,12)}")
print(f"65 + 42 = {sum(65,42)}")


# Task 2
def format_name(first, last):
    """
    format_name: Function that return the name
    first  input first name
    last   input last name
    name   output the full name
    """
    name = first + " " + last
    return name


# Task 3
def exam_grade(score, total):
    result = -1
    if score >= 0 and total > 0:
        result = score / total * 100.0
        result = round(result, 1)
    else:
        print("score and total shall be postive values")
    return result


scores = [50, 0, 70, -5]
total = 70
for score in scores:
    result = exam_grade(score, total)
    if result != -1:
        print(f"for score {score} and total {total} the Percent :{result}")
    else:
        print("The score is not correct")
