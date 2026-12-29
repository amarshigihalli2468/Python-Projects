import secrets
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

if length < 8:
    print("Password length must be at least 8 characters.")

else:
    characters = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    password = ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )

    print("\nGenerated Password:", password)
    print("Password Length:", length)