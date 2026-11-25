
import re

PLACEHOLDERS = {
    "your_api_key",
    "your_password",
    "your_token",
    "replace_me",
    "placeholder",
    "changeme",
    "sample",
    "example",
    "demo",
}

def is_placeholder(line):
    """Ignore only values that are clearly placeholders."""

    values = re.findall(r'["\']([^"\']*)["\']', line)

    for value in values:
        value = value.strip().lower()

        if value in PLACEHOLDERS:
            return True

        if value.startswith(("your_", "replace_")):
            return True

    return False
