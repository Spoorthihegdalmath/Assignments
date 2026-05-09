# Date: 07-02-2026
# Assignment Name: Strong Password Authentication

import re

def is_strong_password(password):
    """
    Checks if a password meets strong requirements.
    Criteria:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character
    """
    # Step 1: Check length
    if len(password) < 8:
        return False, "Password is too short. Must be at least 8 characters."
    
    # Step 2: Check for uppercase
    if not re.search(r'[A-Z]', password):
        return False, "Password must contain at least one uppercase letter."
        
    # Step 3: Check for lowercase
    if not re.search(r'[a-z]', password):
        return False, "Password must contain at least one lowercase letter."
        
    # Step 4: Check for digits
    if not re.search(r'\d', password):
        return False, "Password must contain at least one number."
        
    # Step 5: Check for special characters
    if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        return False, "Password must contain at least one special character."
        
    return True, "Password is strong and secure!"

# Step 6: Test the function
if __name__ == "__main__":
    print("--- Strong Password Authentication System ---")
    test_passwords = ["weak", "NoNumbersHere!", "lowercaseonly123@", "Valid123!Password"]
    
    for pwd in test_passwords:
        is_strong, msg = is_strong_password(pwd)
        status = "Passed" if is_strong else "Failed"
        print(f"[{status}] Password '{pwd}': {msg}")
