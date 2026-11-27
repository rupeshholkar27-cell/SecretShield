import sys
import re

from input import get_files
from patterns import scan_line
from entropy import is_suspicious
from filters import is_placeholder
from report import generate_report, save_json
from git_scanner import scan_git_history


def main():

    # Git history scanning option
    if len(sys.argv) == 2 and sys.argv[1] == "--git-history":
        scan_git_history()
        sys.exit(0)

    if len(sys.argv) < 2:
        print("Usage: python cli.py <folder_path>")
        print("       python cli.py --git-history")
        sys.exit(1)

    path = sys.argv[1]
    files = get_files(path)

    findings_list = []

    for file in files:
        try:
            with open(file, "r", encoding="utf-8", errors="ignore") as f:
                for line_number, line in enumerate(f, start=1):

                    if is_placeholder(line):
                        continue

                    # Pattern matching
                    findings = scan_line(line)

                    for secret_type in findings:
                        findings_list.append({
                            "type": secret_type,
                            "file": file,
                            "line": line_number,
                            "severity": "HIGH"
                        })

                    # Entropy analysis
                    strings = re.findall(
                        r'["\']([A-Za-z0-9]{16,})["\']', line
                    )

                    for value in strings:
                        if is_suspicious(value):
                            findings_list.append({
                                "type": "High Entropy String",
                                "file": file,
                                "line": line_number,
                                "severity": "MEDIUM"
                            })

        except Exception as e:
            print(f"Could not scan {file}: {e}")

    # Display report
    generate_report(findings_list)

    # Save JSON report
    save_json(findings_list)

    # Return exit status
    if findings_list:
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()