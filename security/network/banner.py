import socket
from core.errorHandler import SecsRuntimeError, SecsTypeError

def grabBanner(ip, port, timeout):
    """Grabs service banner from given ip:port"""
    try:

        sock = None
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)


        sock.connect((ip,port))

        try:
            result = sock.recv(1024)

        except socket.timeout:
            result = b''

        if not result:
            sock.sendall(b"\r\n")

            try:
                result = sock.recv(1024)

            except socket.timeout:
                result = b''

            if not result:
                sock.sendall(b"HEAD / HTTP/1.0\r\n\r\n")

                try:
                    result = sock.recv(1024)

                except socket.timeout:
                    result = b''

        banner = result.decode("utf-8", errors="ignore").strip()
        return banner if banner else "NoBanner"

    except (socket.timeout, OSError, ConnectionRefusedError, ValueError, TypeError) as e:
        raise SecsRuntimeError(f"Error while trying to grab Banner from {ip}:{port}, Full error -> {e}")

    finally:
        if sock is not None:
            sock.close()