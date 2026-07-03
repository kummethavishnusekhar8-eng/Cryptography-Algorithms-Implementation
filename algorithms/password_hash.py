import bcrypt


def hash_password(password):
    """
    Hash a password using bcrypt.
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode(), salt)
    return hashed


def verify_password(password, hashed_password):
    """
    Verify a password against a bcrypt hash.
    """
    return bcrypt.checkpw(password.encode(), hashed_password)