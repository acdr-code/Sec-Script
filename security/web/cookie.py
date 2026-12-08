import math
import requests

from core.errorHandler import (
    SecsRuntimeError,
    SecsTypeError,
    SecsNameError,
    SecsArgumentError
)


# Cookie Inspector
def cookie(url, method, timeout, output, line):
    """Gets cookie information from given url"""

    HTTP_METHODS = [
        "GET", "POST", "PUT", "PATCH",
        "DELETE", "HEAD", "OPTIONS", "TRACE"
    ]

    OUTPUT_MODES = [
        "all", "name", "value", "domain",
        "path", "expires", "secure"
    ]

    cookiesGiven = []

    # Type validation
    if not isinstance(url, str):
        raise SecsTypeError(
            "URL must be a string",
            line=line
        )

    if not isinstance(method, str):
        raise SecsTypeError(
            "HTTP method must be a string",
            line=line
        )

    if not isinstance(output, str):
        raise SecsTypeError(
            "Output mode must be a string",
            line=line
        )

    if not isinstance(timeout, (int, float)) or isinstance(timeout, bool):
        raise SecsTypeError(
            "Timeout must be a number",
            line=line
        )

    # Argument validation
    if not url.strip():
        raise SecsArgumentError(
            "URL cannot be empty",
            line=line
        )

    if not math.isfinite(timeout) or timeout <= 0:
        raise SecsArgumentError(
            "Timeout must be positive and finite",
            line=line
        )

    # Normalize inputs
    method = method.upper()
    output = output.lower()

    if method not in HTTP_METHODS:
        raise SecsNameError(
            f"Unknown HTTP method: {method}",
            line=line
        )

    if output not in OUTPUT_MODES:
        raise SecsNameError(
            f"Unknown output mode: {output}",
            line=line
        )

    try:
        response = requests.request(
            method=method,
            url=url,
            timeout=timeout
        )

        for acookie in response.cookies:
            cookiesGiven.append({
                "name": acookie.name,
                "value": acookie.value,
                "domain": acookie.domain,
                "path": acookie.path,
                "expires": acookie.expires,
                "secure": acookie.secure
            })

        if output == "all":
            return cookiesGiven

        return [
            item[output]
            for item in cookiesGiven
        ]

    except requests.exceptions.MissingSchema as e:
        raise SecsTypeError(
            "URL is missing http:// or https://",
            line=line
        ) from e

    except requests.exceptions.InvalidSchema as e:
        raise SecsTypeError(
            "URL schema is invalid",
            line=line
        ) from e

    except requests.exceptions.InvalidURL as e:
        raise SecsTypeError(
            f"URL is invalid: {url}",
            line=line
        ) from e

    except requests.exceptions.SSLError as e:
        raise SecsRuntimeError(
            "SSL/TLS connection error",
            line=line
        ) from e

    except requests.exceptions.ProxyError as e:
        raise SecsRuntimeError(
            "Proxy connection error",
            line=line
        ) from e

    except requests.exceptions.Timeout as e:
        raise SecsRuntimeError(
            "HTTP request timeout",
            line=line
        ) from e

    except requests.exceptions.TooManyRedirects as e:
        raise SecsRuntimeError(
            "Maximum redirect limit exceeded",
            line=line
        ) from e

    except requests.exceptions.ChunkedEncodingError as e:
        raise SecsRuntimeError(
            "Invalid or incomplete chunked response",
            line=line
        ) from e

    except requests.exceptions.ContentDecodingError as e:
        raise SecsRuntimeError(
            "Response content decoding failed",
            line=line
        ) from e

    except requests.exceptions.ConnectionError as e:
        raise SecsRuntimeError(
            f"Connection error at {url}",
            line=line
        ) from e

    except requests.exceptions.RequestException as e:
        raise SecsRuntimeError(
            f"HTTP request failed: {e}",
            line=line
        ) from e

    except Exception as e:
        raise SecsRuntimeError(
            "Unexpected error while inspecting cookies",
            line=line
        ) from e