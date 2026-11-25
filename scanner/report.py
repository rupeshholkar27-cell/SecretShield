
import json

def generate_report(findings):
    print("\n========== SECURITY SCAN REPORT ==========")

    if not findings:
        print("No potential secrets found.")
        return

    for item in findings:
        print(f"\nType       : {item['type']}")
        print(f"File       : {item['file']}")
        print(f"Line       : {item['line']}")
        print(f"Severity   : {item['severity']}")

    print("\n=========================================")


def save_json(findings, filename="report.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(findings, f, indent=4)

    print(f"\nJSON report saved to: {filename}")
