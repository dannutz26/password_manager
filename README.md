# 🔐 Password Manager CLI

## Overview
This project is a **secure command-line password manager** written in Python, designed as a personal learning project during my Computer Science studies at **UBB Cluj**.  

It demonstrates:

- **Secure data storage** using **Fernet encryption** from the `cryptography` library  
- **User authentication and role-based access** (normal users vs admin)  
- **Password validation and strength assessment** following real-world security standards  
- Modular architecture for maintainability and scalability  

This project showcases my ability to write **clean, professional Python code** with security and software engineering best practices in mind.

---

## Features

### User Management
- Signup with password confirmation  
- Login with validation against stored encrypted credentials  
- Admin mode for full access to all accounts  

### Account Management
- Add, search, and delete user accounts  
- Accounts are **per-user**; admin can access all  
- Secure storage: passwords and account data are **encrypted in JSON**  

### Security
- Password validation:
  - Minimum 8 characters
  - At least one uppercase, lowercase, digit, and special character
- Password strength estimation using **entropy-based calculation**
- Ready for future improvements: dictionary checks, sequential patterns, and enhanced security rules  

### CLI & Usability
- Interactive command-line interface with a **help menu**  
- Supports both normal and admin operations  
- Simple and intuitive queries for all operations

---

## Usage

- Run app in console mode
: `python main.py`

- Run app in admin mode
: `python main.py --admin`

- Create a new user
: `python main.py --signup`

- Check password strength
: `python main.py --check`

---

## Modular Architecture

This project follows a **modular structure**, separating concerns for better readability, maintainability, and scalability:

- **Domain** – Core entities of the application  
  - `account.py` – Defines the Account entity  
  - `user.py` – Defines the User entity  
  - `custom_except.py` – Custom exception handling  

- **Repo** – Handles data persistence  
  - `repo_accounts.py` – Manages account storage and retrieval  
  - `repo_user.py` – Manages user storage and retrieval  

- **Service** – Business logic and validation  
  - `service.py` – Coordinates operations between domain and repo layers  
  - `validator.py` – Validates accounts, users, and password rules  

- **UI** – Console interface  
  - `console.py` – Handles all command-line interactions  

- **Security** – Encryption and authentication  
  - `crypto.py` – Handles encryption and decryption of sensitive data  
  - `security.py` – Manages login, account access, and authorization  

- **app.py / main.py** – Entry points to run the application

- `accounts.json` – Stores encrypted account information  
- `users.json` – Stores encrypted user credentials  
- `key.key` – Stores the encryption key used for secure data  

This structure ensures that each layer has a **single responsibility**, making the code easier to maintain, test, and extend for future features such as GUI or web interfaces.

---

### Author

Pop Dan - Computer Science Student @ UBB Cluj
: 📧 dan.pop.2006@hotmail.com