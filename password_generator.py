import random
import string

def generate_password(length=12, use_digits=True, use_symbols=True):
    """Generate a random secure password."""
    chars = string.ascii_letters
    if use_digits:
        chars += string.digits
    if use_symbols:
        chars += string.punctuation

    return ''.join(random.choice(chars) for _ in range(length))

if __name__ == "__main__":
    print("🔐 Python Password Generator")
    length = int(input("Enter password length: "))
    include_digits = input("Include digits? (y/n): ").lower() == 'y'
    include_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    password = generate_password(length, include_digits, include_symbols)
    print(f"\nYour secure password: {password}")
