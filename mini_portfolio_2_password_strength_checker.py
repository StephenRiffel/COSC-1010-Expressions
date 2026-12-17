# Password Strength Checker and Generator
# Checks how strong a password is and can create a random one.

import secrets  # secure random choices, meant for passwords
import string   # ready-made strings of letters and digits

# A list of passwords that are too easy to guess
COMMON_PASSWORDS = ["password", "password123", "123456", "12345678",
                    "qwerty", "letmein", "iloveyou", "admin"]

SYMBOLS = "!@#$%^&*?-_"
MIN_LENGTH = 12
MAX_LENGTH = 64


def check_password(password):
    """Return a score from 0 to 5 and a list of tips."""
    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    # Look at one character at a time and record what kind it is
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif not char.isspace():
            has_symbol = True

    score = 0
    tips = []

    # Each rule passed earns 1 point; each rule failed adds a tip
    if len(password) >= MIN_LENGTH:
        score += 1
    else:
        tips.append(f"Use at least {MIN_LENGTH} characters.")

    if has_upper:
        score += 1
    else:
        tips.append("Add an uppercase letter.")

    if has_lower:
        score += 1
    else:
        tips.append("Add a lowercase letter.")

    if has_digit:
        score += 1
    else:
        tips.append("Add a number.")

    if has_symbol:
        score += 1
    else:
        tips.append("Add a symbol such as ! or ?")

    # Reject any password that contains a common one.
    # lower() means "PassWord123!" is caught too.
    if any(word in password.lower() for word in COMMON_PASSWORDS):
        score = 0
        tips = ["This is a very common password. Pick something else."]

    return score, tips


def strength_bar(score):
    """Turn a score into a bar like [####------] with a label."""
    filled = score * 2  # 5 points fill 10 spaces
    bar = "#" * filled + "-" * (10 - filled)

    if score <= 2:
        label = "Weak"
    elif score <= 4:
        label = "Medium"
    else:
        label = "Strong"

    return f"[{bar}] {label}"


def generate_password(length):
    """Build a random password that passes all five rules."""
    all_characters = string.ascii_letters + string.digits + SYMBOLS

    # Keep trying until the password scores 5 out of 5
    while True:
        characters = []
        for _ in range(length):
            characters.append(secrets.choice(all_characters))
        password = "".join(characters)  # turn the list into a string

        score, tips = check_password(password)
        if score == 5:
            return password


def check_menu():
    """Ask for a password and show the results."""
    password = input("Type a made-up password: ")

    if password == "":
        print("You did not type anything.")
        return

    score, tips = check_password(password)
    print("Strength:", strength_bar(score))
    for tip in tips:
        print(" -", tip)


def generate_menu():
    """Ask for a length and show a new password."""
    answer = input(f"Length ({MIN_LENGTH}-{MAX_LENGTH}): ").strip()

    if not answer.isdecimal():
        print("Please type a whole number.")
        return

    length = int(answer)
    if length < MIN_LENGTH or length > MAX_LENGTH:
        print("That length is out of range.")
        return

    print("New password:", generate_password(length))


def main():
    """Show the menu until the user chooses to quit."""
    print("=== Password Tool ===")

    while True:
        print("\nType: check, generate, or quit")
        choice = input("> ").strip().lower()

        if choice == "check":
            check_menu()
        elif choice == "generate":
            generate_menu()
        elif choice == "quit":
            print("Goodbye!")
            break
        else:
            print("I don't know that command.")


if __name__ == "__main__":
    main()
