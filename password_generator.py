import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("🔐 Password Generator")
    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Please enter a valid integer.")
        return

    if length < 6:
        print("Password length must be at least 6 characters.")
        return

    password = generate_password(length)
    print("\nYour generated password:")
    print(password)

if __name__ == "__main__":
    main()
