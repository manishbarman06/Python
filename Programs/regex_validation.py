"""
Validate Username, Email, Password and Mobile Number
"""
import re

# Username Validation
def validate_username(username):
    # 3 to 20 characters: letters, numbers, and underscores only
    pattern = r"^[a-zA-Z0-9_]{3,20}$"
    return bool(re.match(pattern, username))

# Password Validation
def validate_password(password):
    # At least 8 chars, 1 uppercase, 1 lowercase, 1 digit, 1 special character
    pattern = (
        r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
    )
    return bool(re.match(pattern, password))

# Email Validation
def validate_email(email):
    # Standard email format (e.g., user@example.com)
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(pattern, email))

# Mobile Number Validation 
def validate_mobile(mobile_no):
    # Indian mobile number: optional +91 or 0, followed by 10 digits starting with 6-9
    pattern = r"^(?:\+91[\-\s]?|0)?[6-9]\d{9}$"
    return bool(re.fullmatch(pattern, mobile_no))

if __name__ == "__main__":
    print("Username valid:", validate_username("rahul_99"))  # True
    print("Password valid:", validate_password("Pass@1234"))  # True
    print("Email valid:", validate_email("rahul@example.com"))  # True
    print("Mobile valid:", validate_mobile("+91 9876543210"))  # True
