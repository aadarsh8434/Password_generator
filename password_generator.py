import string
import secrets

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    # Character sets
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    # Ensure at least 1 of each type
    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special)
    ]

    # Combine all characters
    all_chars = uppercase + lowercase + digits + special

    # Fill remaining characters
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    # Shuffle to avoid predictable patterns
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# Run the password generator
if __name__ == "__main__":
    print("Generated Password:", generate_password(12))
