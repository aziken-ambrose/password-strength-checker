password = input("Enter your password: ")
if len(password) < 8:
    print("Password is too short")
else:
    score = 0
    if len(password) >= 8 and len(password) <= 9:
        score = score + 2
    elif len(password) >= 10:
        score = score + 4
    for character in password:
        if character.isupper():
            score = score + 2
            break
    for character in password:
        if character.isdigit():
            score = score + 2
            break
    for character in password:
        if not character.isalnum():
            score = score + 4
            break
    print(score)
#
    if score <= 8:
        print("Weak")
    elif score  >= 9 and score <= 10:
        print("Medium")
    else:
        print("Strong")