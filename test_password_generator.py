import unittest
from password_generator import generate_secure_password, validate_password


class TestPasswordGenerator(unittest.TestCase):
    """Test cases for the password generator"""
    
    def test_password_length(self):
        """Test that generated password is exactly 14 characters"""
        password = generate_secure_password()
        self.assertEqual(len(password), 14)
    
    def test_has_uppercase(self):
        """Test that password contains at least one uppercase letter"""
        password = generate_secure_password()
        self.assertTrue(any(c.isupper() for c in password))
    
    def test_has_digit(self):
        """Test that password contains at least one digit"""
        password = generate_secure_password()
        self.assertTrue(any(c.isdigit() for c in password))
    
    def test_has_special_character(self):
        """Test that password contains at least one special character"""
        password = generate_secure_password()
        special_chars = "$#%&!@*^?~"
        self.assertTrue(any(c in special_chars for c in password))
    
    def test_multiple_generations_are_different(self):
        """Test that multiple generated passwords are different"""
        passwords = [generate_secure_password() for _ in range(10)]
        # Check that at least most passwords are unique (allowing for rare collisions)
        self.assertGreater(len(set(passwords)), 8)
    
    def test_validate_valid_password(self):
        """Test that validation correctly identifies a valid password"""
        password = generate_secure_password()
        validation = validate_password(password)
        self.assertTrue(validation['is_valid'])
    
    def test_validate_invalid_no_uppercase(self):
        """Test validation fails for password without uppercase"""
        password = "abc1#defghij"
        validation = validate_password(password)
        self.assertFalse(validation['has_uppercase'])
        self.assertFalse(validation['is_valid'])
    
    def test_validate_invalid_no_digit(self):
        """Test validation fails for password without digit"""
        password = "AbcD#efghijkl"
        validation = validate_password(password)
        self.assertFalse(validation['has_digit'])
        self.assertFalse(validation['is_valid'])
    
    def test_validate_invalid_no_special(self):
        """Test validation fails for password without special character"""
        password = "AbcD1efghijkl"
        validation = validate_password(password)
        self.assertFalse(validation['has_special'])
        self.assertFalse(validation['is_valid'])
    
    def test_validate_invalid_length(self):
        """Test validation fails for password with incorrect length"""
        password = "AbcD1#efghijk"  # 13 characters
        validation = validate_password(password)
        self.assertFalse(validation['has_length'])
        self.assertFalse(validation['is_valid'])
    
    def test_validate_all_requirements(self):
        """Test that a valid password passes all validation checks"""
        password = generate_secure_password()
        validation = validate_password(password)
        
        self.assertTrue(validation['has_uppercase'])
        self.assertTrue(validation['has_digit'])
        self.assertTrue(validation['has_special'])
        self.assertTrue(validation['has_length'])
        self.assertTrue(validation['is_valid'])


if __name__ == '__main__':
    unittest.main()
