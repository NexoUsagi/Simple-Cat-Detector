from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

_ph = PasswordHasher()

def hash_password(pw: str):
    return _ph.hash(pw)

def verify_password(pw: str, hashed: str):
    try:
        return _ph.verify(hashed, pw)

    except VerifyMismatchError:
        return False