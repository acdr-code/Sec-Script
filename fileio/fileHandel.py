import os
from core.errorHandler import SecsTypeError

def FileExists(path):
    """Checks if file exists for reading"""

    if os.path.isfile(path):
        return True
    else:
        return False

def WholeFileRead(path):
    """Read whole file in utf-8"""
    with open(path, "r", encoding="utf-8") as f:
        result =  f.read()
    return result

def LineFileRead(path):
    """Read whole file in utf-8 but returns line"""
    with open(path, "r", encoding="utf-8") as f:
        result = f.read()
    return result.splitlines()

def binaryRead(path):
    """Read whole file in binary"""
    with open(path, "rb") as f:
        result = f.read()

    return result

def FileWrite(path, writeObj, mode):
    """Writes a file"""
    with open(path, mode, encoding="utf-8") as f:
        result = f.write(writeObj)
    return result

def binaryWrite(path, writeObj, mode):
    """Writes a file in binary"""
    if isinstance(writeObj, str):
        writeObj = writeObj.encode("utf-8")
    elif not isinstance(writeObj, bytes):
        raise SecsTypeError("Binary write requires str or bytes")

    with open(path, mode) as f:
        f.write(writeObj)
