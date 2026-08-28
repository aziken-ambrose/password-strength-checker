password = input("Enter your password: ")
if len(password) < 8:
    print("Password is too short")
else:
    score = 0
    if len(password) >= 8 and len(password) <= 9:
        score = score + 2
    elif len(password) >= 10:
        score = score + 4
    if any(character.isupper() for character in password):
            score = score + 2
    if any(character.isdigit() for character in password):
            score = score + 2
    if any(not character.isalnum() for character in password):
            score = score + 4           
    print(score)
#
    if score <= 8:
        print("Weak")
    elif score  >= 9 and score <= 10:
        print("Medium")
    else:
        print("Strong")