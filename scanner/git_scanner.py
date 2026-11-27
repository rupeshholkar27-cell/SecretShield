import subprocess
import re

from patterns import scan_line
from filters import is_placeholder
from entropy import is_suspicious


SKIP_PATHS = (
    "venv/",
    ".venv/",
    ".venv-1/",
    "node_modules/",
    "__pycache__/",
    ".pytest_cache/",
)


def scan_git_history():
    try:
        result = subprocess.run(
            ["git", "log", "--all", "--no-ext-diff", "--unified=0"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="ignore",
            timeout=60
        )

    except subprocess.TimeoutExpired:
        print("Git history scan timed out.")
        return

    except Exception as e:
        print(f"Error scanning Git history: {e}")
        return

    if result.returncode != 0:
        print("Error: Unable to read Git history.")
        print(result.stderr)
        return

    findings = []
    seen = set()

    commit = "Unknown"
    file_name = "Unknown"

    for line in result.stdout.splitlines():

        if line.startswith("commit "):
            commit = line[7:][:12]

        elif line.startswith("+++ b/"):
            file_name = line[6:]

        elif line.startswith("+") and not line.startswith("+++"):
            if file_name.startswith(SKIP_PATHS):
                continue

            code_line = line[1:]

            if is_placeholder(code_line):
                continue

            detected = scan_line(code_line)

            for secret_type in detected:
                key = (secret_type, file_name, code_line)

                if key not in seen:
                    seen.add(key)

                    findings.append({
                        "type": secret_type,
                        "file": file_name,
                        "commit": commit,
                        "severity": "HIGH"
                    })

            strings = re.findall(
                r'["\']([A-Za-z0-9]{16,})["\']',
                code_line
            )

            for value in strings:
                if is_suspicious(value):
                    key = ("High Entropy String", file_name, code_line)

                    if key not in seen:
                        seen.add(key)

                        findings.append({
                            "type": "High Entropy String",
                            "file": file_name,
                            "commit": commit,
                            "severity": "MEDIUM"
                        })

    print("\n========== GIT HISTORY SCAN ==========\n")

    if not findings:
        print("No potential secrets found in Git history.")

    else:
        for finding in findings:
            print(f"Type     : {finding['type']}")
            print(f"File     : {finding['file']}")
            print(f"Commit   : {finding['commit']}")
            print(f"Severity : {finding['severity']}")
            print("-" * 40)

        print(f"\nTotal unique findings: {len(findings)}")

    print("\n=======================================")


if __name__ == "__main__":
    scan_git_history()