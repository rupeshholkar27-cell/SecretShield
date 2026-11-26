
import os

SKIP_DIRS = [
    ".git",
    "venv",
    ".venv",
    ".venv-1",
    "__pycache__",
    "node_modules",
    ".pytest_cache"
]


def get_files(path):
    """Return all files inside a folder or the given file."""

    if os.path.isfile(path):
        return [path]

    files = []

    for root, dirs, filenames in os.walk(path):
        # Skip unwanted folders
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]

        for name in filenames:
            files.append(os.path.join(root, name))

    return files
