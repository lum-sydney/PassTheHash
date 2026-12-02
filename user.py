import json
from datetime import datetime, timezone
from pathlib import Path
from argon2 import PasswordHasher
from hashing import hash_password

#Loads users from the json file provided in path, into a nested dictionary
def load_users(path: Path) -> dict[str, dict[str, str]]:
    #If the path does not exist, the return an empty dictionary 
    if not path.exists():
        return {}

    #loads the json file, reads it, and uses "utf-8" to handle almost every key (even outside of ASCII)
    return json.loads(path.read_text(encoding="utf-8"))

#Saves users to the json file from the user dict
def save_users(path: Path, users: dict[str, dict[str, str]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(users, indent=2), encoding="utf-8")

#creates new users and stores them in the json file
def create_user(username: str, password: str, storage_path: Path, hasher: PasswordHasher | None = None) -> dict[str, str]:
    #removes leading and trailing whitespace from user names
    clean_username = username.strip()

    #If the username is empty raise error
    if not clean_username:
        raise ValueError("Username cannot be empty.")

    #gets all users from json file as (nested)dictionary
    users = load_users(storage_path)

    # the user name entered already exists
    if clean_username in users:
        raise ValueError(f"User '{clean_username}' already exists.")

    #creates record that will become a new value in nest dictionary
    record = {
        "username": clean_username,
        "password_hash": hash_password(password, hasher=hasher),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

    #Enters new username into the dictionary, with the new record as the key
    users[clean_username] = record

    #saves the new updated dictionary to the json file
    save_users(storage_path, users)

    #returns the record of the new user
    return record

#deletes users from the json file
def delete_user(username: str, storage_path: Path) -> bool:

    #removes leading and trailing whitespace
    clean_username = username.strip()

    #raise error is user name is empty
    if not clean_username:
        raise ValueError("Username cannot be empty.")

    #loads the users from the json file into dictionary
    users = load_users(storage_path)

    #If the user does not exist in dictiary, return false
    if clean_username not in users:
        return False

    #Delete the user from the dictionary
    del users[clean_username]

    #Load the dictionary back in to the json file
    save_users(storage_path, users)

    #return true if the user was deleted
    return True

#removes all the users from the json file
def clear_users(storage_path: Path, remove_file: bool = False) -> None:

    #removes json file entirely
    if remove_file:
        storage_path.unlink(missing_ok=True)
        return
    
    #loads empty dictionary into json file
    save_users(storage_path, {})