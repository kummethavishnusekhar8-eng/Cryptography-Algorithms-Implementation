import hashlib


def sha256_hash(text):
    """
    Returns SHA-256 hash of a string.
    """
    return hashlib.sha256(text.encode()).hexdigest()


def verify_hash(text, hash_value):
    """
    Verifies whether the text matches the given SHA-256 hash.
    """
    return sha256_hash(text) == hash_value