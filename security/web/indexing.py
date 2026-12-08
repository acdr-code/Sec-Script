import requests
from bs4 import BeautifulSoup

from core.errorHandler import (
    SecsRuntimeError,
    SecsTypeError,
    SecScriptError
)


# BetterBs4
def WebIndex(target, object, input_list):
    """Index x from given url, x -> wanted item on response.text"""

    if not isinstance(target, str):
        raise SecsTypeError("Target should be in string format")

    if not target.strip():
        raise SecsTypeError("Target cannot be empty")

    if not isinstance(object, str):
        raise SecsTypeError("Object should be in string format")

    if not object.strip():
        raise SecsTypeError("Object cannot be empty")

    if not isinstance(input_list, list):
        raise SecsTypeError("Input List should be a list")

    try:
        response = requests.get(target, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        things = soup.find_all(object)

        input_list.append(things)

    except SecScriptError:
        raise

    except requests.exceptions.MissingSchema as e:
        raise SecsTypeError(
            f"URL is missing http:// or https://: {target}"
        ) from e

    except requests.exceptions.InvalidSchema as e:
        raise SecsTypeError(
            f"URL schema is invalid: {target}"
        ) from e

    except requests.exceptions.InvalidURL as e:
        raise SecsTypeError(
            f"URL is invalid: {target}"
        ) from e

    except requests.exceptions.SSLError as e:
        raise SecsRuntimeError(
            f"SSL/TLS connection error with {target}"
        ) from e

    except requests.exceptions.Timeout as e:
        raise SecsRuntimeError(
            f"Request timeout while connecting to {target}"
        ) from e

    except requests.exceptions.TooManyRedirects as e:
        raise SecsRuntimeError(
            f"Maximum redirect limit exceeded for {target}"
        ) from e

    except requests.exceptions.RequestException as e:
        raise SecsRuntimeError(
            f"HTTP request failed for {target}: {e}"
        ) from e

    except Exception as e:
        raise SecsRuntimeError(
            "Unexpected error while running WebIndex"
        ) from e