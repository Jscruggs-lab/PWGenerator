# Password Generator

A secure random password generator that creates strong passwords meeting specific security requirements.

## Features

- **Generates 14-character passwords** by default
- **Guarantees at least one uppercase letter** (A-Z)
- **Guarantees at least one number** (0-9)
- **Guarantees at least one special character** ($, #, %, &, !, @, *, ^, ?, ~)
- **Validates passwords** to ensure all requirements are met
- **Shuffles characters** to avoid predictable patterns

## Requirements

- Python 3.x

## Usage

### As a Command-Line Tool

Run the script directly to generate a single password:

```bash
python password_generator.py
```

Output:
```
==================================================
SECURE PASSWORD GENERATOR
==================================================

Generated Password: aB3$xKpQmN&L9v
Password Length: 14

Validation Results:
  ✓ Has Uppercase Letter: True
  ✓ Has Number: True
  ✓ Has Special Character: True
  ✓ Length is 14 characters: True

Password is Valid: True
==================================================
```

### As a Python Module

Import the functions into your own Python scripts:

```python
from password_generator import generate_secure_password, validate_password

# Generate a password
password = generate_secure_password()
print(f"New password: {password}")

# Validate a password
result = validate_password(password)
print(f"Is valid: {result['is_valid']}")
```

## Security Requirements

Each generated password includes:

| Requirement | Type | Example |
|------------|------|---------|
| Length | 14 characters | Exactly 14 |
| Uppercase | A-Z | At least 1 |
| Numbers | 0-9 | At least 1 |
| Special Chars | $#%&!@*^?~ | At least 1 |

## How It Works

1. **Ensures Requirements**: First adds one character of each required type (uppercase, digit, special character)
2. **Fills Remaining**: Adds random characters from all available types to reach 14 total
3. **Shuffles**: Randomly shuffles the password to avoid predictable patterns
4. **Validates**: Optionally validates the password meets all requirements

## Examples

```python
import password_generator

# Generate multiple secure passwords
for i in range(5):
    pwd = password_generator.generate_secure_password()
    print(f"Password {i+1}: {pwd}")
```

## Security Notes

- Uses Python's `random` module for password generation
- For production environments requiring cryptographic randomness, consider using `secrets` module instead
- Never store passwords in plain text
- Always transmit passwords over secure, encrypted connections
