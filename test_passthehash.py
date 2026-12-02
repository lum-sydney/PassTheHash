
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from password_strength import check_password_strength
from password_generator import generate_password
from hashing import hash_password, verify_password, generate_salt
from user import create_user, load_users, delete_user, clear_users


# Tests for password strength
class TestPasswordStrength(unittest.TestCase):

    def test_strong_password(self):
        self.assertEqual(check_password_strength("Testing1234!"), [])

    def test_weak_password(self):
        self.assertTrue(check_password_strength("abc"))

    def test_empty_password(self):
        self.assertEqual(len(check_password_strength("")), 5)

    def test_missing_uppercase(self):
        errors = check_password_strength("testing1234!")
        self.assertIn("Password must contain an uppercase letter.", errors)

    def test_missing_lowercase(self):
        errors = check_password_strength("TESTING1234!")
        self.assertIn("Password must contain a lowercase letter.", errors)

    def test_missing_number(self):
        errors = check_password_strength("TestingPassword!")
        self.assertIn("Password must contain a number.", errors)

    def test_missing_special_character(self):
        errors = check_password_strength("Testing12345")
        self.assertIn("Password must contain a special character.", errors)

    def test_short_password(self):
        errors = check_password_strength("Test123!")
        self.assertIn("Password must be at least 12 characters long.", errors)


# Tests for password generation
class TestPasswordGenerator(unittest.TestCase):

    def test_default_length(self):
        self.assertEqual(len(generate_password()), 16)

    def test_custom_length(self):
        self.assertEqual(len(generate_password(20)), 20)

    def test_generated_password_strength(self):
        for _ in range(20):
            self.assertEqual(check_password_strength(generate_password()), [])

    def test_random_passwords(self):
        self.assertNotEqual(generate_password(), generate_password())

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_password(8)


# Tests for hashing and verification
class TestHashing(unittest.TestCase):

    def test_password_is_hashed(self):
        password = "Testing1234!"
        self.assertNotEqual(hash_password(password), password)

    def test_correct_password(self):
        hashed = hash_password("Testing1234!")
        self.assertTrue(verify_password(hashed, "Testing1234!"))

    def test_incorrect_password(self):
        hashed = hash_password("Testing1234!")
        self.assertFalse(verify_password(hashed, "WrongPassword!"))

    def test_unique_hashes(self):
        password = "Testing1234!"
        self.assertNotEqual(hash_password(password), hash_password(password))

    def test_salt_length(self):
        self.assertEqual(len(generate_salt()), 16)

    def test_empty_password(self):
        with self.assertRaises(ValueError):
            hash_password("")


# Tests for user management
class TestUserManagement(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.storage_path = Path(self.temp_dir.name) / "users.json"

    def test_create_user(self):
        record = create_user("test_user", "Testing1234!", self.storage_path)
        self.assertEqual(record["username"], "test_user")
        self.assertIn("test_user", load_users(self.storage_path))

    def test_password_not_stored_as_plaintext(self):
        create_user("test_user", "Testing1234!", self.storage_path)
        self.assertNotIn("Testing1234!", self.storage_path.read_text())

    def test_duplicate_username(self):
        create_user("test_user", "Testing1234!", self.storage_path)
        with self.assertRaises(ValueError):
            create_user("test_user", "Testing1234!", self.storage_path)

    def test_empty_username(self):
        with self.assertRaises(ValueError):
            create_user("", "Testing1234!", self.storage_path)

    def test_delete_user(self):
        create_user("test_user", "Testing1234!", self.storage_path)
        self.assertTrue(delete_user("test_user", self.storage_path))
        self.assertNotIn("test_user", load_users(self.storage_path))

    def test_delete_nonexistent_user(self):
        self.assertFalse(delete_user("missing_user", self.storage_path))

    def test_clear_users(self):
        create_user("test_user", "Testing1234!", self.storage_path)
        clear_users(self.storage_path)
        self.assertEqual(load_users(self.storage_path), {})

    def test_missing_storage_file(self):
        self.assertEqual(load_users(self.storage_path), {})


if __name__ == "__main__":
    unittest.main()
