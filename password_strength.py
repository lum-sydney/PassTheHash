import string
def check_password_strength(password: str) -> list[str]:
    errors = []
    if len(password) < 12:
        errors.append("Password must be at least 12 characters long.")
    if not any(char.isupper() for char in password):
        errors.append("Password must contain an uppercase letter.")
    if not any(char.islower() for char in password):
        errors.append("Password must contain a lowercase letter.")
    if not any(char.isdigit() for char in password):
        errors.append("Password must contain a number.")
    if not any(char in string.punctuation for char in password):
        errors.append("Password must contain a special character.")
    return errors