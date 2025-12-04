# Password Generator — Python 

# Overview

This project is a secure and customizable Password Generator built with Python.
It includes multiple modes such as CLI, GUI, Bulk Generation, and Save-to-File.

The generator uses Python’s secrets module — recommended for generating cryptographically secure passwords.

Perfect for:

Students

Python beginners

Cybersecurity learners

Developers building authentication systems

## 🚀 Features

# ⭐ 1. Command-Line Password Generator

Enter desired length

Press Enter for default (12)

Ensures uppercase, lowercase, digit, and special character

Extremely fast and secure

## Run:

python password_cli.py

# ⭐ 2. GUI Password Generator (Tkinter)

A clean, user-friendly graphical interface.

Enter password length

Click “Generate Password”

Displays password in output field

Error handling included

Default length = 12

Run:

python password_gui.py
# ⭐ 3. Multiple Password Generator

Generate multiple passwords at once.

Choose count

Set length

Prints all generated passwords

Run:

python password_multi.py

# ⭐ 4. Save Passwords to File

Automatically generates multiple passwords

Saves them in passwords.txt

Useful for bulk testing

Run:

python password_to_file.py

# 📂 Project Structure
Password_generator/
│
├── password_cli.py

├── password_gui.py

├── password_multi.py

├── password_to_file.py

└── README.md


# 🧠 How the Password is Generated

Each password includes:

✔ 1 Uppercase letter

✔ 1 Lowercase letter

✔ 1 Digit

✔ 1 Special character

✔ Random secure characters

✔ Cryptographically secure randomness using secrets

This ensures maximum security and meets most password policy standards.

# 🛠️ Requirements

Python 3.8 or higher

Tkinter (included by default on Windows)

Check Python version:

python --version

# 🔒 Security

This project uses:

import secrets


The secrets module is designed for security-sensitive applications.
It ensures unpredictable and high-entropy passwords suitable for:

Authentication systems

Encryption keys

API credentials

# 🎯 Future Enhancements (Optional)

Planned features:

🔘 Copy-to-clipboard button

👁 Show/Hide password toggle

🌙 Dark mode

🔐 Password strength meter

🌐 Web version (Flask/Django)

🧵 Multi-threaded generator

🛠 Convert project to EXE (Windows app)
