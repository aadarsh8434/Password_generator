import string
import secrets

def generate_password(length=12):
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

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
    count = int(input("How many passwords? "))
    length = int(input("Password length? "))

    with open("passwords.txt", "w") as f:
        for _ in range(count):
            f.write(generate_password(length) + "\n")

    print("Passwords saved to passwords.txt")
