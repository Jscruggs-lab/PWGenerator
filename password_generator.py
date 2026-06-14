import random
import string

def generate_secure_password(length=14):
    """
    Generate a random secure password with the following requirements:
    - Exactly 14 characters long
    - At least one capital letter
    - At least one number
    - At least one special character ($, #, %, &, etc.)
    
    Args:
        length (int): The desired password length (default: 14)
    
    Returns:
        str: A randomly generated secure password
    """
    
    # Define character sets
    uppercase_letters = string.ascii_uppercase
    lowercase_letters = string.ascii_lowercase
    digits = string.digits
    special_characters = "$#%&!@*^?~"
    
    # Ensure minimum requirements are met
    password_chars = [
        random.choice(uppercase_letters),      # At least one uppercase
        random.choice(digits),                  # At least one digit
        random.choice(special_characters)       # At least one special character
    ]
    
    # Fill the remaining characters with a mix of all character types
    all_characters = uppercase_letters + lowercase_letters + digits + special_characters
    
    # Add remaining characters to reach the desired length
    for _ in range(length - len(password_chars)):
        password_chars.append(random.choice(all_characters))
    
    # Shuffle the password to avoid predictable patterns
    random.shuffle(password_chars)
    
    # Join into a string
    password = ''.join(password_chars)
    
    return password


def validate_password(password):
    """
    Validate that a password meets all security requirements.
    
    Args:
        password (str): The password to validate
    
    Returns:
        dict: A dictionary with validation results
    """
    has_uppercase = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in "$#%&!@*^?~" for c in password)
    has_length = len(password) == 14
    
    return {
        'has_uppercase': has_uppercase,
        'has_digit': has_digit,
        'has_special': has_special,
        'has_length': has_length,
        'is_valid': all([has_uppercase, has_digit, has_special, has_length])
    }


if __name__ == "__main__":
    # Generate and display a secure password
    password = generate_secure_password()
    validation = validate_password(password)
    
    print("=" * 50)
    print("SECURE PASSWORD GENERATOR")
    print("=" * 50)
    print(f"\nGenerated Password: {password}")
    print(f"Password Length: {len(password)}")
    print("\nValidation Results:")
    print(f"  ✓ Has Uppercase Letter: {validation['has_uppercase']}")
    print(f"  ✓ Has Number: {validation['has_digit']}")
    print(f"  ✓ Has Special Character: {validation['has_special']}")
    print(f"  ✓ Length is 14 characters: {validation['has_length']}")
    print(f"\nPassword is Valid: {validation['is_valid']}")
    print("=" * 50)
