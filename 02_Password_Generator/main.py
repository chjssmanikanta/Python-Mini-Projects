import random
import string


def generate_password(length):
    characters = ""

    print("\nSelect Password Requirements:")
    print("1. Uppercase Letters")
    print("2. Lowercase Letters")
    print("3. Numbers")
    print("4. Special Characters")

    choices = input("Enter choices (example: 1234): ")

    if "1" in choices:
        characters += string.ascii_uppercase

    if "2" in choices:
        characters += string.ascii_lowercase

    if "3" in choices:
        characters += string.digits

    if "4" in choices:
        characters += string.punctuation

    if not characters:
        print("Please select at least one option!")
        return

    password = ""

    for i in range(length):
        password += random.choice(characters)

    print("\nGenerated Password:", password)


def main():
    print("===== PASSWORD GENERATOR =====")

    while True:
        try:
            length = int(input("\nEnter password length: "))

            if length < 1:
                print("Password length must be greater than zero!")
                continue

            if length > 128:
                print("Password length cannot exceed 128!")
                continue

            generate_password(length)

            again = input("\nGenerate another password? (yes/no): ")

            if again.lower() != "yes":
                print("Thank you for using Password Generator!")
                break

        except ValueError:
            print("Please enter a valid number!")


if __name__ == "__main__":
    main()