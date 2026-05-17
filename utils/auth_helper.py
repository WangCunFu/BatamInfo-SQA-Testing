# utils/auth_helper.py
from werkzeug.security import generate_password_hash, check_password_hash


def hash_password(password_plaintext):
    return generate_password_hash(password_plaintext)


def verify_password(password_hash, password_plaintext):
    return check_password_hash(password_hash, password_plaintext)

