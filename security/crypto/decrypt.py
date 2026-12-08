from core.errorHandler import SecsArgumentError, SecsRuntimeError, SecsTypeError
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

from security.crypto.encrypt import derive_key

MAGIC = b"SCSE"
VERSION = 1

MODE_RAW_KEY = 0
MODE_PASSWORD = 1

HEADER_SIZE = 6
SALT_SIZE = 16
NONCE_SIZE = 12
TAG_SIZE = 16

def decrypt(encrypted_data, password, line):
    """
    Decrypt an encypted file by getting password/key and encrypted data, works with AESGCM algorithm
    """

    if not isinstance(encrypted_data, bytes):
        raise SecsTypeError(
            "Encrypted data should be in bytes format",
            line=line
        )

    if not isinstance(password, (str, bytes)):
        raise SecsTypeError(
            "Password or key should be in bytes or string format",
            line=line
        )

    if len(encrypted_data) < HEADER_SIZE + NONCE_SIZE + TAG_SIZE:
        raise SecsArgumentError(
            "Invalid encrypted data",
            line=line
        )

    header = encrypted_data[:HEADER_SIZE]

    magic = header[:4]
    version = header[4]
    mode = header[5]

    if mode == MODE_PASSWORD:
        min_size = HEADER_SIZE + SALT_SIZE + NONCE_SIZE + TAG_SIZE
    elif mode == MODE_RAW_KEY:
        min_size = HEADER_SIZE + NONCE_SIZE + TAG_SIZE
    else:
        raise SecsArgumentError(
            "Unknown encryption mode",
            line=line
        )

    if len(encrypted_data) < min_size:
        raise SecsArgumentError(
            "Invalid encrypted data",
            line=line
        )

    if magic != MAGIC:
        raise SecsArgumentError(
            "Invalid encryption format",
            line=line
        )

    if version != VERSION:
        raise SecsArgumentError(
            "Unsupported encryption format version",
            line=line
        )

    if mode == MODE_PASSWORD:
        if not isinstance(password, str):
            raise SecsTypeError(
                "This encrypted data requires a string password",
                line=line
            )

        salt_start = HEADER_SIZE
        salt_end = salt_start + SALT_SIZE

        salt = encrypted_data[salt_start:salt_end]

        nonce_start = salt_end
        nonce_end = nonce_start + NONCE_SIZE

        nonce = encrypted_data[nonce_start:nonce_end]
        ciphertext = encrypted_data[nonce_end:]

        key = derive_key(password, salt)

        aad = header + salt

    elif mode == MODE_RAW_KEY:
        if not isinstance(password, bytes):
            raise SecsTypeError(
                "This encrypted data requires a binary key",
                line=line
            )

        if len(password) != 32:
            raise SecsArgumentError(
                "AES-256 key must be exactly 32 bytes",
                line=line
            )

        nonce_start = HEADER_SIZE
        nonce_end = nonce_start + NONCE_SIZE

        nonce = encrypted_data[nonce_start:nonce_end]
        ciphertext = encrypted_data[nonce_end:]

        key = password
        aad = header

    else:
        raise SecsArgumentError(
            "Unknown encryption mode",
            line=line
        )

    try:
        cipher = AESGCM(key)

        return cipher.decrypt(
            nonce,
            ciphertext,
            aad
        )

    except InvalidTag:
        raise SecsRuntimeError(
            "Decryption failed: invalid password, key or encrypted data",
            line=line
        )