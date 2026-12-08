#error_class
class SecScriptError(Exception):
    """
    Core of error handling, SecScriptError is a general error and core of other errors other Secs errors are under SecScriptError class
    """

    def __init__(self, message, line=None):
        self.message = message
        self.line = line
        super().__init__(self.format())

    def format(self):
        location = f"[Line {self.line}] " if self.line is not None else ""
        return f"{location}{type(self).__name__}: {self.message}"

    def __str__(self):
        return self.format()


class SecsSyntaxError(SecScriptError):
    pass

class SecsNameError(SecScriptError):
    pass

class SecsRuntimeError(SecScriptError):
    pass

class SecsTypeError(SecScriptError):
    pass

class SecsArgumentError(SecScriptError):
    pass

class SecsBuilderError(SecScriptError):
    pass

#try/except handling
def tryHandel(node):
    """
    Core function of try/except handling
    """

    from .interpreter import interpret, errorTypesDict

    try:
        for stmt in node.body:
            interpret(stmt)

    except SecScriptError as e:
        for handler in node.handlers:
            expectedType = errorTypesDict[handler.errorType]

            if isinstance(e, expectedType):
                for stmt in handler.body:
                    interpret(stmt)
                break
        else:
            raise