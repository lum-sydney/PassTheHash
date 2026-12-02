import secrets
import string
from password_strength import check_password_strength
def generate_password(length: int = 16) -> str:
    if length < 12:
        raise ValueError("Password length must be at least 12.")
    characters = string.ascii_letters + string.digits + string.punctuation
    while True:
        password = "".join(
            secrets.choice(characters) for _ in range(length)
        )
        if not check_password_strength(password):
            return password