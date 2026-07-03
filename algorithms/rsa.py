from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64
import os


PUBLIC_KEY_FILE = "keys/public.pem"
PRIVATE_KEY_FILE = "keys/private.pem"


def generate_keys():

    if not os.path.exists("keys"):
        os.makedirs("keys")

    key = RSA.generate(2048)

    private_key = key.export_key()

    public_key = key.publickey().export_key()

    with open(PRIVATE_KEY_FILE, "wb") as f:
        f.write(private_key)

    with open(PUBLIC_KEY_FILE, "wb") as f:
        f.write(public_key)

    print("RSA Key Pair Generated Successfully")


def load_public_key():
    with open(PUBLIC_KEY_FILE, "rb") as f:
        return RSA.import_key(f.read())


def load_private_key():
    with open(PRIVATE_KEY_FILE, "rb") as f:
        return RSA.import_key(f.read())


def encrypt(message):

    public_key = load_public_key()

    cipher = PKCS1_OAEP.new(public_key)

    encrypted = cipher.encrypt(message.encode())

    return base64.b64encode(encrypted).decode()


def decrypt(ciphertext):

    private_key = load_private_key()

    cipher = PKCS1_OAEP.new(private_key)

    encrypted = base64.b64decode(ciphertext)

    decrypted = cipher.decrypt(encrypted)

    return decrypted.decode()