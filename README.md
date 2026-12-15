Python Password Manager

A simple console-based Password Manager developed using Python. It allows users to securely store, view, search, and delete account credentials using encryption.

Features

- Add website credentials.
- View saved accounts.
- Search accounts by website.
- Delete saved accounts.
- Encrypt passwords using Fernet encryption.
- Protect stored data using a master password.
- Save encrypted credentials locally.

Technologies Used

- Python
- Object-Oriented Programming
- File Handling
- JSON
- Exception Handling
- Cryptography Library
- PBKDF2HMAC
- Fernet Encryption

Project Structure

Python-Password-Manager/
│
├── password_manager.py
├── storage.py
├── main.py
├── README.md
└── .gitignore

Installation

Install Python 3 and the required library:

pip install cryptography

How to Run

Run the application using:

python main.py

Enter your master password to access the application.

Security

- Account data is encrypted before being saved.
- A master password is used to derive the encryption key.
- The application uses Fernet symmetric encryption.
- The encryption salt is stored alongside the encrypted data.

Important: This is an educational project, not a production-ready password manager. Use a strong master password and never upload your "passwords.json" file to GitHub.

Author

sreeshank jeggari
