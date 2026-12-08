import string
import secrets
from cryptography.fernet import Fernet
from core.errorHandler import SecsTypeError, SecsArgumentError


def charRandom(charAmount, line):
    """Gets character amount from user ,gives safe random characters"""

    if not isinstance(charAmount, int):
        raise SecsTypeError("Character amount should be in int", line=line)

    if charAmount <= 0:
        raise SecsArgumentError("Character amount should greater than 0", line=line)

    alph = string.ascii_letters + string.digits + string.punctuation

    result = ''.join(secrets.choice(alph) for _ in range(charAmount))

    return result

def rangeRandom(mini, maxi, line):
    """Gives random number in range that user gives, the random number CAN be mini or maxi too"""
    if not isinstance(mini, int):
        raise SecsTypeError("Minimum numbers should be in int", line=line)

    if not isinstance(maxi, int):
        raise SecsTypeError("Maximum numbers should be in int", line=line)

    if mini > maxi:
        raise SecsArgumentError("The first number should be minimum and the second should be maximum", line=line)

    result = mini + secrets.randbelow(maxi - mini + 1)

    return result

def bitRandom(bitAmount, line):
    """Gives random x amount of bits, x -> bit amount given by user"""
    # if user input is 256, it's actually generating a key for encrypt/decrypt function!
    if not isinstance(bitAmount, int): 
        raise SecsTypeError("Bit amount should be in int", line=line)

    if bitAmount <= 0:
        raise SecsArgumentError("Bit amount should greater than 0", line=line)

    result = secrets.randbits(bitAmount)

    return result

def byteTokenRandom(byteAmount, line):
    """Gives random x amount of bytes, x -> byte amount given by user"""
    # if user input is 32, it's actually generating a key for encrypt/decrypt function!
    if byteAmount is None:
        result = secrets.token_bytes(16)

        return result

    if not isinstance(byteAmount, int):
        raise SecsTypeError("Byte amount should be in int", line=line)

    if byteAmount <= 0:
        raise SecsArgumentError("Byte amount should greater than 0", line=line)

    result = secrets.token_bytes(byteAmount)

    return result

def urlsafeTokenRandom(byteAmount, line):
    """Gives random x amount of bytes in url-safe token, x -> byte amount given by user"""
    if byteAmount is None:
        result = secrets.token_urlsafe(16)

        return result

    if not isinstance(byteAmount, int):
        raise SecsTypeError("Byte amount should be in int", line=line)

    if byteAmount <= 0:
        raise SecsArgumentError("Byte amount should greater than 0", line=line)

    result = secrets.token_urlsafe(byteAmount)

    return result

def fernetkeyGenerator():
    """Generates random fernet key"""
    return Fernet.generate_key()