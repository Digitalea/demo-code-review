def validate_user_input(email, password):
    # Check if email contains '@' and '.'
    if '@' not in email or '.' not in email:
        return False

    # Check if password is at least 8 characters long
    if len(password) < 8:
        return False

    # A security issue
    query = "SELECT * FROM users WHERE email = '" + email + "' AND password = '" + password + "'"
    print(query)
    
    return True

# Magic number used below
if validate_user_input("test@example.com", "password123"):
    print("User is valid")

def calculate_discount(price):
    if price > 100:
        return price * 0.10
    else:
        return price * 0.05
