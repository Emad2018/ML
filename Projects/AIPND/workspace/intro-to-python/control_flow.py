# 1-2 control flow
score = 80
attendance = 60
if score >= 85:
    result = "Distinction"
elif score >= 65:
    result = "Merit"
elif score >= 50:
    result = "Pass"
else:
    result = "Fail"
if result != "Fail" and attendance >= 80:
    print(f"result : {result}")
else:
    print(f"result : Fail")

# 3- While loop
retrycount = 2
secret_word = "Cairokee"
while retrycount:
    secret_word_user = input("Enter the secret word\n")
    if secret_word_user == secret_word:
        print("Legend")
        break
    else:
        retrycount -= 1
        print(f"you have {retrycount} count left")
# 4-for loop
new_word = ""
for vowel in secret_word:
    new_word += "*"
print(f"secret_word : {secret_word}")
print(f"new secret_word : {new_word}")


# 5-nested loop
x_list2d = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
y_list2d = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
result = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
for row in range(len(x_list2d)):
    for col in range(len(x_list2d[0])):
        result[row][col] = x_list2d[row][col] * y_list2d[row][col]

print(result)
