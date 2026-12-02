import getpass
from pathlib import Path
from hashing import needs_rehash, verify_password
from user import create_user, load_users, delete_user, clear_users
from password_strength import check_password_strength
from password_generator import generate_password


def prompt_create_user(store_path: Path) -> None:
    username = input("New username: ").strip()

    while True:
        choice = input("Generate a password? (yes/no): ").strip().lower()

        if choice == "yes":
            password = generate_password()
            print(f"Generated password: {password}")
            print("Make sure to save your password.")
        elif choice == "no":
            password = input("New password: ")
        else:
            print("Please enter yes or no.")
            continue

        errors = check_password_strength(password)

        if not errors:
            break

        print("Error: Password is too weak.")
        for error in errors:
            print(f"- {error}")

        print("Please try again.\n")

    try:
        record = create_user(
            username=username,
            password=password,
            storage_path=store_path,
        )
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    print(f"User '{record['username']}' created at {record['created_at']}.")
    print(f"Plain text password is: {password}")


def prompt_login(store_path: Path) -> None:
    username = input("Username: ").strip()
    password = input("Password: ")

    users = load_users(store_path)
    user = users.get(username)
    if user is None:
        print("Login failed: user not found.")
        return

    if verify_password(user["password_hash"], password):
        print(f"\nWelcome back, {username}!")
        if needs_rehash(user["password_hash"]):
            print("Note: stored hash uses older parameters and could be rehashed.")
    else:
        print("Login failed: invalid password.")

def prompt_delete_user(store_path: Path) -> None:
    username = input("Username to remove: ").strip()
    password = input("Password: ")


    users = load_users(store_path)
    user = users.get(username) 

    if user is None:
        print("Login failed: user not found.")
        return

    elif verify_password(user["password_hash"], password):
        try:
            removed = delete_user(username=username, storage_path=store_path)
            if removed:
                print(f"Removed user '{username}'.")
        except ValueError as exc:
            print(f"Error: {exc}")
            return    
    else:
        print("Deletion failed: invalid password.")

def prompt_clear_users(store_path: Path) -> None:
    confirm = input(f"Clear all users in '{store_path}'? (yes/no): ").strip().lower()
    if confirm != "yes":
        print("Cancelled.")
        return
    clear_users(store_path)
    print(f"Cleared all users in '{store_path}'.")

def run_interactive_cli(store_path: Path = Path("data/users.json")) -> None:
    print("\n \n weLc0m3 2 P455 Th3 H4$#! ")
    print("[Welcome to Pass the Hash!]\n")
    print("In Pass the Hash, you are able to create users which are saved across sessions." \
        "\nHowever in P.T.H your passwords are salted and hashed using award winning alogrithms and techniques!\n")
    while True:
        
        print("\n\n--- User Options Menu ---")
        print("1. Create a new user")
        print("2. Log in (verify password)")
        print("3. Delete a User")
        print("4. Clear ALL Users")
        print("5. Exit")
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            prompt_create_user(store_path)
        elif choice == "2":
            prompt_login(store_path)
        elif choice == "3":
            prompt_delete_user(store_path)
        elif choice == "4":
            prompt_clear_users(store_path)
        elif choice == "5":
            print("Bye-Bye, Hasher!")
            break
        else:
            print("Uh-oh, Invalid choice. Please enter number a 1 to 5.")

if __name__ == "__main__":
    run_interactive_cli()