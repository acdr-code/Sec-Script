import hashlib, base64, urllib.parse
from core.errorHandler import SecScriptError, SecsArgumentError, SecsTypeError, SecsNameError, SecsRuntimeError

# hashing
#hashing algors
HASH_FUNCS = {
    "md5": lambda s: hashlib.md5(s).hexdigest(),
    "sha1": lambda s: hashlib.sha1(s).hexdigest(),
    "sha256": lambda s: hashlib.sha256(s).hexdigest(),
    "sha512": lambda s: hashlib.sha512(s).hexdigest(),
}

ENCODE_FUNCS = {
    "base64": lambda s: base64.b64encode(s).decode("ascii"),
    "hex": lambda s: s.hex(),
    "url": lambda s: urllib.parse.quote_from_bytes(s),
}

DECODE_FUNCS = {
    "base64": lambda s: base64.b64decode(s),
    "hex": lambda s: bytes.fromhex(s),
    "url": lambda s: urllib.parse.unquote_to_bytes(s),
}

#main func
def hedIt(node):
    """
    Function for hash(md5, sha1, sha256, sha512), encode(base64, hex, url) and decode(base64, hex, url)
    """
    if node.name == "hash":
        if len(node.argument) != 2:
            raise SecsArgumentError("hash should have only 2 arguments", line=node.line)

        from core.interpreter import evaluate
        algo = evaluate(node.argument[0])
        data = evaluate(node.argument[1])

        if not isinstance(algo, str):
            raise SecsTypeError("algorithm should be in string format", line=node.line)
        
        if algo not in HASH_FUNCS:
            raise SecsNameError(f"Unknown hash algorithm: {algo}", line=node.line)

        if isinstance(data, str):
            data = data.encode("utf-8")

        elif not isinstance(data, (str, bytes)):
            raise SecsTypeError("hash data should be in string or bytes format", line=node.line)

        return HASH_FUNCS[algo](data)

    elif node.name == "encode":
        if len(node.argument) != 2:
            raise SecsArgumentError("encode should have only 2 arguments", line=node.line)

        from core.interpreter import evaluate
        fmt = evaluate(node.argument[0])
        data = evaluate(node.argument[1])

        if not isinstance(fmt, str):
            raise SecsTypeError("encoding format should be in string", line=node.line)
        
        if fmt not in ENCODE_FUNCS:
            raise SecsNameError(f"Unknown encoding format: {fmt}", line=node.line)

        if isinstance(data, str):
            data = data.encode("utf-8")
        
        if not isinstance(data, (str, bytes)):
            raise SecsTypeError("hash data should be in string or bytes format", line=node.line)

        return ENCODE_FUNCS[fmt](data)

    elif node.name == "decode":
        if len(node.argument) != 3:
            raise SecsArgumentError("decode should have only 3 arguments", line=node.line)

        from core.interpreter import evaluate
        fmt = evaluate(node.argument[0])
        data = evaluate(node.argument[1])
        output = evaluate(node.argument[2])

        outputTypes = ["string", "bytes"]

        if not isinstance(fmt, str):
            raise SecsTypeError("decoding format should be in string", line=node.line)
        
        if fmt not in DECODE_FUNCS:
            raise SecsNameError(f"Unknown decoding format: {fmt}", line=node.line)

        if not isinstance(output, str):
            raise SecsTypeError("Decoding output format should be in string", line=node.line)

        if output not in outputTypes:
            raise SecsNameError(f"Unknown output format {output}, it should be one of: {outputTypes}", line=node.line)

        if not isinstance(data, (str, bytes)):
            raise SecsTypeError("decode data should be in string or bytes", line=node.line)

        try:
            if isinstance(data, bytes):
                data = data.decode("ascii")

            if output == "string":
                result = DECODE_FUNCS[fmt](data)
                return result.decode("utf-8")

            elif output == "bytes":
                return DECODE_FUNCS[fmt](data)

        except (ValueError, UnicodeError) as e:
            raise SecsRuntimeError("Decoding failed: invalid or malformed input",line=node.line) from e

        except Exception:
            raise SecsRuntimeError("Decoding Failed, check if inputs are valid", line=node.line)
    
    return None