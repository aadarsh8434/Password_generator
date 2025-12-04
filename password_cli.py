import string
import secrets

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    # Ensure at least one of each type
    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    all_chars = uppercase + lowercase + digits + special
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


if __name__ == "__main__":
    user_input = input("Enter password length (default 12): ").strip()

    # If user presses enter → default = 12
    if user_input == "":
        length = 12
    else:
        length = int(user_input)

    print("\nGenerated Password:", generate_password(length))
