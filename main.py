import string
import secrets

def generate_password(length):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password

def password_generator():
    print("Password Generator")
    print("-----------------")
    while True:
        length = int(input("Enter password length (8-128): "))
        if 8 <= length <= 128:
            password = generate_password(length)
            print(f"Generated Password : {password}")
        else:
            print("Invalid length. Please enter a length between 8 and 128.")
        again = input("Generate another password? (yes/no): ")
        if again.lower() != "yes":
            break

def complex_password_generator():
    print("Complex Password Generator")
    print("--------------------------------")
    while True:
        length = int(input("Enter password length (8-128): "))
        if 8 <= length <= 128:
            password = generate_password(length)
            print(f"Generated Password : {password}")
            uppercase = any(char.isupper() for char in password)
            lowercase = any(char.islower() for char in password)
            digit = any(char.isdigit() for char in password)
            punctuation = any(char in string.punctuation for char in password)
            if uppercase and lowercase and digit and punctuation:
                print("Password is complex and secure.")
            else:
                print("Password is not complex and secure. Please consider generating another one.")
        else:
            print("Invalid length. Please enter a length between 8 and 128.")
        again = input("Generate another password? (yes/no): ")
        if again.lower() != "yes":
            break

def main():
    while True:
        print("Password Generator Menu")
        print("1. Simple Password Generator")
        print("2. Complex Password Generator")
        print("3. Quit")
        choice = input("Enter your choice (1/2/3): ")
        if choice == "1":
            password_generator()
        elif choice == "2":
            complex_password_generator()
        elif choice == "3":
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__ == "__main__":
    main()