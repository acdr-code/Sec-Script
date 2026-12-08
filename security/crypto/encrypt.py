from core.errorHandler import SecsArgumentError, SecsTypeError
from argon2.low_level import hash_secret_raw, Type
from os import urandom
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

MAGIC = b"SCSE"
VERSION = 1

MODE_RAW_KEY = 0
MODE_PASSWORD = 1

def derive_key(password, salt):
    """Make key out of password string"""

    return hash_secret_raw(
        secret=password.encode("utf-8"),
        salt=salt,
        time_cost=3,
        memory_cost=65536,
        parallelism=4,
        hash_len=32,
        type=Type.ID
    )

def encrypt(data, password, line):
    """Encrypt data based on given password/key with AESGCM algorithm"""
    if not isinstance(data, (str, bytes)):
        raise SecsTypeError(
            "Data to encrypt should be in bytes or string format",
            line=line
        )

    if not isinstance(password, (bytes, str)):
        raise SecsTypeError(
            "Password or key should be in bytes or string format",
            line=line
        )

    if isinstance(password, str):
        salt = urandom(16)
        key = derive_key(password, salt)

    else:
        salt = None
        key = password

    if isinstance(password, str):
        mode = MODE_PASSWORD
    else:
        mode = MODE_RAW_KEY

    header = MAGIC + bytes([VERSION, mode])

    if isinstance(data, str):
        data = data.encode("utf-8")

    if len(key) != 32:
        raise SecsArgumentError(
            "AES-256 key must be exactly 32 bytes",
            line=line
        )

    nonce = urandom(12)

    cipher = AESGCM(key)

    if mode == MODE_PASSWORD:
        aad = header + salt
    else:
        aad = header

    encrypted = cipher.encrypt(
        nonce,
        data,
        aad
    )

    if mode == MODE_PASSWORD:
        return header + salt + nonce + encrypted

    return header + nonce + encrypted