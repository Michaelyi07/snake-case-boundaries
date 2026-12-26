import re


def to_snake_case(s: str) -> str:
    """Convert an ASCII CamelCase or camelCase identifier to snake_case."""
    # Split an acronym from the word that follows it: HTTPResponse -> HTTP_Response.
    s = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", "_", s)
    # Split before a capital that follows a lowercase letter or digit.
    return re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", s).lower()


if __name__ == "__main__":
    for name in ("HelloWorld", "parseHTTPResponse"):
        print(f"{name} -> {to_snake_case(name)}")
