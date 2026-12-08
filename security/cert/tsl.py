import socket
import ssl
import time

from core.errorHandler import SecsRuntimeError, SecsTypeError


def TlsCertCheck(host, timeout):
    """TSL Certificate check function
        Returns: validity of cert, (if it's not valid why), host, days left, when it expires and the issuer
    """
    if not isinstance(host, str) or not host:
        raise SecsTypeError("Host must be a non-empty string")

    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool) or timeout <= 0:
        raise SecsTypeError("Timeout must be a positive number")

    result = {
        "valid": False,
        "reason": "",
        "host": host,
        "days_left": -1,
        "expires": "",
        "issuer": "",
    }

    try:
        with socket.create_connection((host, 443), timeout=timeout) as conn:
            context = ssl.create_default_context()
            with context.wrap_socket(conn, server_hostname=host) as tls_conn:
                cert = tls_conn.getpeercert()

    except ssl.SSLCertVerificationError as e:
        result["reason"] = e.verify_message
        return result

    except (socket.timeout, OSError, ssl.SSLError) as e:
        raise SecsRuntimeError(f"TLS certificate check failed: {e}") from e

    try:
        result["valid"] = True
        result["expires"] = cert["notAfter"]

        expires_ts = ssl.cert_time_to_seconds(cert["notAfter"])
        result["days_left"] = int((expires_ts - time.time()) / 86400)

        issuer = {}
        for group in cert["issuer"]:
            for key, value in group:
                issuer[key] = value

        result["issuer"] = issuer.get("organizationName", "")

    except (KeyError, TypeError, ValueError, OverflowError) as e:
        raise SecsRuntimeError(f"Failed to read TLS certificate information: {e}") from e

    return result