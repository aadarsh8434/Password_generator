import string
import secrets
import tkinter as tk
from tkinter import messagebox

def generate_password(length=12):
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = string.punctuation

    password = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(special),
    ]

    all_chars = uppercase + lowercase + digits + special
    password += [secrets.choice(all_chars) for _ in range(length - 4)]

    secrets.SystemRandom().shuffle(password)
    return "".join(password)

def generate():
    user_input = length_entry.get().strip()

    if user_input == "":
        length = 12
    else:
        if not user_input.isdigit():
            messagebox.showerror("Error", "Please enter a valid number")
            return
        length = int(user_input)

    result.set(generate_password(length))

# ---------------- GUI ----------------

root = tk.Tk()
root.title("Password Generator")
root.geometry("500x300")  # Bigger window

frame = tk.Frame(root)
frame.pack(pady=40)

# Length label
tk.Label(frame, text="Enter Password Length:", font=("Arial", 12)).pack()

# Input box
length_entry = tk.Entry(frame, font=("Arial", 12), width=10)
length_entry.pack(pady=5)

# Button
tk.Button(frame, text="Generate Password", font=("Arial", 12), command=generate).pack(pady=10)

# Output label
tk.Label(frame, text="Generated Password:", font=("Arial", 12)).pack()

# Output box
result = tk.StringVar()
tk.Entry(frame, textvariable=result, font=("Arial", 12), width=30).pack(pady=5)

root.mainloop()
