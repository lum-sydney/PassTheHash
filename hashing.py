import secrets
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError

#default byte length for salt
MIN_SALT_BYTES = 16

#PasswordHasher.hash() already generates its own salt when we dont generate_salt, we can use our function for custom salt
_default_hasher = PasswordHasher() 

#Generates a salt of custom length in bytes, default is 16 bytes
def generate_salt(length: int = MIN_SALT_BYTES) -> bytes:
    if length < MIN_SALT_BYTES:
        raise ValueError(f"Salt length must be at least {MIN_SALT_BYTES} bytes.")

    #Asks the OS for random 'length' number of bytes
    return secrets.token_bytes(length)

#hashes the entered password 
def hash_password(password: str, salt: bytes | None = None, hasher: PasswordHasher | None = None) -> str:
    #raise error when password is empty
    if not password:
        raise ValueError("Password cannot be empty.")

    ph = hasher or _default_hasher

    #checks length of salt first, then hashes password
    if salt is not None:
        if len(salt) < MIN_SALT_BYTES:
            raise ValueError(f"Salt length must be at least {MIN_SALT_BYTES} bytes.")
        return ph.hash(password, salt=salt)
    return ph.hash(password)

#Checks if the candidate passwords matches the stored hashed password
def verify_password(stored_hash: str, candidate_password: str, hasher: PasswordHasher | None = None) -> bool:

    #if string is empty return false before running a password check
    if not stored_hash or not candidate_password:
        return False

    #compares stored Hashed password with the entered password
    ph = hasher or _default_hasher
    try:
        return ph.verify(stored_hash, candidate_password)
    except (VerifyMismatchError, InvalidHashError):
        return False

# Checks Whether hash was created using the instance's parameters.
def needs_rehash(stored_hash: str, hasher: PasswordHasher | None = None) -> bool:
    ph = hasher or _default_hasher
    return ph.check_needs_rehash(stored_hash)



