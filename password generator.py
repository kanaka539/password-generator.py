import random
import string

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length should be at least 4")

    # Ensure at least one character from each category
    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits),
        random.choice("!@#$%^&*()-_=+")
    ]

    # Fill the remaining length with random characters
    all_characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()-_=+"
    )

    password += random.choices(all_characters, k=length - 4)

    # Shuffle the password characters
    random.shuffle(password)

    return ''.join(password)

# Example usage
password = generate_password(12)
print("generated:",password)