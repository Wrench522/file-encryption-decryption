import os


def encrypt_file():
    filename = input("Enter file path: ")

    if not os.path.isfile(filename):
        print("Error: File not found!")
        return

    try:
        key = int(input("Enter encryption key (1-25): "))

        if not 1 <= key <= 25:
            print("Key must be between 1 and 25.")
            return

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        encrypted = ""

        for char in content:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                encrypted += chr((ord(char) - base + key) % 26 + base)
            else:
                encrypted += char

        output = filename + ".encrypted"

        with open(output, "w", encoding="utf-8") as file:
            file.write(encrypted)

        print(f"Encryption successful! Saved to: {output}")

    except ValueError:
        print("Invalid key. Enter a number.")
    except OSError as error:
        print(f"File error: {error}")


def decrypt_file():
    filename = input("Enter encrypted file path: ")

    if not os.path.isfile(filename):
        print("Error: File not found!")
        return

    try:
        key = int(input("Enter decryption key (1-25): "))

        if not 1 <= key <= 25:
            print("Key must be between 1 and 25.")
            return

        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        decrypted = ""

        for char in content:
            if char.isalpha():
                base = ord('A') if char.isupper() else ord('a')
                decrypted += chr((ord(char) - base - key) % 26 + base)
            else:
                decrypted += char

        output = filename + ".decrypted"

        with open(output, "w", encoding="utf-8") as file:
            file.write(decrypted)

        print(f"Decryption successful! Saved to: {output}")

    except ValueError:
        print("Invalid key. Enter a number.")
    except OSError as error:
        print(f"File error: {error}")


def main():
    while True:
        print("\n===== FILE ENCRYPTION SYSTEM =====")
        print("1. Encrypt File")
        print("2. Decrypt File")
        print("3. Exit")

        choice = input("Select option: ")

        if choice == "1":
            encrypt_file()
        elif choice == "2":
            decrypt_file()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option!")


if __name__ == "__main__":
    main()
