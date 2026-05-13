import re


def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    return score


password = input("Enter password: ")

sc = check_password_strength(password)

print("Strength Score:", sc, "/5")

if sc <= 2:
    print("Strength: Weak")
elif sc <= 4:
    print("Strength: Medium")
else:
    print("Strength: Strong")
