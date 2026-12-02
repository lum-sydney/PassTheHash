# PassTheHash
CSI 3480 - Final Project

## Overview
PassTheHash is a Python command-line application designed to demonstrate password security, hashing, salting, and user authentication. The application allows users to create accounts, log in, and manage accounts without storing passwords in plain text.

## Features
- User registration and authentication
- Password hashing using Argon2
- Random salt generation
- Password strength validation
- Detailed feedback for weak passwords
- Secure random password generation
- User account deletion
- Persistent user storage using JSON
- Interactive and demonstration CLI
- Automated unit testing

## Installation and Setup
Make sure Python 3.10 or newer is installed.
Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the main application:

```bash
python cli.py
```

To run the demonstration version:

```bash
python demo_cli.py
```

The main CLI hides manually entered passwords, while the demo CLI displays them for educational purposes. Only use test credentials when running the demo version.

## Docker Installation

Using Terminal, navigate to the PassTheHash folder.
It should show as:

<yourcomputername> passthehash %

To see if you have a docker image already created:

```bash
docker ps -a
```

If no image is created, build the passthehash docker image:

```bash
docker build -t passthehash .
```

To run the unit tests inside the container
Confirm that argon2-cffi and all modules work inside the built image:

```bash
docker run --rm passthehash python -m unittest test_passthehash.py
```

To launch the interactive container:
Remove any old stopped container with the same name if needed, then start passthehash interactively without --rm so it remains visible in docker ps -a:

```bash
docker rm -f passthehash 2>/dev/null || true
docker run -it --name passthehash passthehash
```

## Password Requirements

When creating an account, passwords must contain:

- At least 12 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one number
- At least one special character

If a password does not meet these requirements, the application provides feedback explaining which requirements are missing and prompts the user to try again.

Users can also choose to generate a random 16-character password. The password generator uses Python's secrets module and ensures that generated passwords meet all password requirements.

## Password Hashing and Storage

Passwords are hashed using Argon2 before being stored. Random salts help ensure that identical passwords produce different hashes.

User information is stored locally in data/users.json. Each user record contains a username, a password hash, and an account creation timestamp.

During login, the entered password is verified against the stored hash. Plain text passwords are not saved in the user storage file.

## Testing

The project includes 27 automated unit tests written using Python's built-in unittest module.

| Test Category | Number of Tests |
| --- | --- |
| Password strength validation | 8 |
| Password generation | 5 |
| Hashing and verification | 6 |
| User management | 8 |
| Total | 27 |

To run the test suite:

```bash
python -m unittest test_passthehash -v
```

The user management tests use temporary storage to avoid modifying existing user data.

All 27 tests passed during local testing. Manual testing was also performed to verify password validation, password generation, registration, and login in both CLI versions.

## Project Structure

| File | Description |
| --- | --- |
| cli.py | Main command-line interface |
| demo_cli.py | Demonstration command-line interface |
| hashing.py | Password hashing, salting, and verification |
| user.py | User account management and storage |
| password_strength.py | Password validation and feedback |
| password_generator.py | Secure random password generation |
| test_passthehash.py | Automated unit tests |
| requirements.txt | Required Python dependencies |
| Dockerfile | Docker environment configuration |
| README.md | Project documentation |

## Security Considerations

- Passwords are hashed before being stored.
- Random salts are used during password hashing.
- Generated passwords use cryptographically secure randomness.
- Generated passwords are displayed in the terminal so users can save them.
- The demo CLI is intended for educational use only.
- Password strength requirements provide basic validation but do not guarantee protection against all password attacks.

This project is intended for educational purposes and is not designed for production use.

