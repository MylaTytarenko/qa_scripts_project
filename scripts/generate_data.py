import random
import string

def generate_password(length=8):
    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*"
    all_chars = letters + digits + symbols
    return ''.join(random.choice(all_chars) for _ in range(length))

if __name__ == "__main__":
    for _ in range(5):
        print(generate_password(12))
