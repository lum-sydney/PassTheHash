import json
from datetime import datetime, timezone
from pathlib import Path
from argon2 import PasswordHasher
from hashing import hash_password

#loads users from json file, and loads it into a dictionary; give the file path of the json file as param
#There  is a dictionary being saved within a dictionary;
#Outer dict: Str and a dictionary; The user name, and values of another dictionary
#Inner Dict: describes user: username, hashed password, creation date/time
#How does Json file turn into Dictionary of dictionary?
    #Pythons json.loads() converts the text inside the JSON file by reading JSON syntax characters

#json reads first{ , then starts building dict
#Sees name as string key in outer dict
#Reads inner { , sees new nested object, so creates inner dictionary as value for name
#Populates inner dictionary
def load_users(path: Path) -> dict[str, dict[str, str]]:
    #If the path does not exist, the return an empty dictionary 
    if not path.exists():
        return {}
    #encoding="utf-8" handles every character in modern computing; keeps characters consistent across platforms and handles keys outside of ASCII
    return json.loads(path.read_text(encoding="utf-8"))

#is called last when a user is created
#I dont need anythin returned becuase this is just a savung function
#Params: Need a file path to save the user to, need a user to save
#When entering path: Path(pathName)
#Enter the nested dictionary that contains the users
def save_users(path: Path, users: dict[str, dict[str, str]]) -> None:
    #.parent: goes to the parent directory of our file [the folder the file is in]
    #.mkdir: makes a directory in that folder
    # Parents= True: creates parent folders along the way; paretn folders might not exist of the program is being run for the first time
    # exist_ok = True: "Tells Python not to raise a FileExistsError if the folder already exists." 
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(users, indent=2), encoding="utf-8")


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


def delete_user(username: str, storage_path: Path) -> bool:
    clean_username = username.strip()
    if not clean_username:
        raise ValueError("Username cannot be empty.")

    users = load_users(storage_path)
    if clean_username not in users:
        return False

    del users[clean_username]
    save_users(storage_path, users)
    return True


def clear_users(storage_path: Path, remove_file: bool = False) -> None:
    if remove_file:
        storage_path.unlink(missing_ok=True)
        return

    save_users(storage_path, {})