import random
import string

def generate_password(length, use_digits=True, use_symbols=True):
    characters = string.ascii_letters
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = []
    password.append(random.choice(string.ascii_lowercase))
    password.append(random.choice(string.ascii_uppercase))
    if use_digits:
        password.append(random.choice(string.digits))
    if use_symbols:
        password.append(random.choice(string.punctuation))

    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)
    return ''.join(password)

length = int(input("Enter password length: "))
if length < 4:
    print("Password length should be at least 4 for better security.")
else:
    digits_choice = input("Include digits? (y/n): ").strip().lower() == 'y'
    symbols_choice = input("Include symbols? (y/n): ").strip().lower() == 'y'
    pwd = generate_password(length, digits_choice, symbols_choice)
    print(f"\nGenerated Password: {pwd}")
