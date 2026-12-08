import requests
from core.errorHandler import SecsRuntimeError, SecsTypeError, SecsNameError, SecsArgumentError, SecScriptError
import math

#http request handeling
def httpRequest(node):
    """Gets response of given url using given method"""

    from core.interpreter import evaluate

    if node.name != "httpRequest":
        return None

    if len(node.argument) != 3:
        raise SecsArgumentError(
            "httpRequest function only gets 3 arguments "
            "(method, url, response form)",
            line=node.line
        )

    method = evaluate(node.argument[0])
    url = evaluate(node.argument[1])
    responseForm = evaluate(node.argument[2])

    # Type validation
    if not isinstance(method, str):
        raise SecsTypeError(
            "Method should be a string",
            line=node.line
        )

    if not isinstance(url, str):
        raise SecsTypeError(
            "URL should be a string",
            line=node.line
        )

    if not isinstance(responseForm, str):
        raise SecsTypeError(
            "Response form should be a string",
            line=node.line
        )

    # Normalize inputs
    method = method.upper()
    responseForm = responseForm.lower()

    if not url.strip():
        raise SecsArgumentError(
            "URL cannot be empty",
            line=node.line
        )

    if method not in ["GET", "POST"]:
        raise SecsNameError(
            "Method must be GET or POST",
            line=node.line
        )

    if responseForm not in ["text", "statuscode", "headers"]:
        raise SecsNameError(
            "Unknown responseForm. Available options: "
            "(text, statusCode, headers)",
            line=node.line
        )

    try:
        response = requests.request(
            method=method,
            url=url,
            timeout=5
        )

        if responseForm == "text":
            return response.text

        elif responseForm == "statuscode":
            return response.status_code

        elif responseForm == "headers":
            return response.headers

    except SecScriptError:
        raise

    except requests.exceptions.MissingSchema as e:
        raise SecsTypeError(
            "URL is missing http:// or https://",
            line=node.line
        ) from e

    except requests.exceptions.InvalidSchema as e:
        raise SecsTypeError(
            "URL schema is invalid",
            line=node.line
        ) from e

    except requests.exceptions.InvalidURL as e:
        raise SecsTypeError(
            f"URL is invalid: {url}",
            line=node.line
        ) from e

    except requests.exceptions.SSLError as e:
        raise SecsRuntimeError(
            "SSL/TLS connection error",
            line=node.line
        ) from e

    except requests.exceptions.Timeout as e:
        raise SecsRuntimeError(
            "HTTP request timeout",
            line=node.line
        ) from e

    except requests.exceptions.TooManyRedirects as e:
        raise SecsRuntimeError(
            "Maximum redirect limit exceeded",
            line=node.line
        ) from e

    except requests.exceptions.RequestException as e:
        raise SecsRuntimeError(
            f"HTTP request failed: {e}",
            line=node.line
        ) from e

    except Exception as e:
        raise SecsRuntimeError(
            "Unexpected error while executing HTTP request",
            line=node.line
        ) from e

def redirectInspect(firstAddr, httpMode, timeout, output, line):

    HTTP_METHODS = [
        "GET", "POST", "PUT", "PATCH",
        "DELETE", "HEAD", "OPTIONS", "TRACE"
    ]

    OUTPUT_MODES = [
        "all", "url", "status", "method", "location"
    ]

    # Type validation
    if not isinstance(firstAddr, str):
        raise SecsTypeError(
            "URL must be a string",
            line=line
        )

    if not isinstance(httpMode, str):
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
    if not firstAddr.strip():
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
    httpMode = httpMode.upper()
    output = output.lower()

    if httpMode not in HTTP_METHODS:
        raise SecsNameError(
            f"Unknown HTTP method: {httpMode}",
            line=line
        )

    if output not in OUTPUT_MODES:
        raise SecsNameError(
            f"Unknown output mode: {output}",
            line=line
        )

    redirectList = []

    try:
        response = requests.request(
            method=httpMode,
            url=firstAddr,
            allow_redirects=True,
            timeout=timeout
        )

        for redirect in response.history:
            redirectList.append({
                "url": redirect.url,
                "status": redirect.status_code,
                "method": redirect.request.method,
                "location": redirect.headers.get("Location")
            })

        if output == "all":
            return redirectList

        return [item[output] for item in redirectList]

    except requests.exceptions.MissingSchema as e:
        raise SecsTypeError(
            f"URL is missing http:// or https://: {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.InvalidSchema as e:
        raise SecsTypeError(
            f"URL schema is invalid: {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.InvalidURL as e:
        raise SecsTypeError(
            f"URL is invalid: {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.SSLError as e:
        raise SecsRuntimeError(
            f"SSL/TLS connection error with {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.Timeout as e:
        raise SecsRuntimeError(
            f"Request timeout while connecting to {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.TooManyRedirects as e:
        raise SecsRuntimeError(
            f"Maximum redirect limit exceeded for {firstAddr}",
            line=line
        ) from e

    except requests.exceptions.RequestException as e:
        raise SecsRuntimeError(
            f"Redirect inspection failed: {e}",
            line=line
        ) from e

    except Exception as e:
        raise SecsRuntimeError(
            "Unexpected error while running redirectInspect",
            line=line
        ) from e