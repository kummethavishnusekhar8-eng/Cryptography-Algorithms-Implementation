from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

BLOCK_SIZE = 16


def pad(data):
    padding = BLOCK_SIZE - len(data) % BLOCK_SIZE
    return data + chr(padding) * padding


def unpad(data):
    padding = ord(data[-1])
    return data[:-padding]


def generate_key():
    return get_random_bytes(32)   # AES-256


def encrypt(message, key):
    cipher = AES.new(key, AES.MODE_CBC)

    plaintext = pad(message)

    ciphertext = cipher.encrypt(plaintext.encode())

    encrypted = base64.b64encode(cipher.iv + ciphertext).decode()

    return encrypted


def decrypt(ciphertext, key):

    raw = base64.b64decode(ciphertext)

    iv = raw[:16]

    encrypted = raw[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)

    decrypted = cipher.decrypt(encrypted).decode()

    return unpad(decrypted)