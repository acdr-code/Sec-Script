import os
from core.errorHandler import SecsTypeError

def FileExists(path):
    if os.path.isfile(path):
        return True
    else:
        return False

def WholeFileRead(path):
    with open(path, "r", encoding="utf-8") as f:
        result =  f.read()
    return result

def LineFileRead(path):
    with open(path, "r", encoding="utf-8") as f:
        result = f.read()
    return result.splitlines()

def binaryRead(path):
    with open(path, "rb") as f:
        result = f.read()

    return result

def FileWrite(path, writeObj, mode):
    with open(path, mode, encoding="utf-8") as f:
        result = f.write(writeObj)
    return result

def binaryWrite(path, writeObj, mode):
    if isinstance(writeObj, str):
        writeObj = writeObj.encode("utf-8")
    elif not isinstance(writeObj, bytes):
        raise SecsTypeError("Binary write requires str or bytes")

    with open(path, mode) as f:
        f.write(writeObj)
