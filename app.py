from algorithms.aes import generate_key, encrypt, decrypt
from algorithms.rsa import generate_keys, encrypt as rsa_encrypt, decrypt as rsa_decrypt
from algorithms.hashing import sha256_hash
from algorithms.password_hash import hash_password, verify_password

import os

if not os.path.exists("keys/private.pem"):
    generate_keys()


def aes_menu():
    print("\n===== AES Encryption =====")

    key = generate_key()

    message = input("Enter Message: ")

    encrypted = encrypt(message, key)

    print("\nEncrypted Message:\n")
    print(encrypted)

    decrypted = decrypt(encrypted, key)

    print("\nDecrypted Message:\n")
    print(decrypted)


def rsa_menu():
    print("\n===== RSA Encryption =====")

    message = input("Enter Message: ")

    encrypted = rsa_encrypt(message)

    print("\nEncrypted Message:\n")
    print(encrypted)

    decrypted = rsa_decrypt(encrypted)

    print("\nDecrypted Message:\n")
    print(decrypted)


def sha_menu():
    print("\n===== SHA-256 Hash =====")

    message = input("Enter Message: ")

    hash_value = sha256_hash(message)

    print("\nSHA-256 Hash:\n")
    print(hash_value)


def password_menu():
    print("\n===== Password Hashing =====")

    password = input("Enter Password: ")

    hashed = hash_password(password)

    print("\nHashed Password:\n")
    print(hashed.decode())

    if verify_password(password, hashed):
        print("\n✅ Password Verified")
    else:
        print("\n❌ Verification Failed")


while True:

    print("\n====================================")
    print("     CRYPTOGRAPHY TOOLKIT")
    print("====================================")
    print("1. AES Encryption")
    print("2. RSA Encryption")
    print("3. SHA-256 Hash")
    print("4. Password Hash (Bcrypt)")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        aes_menu()

    elif choice == "2":
        rsa_menu()

    elif choice == "3":
        sha_menu()

    elif choice == "4":
        password_menu()

    elif choice == "5":
        print("\nThank you for using Cryptography Toolkit!")
        break

    else:
        print("\nInvalid Choice!")