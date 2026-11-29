"""Shared secret-detection engine.

Detection is heuristic: findings need human verification. Never store raw secret
values in reports, logs, or rendered HTML.
"""
import re

try:
    from .patterns import scan_line
    from .filters import is_placeholder
    from .entropy import is_suspicious
except ImportError:
    from patterns import scan_line
    from filters import is_placeholder
    from entropy import is_suspicious

REMEDIATIONS = {
    "Password": "Remove hard-coded passwords and load them from environment variables or a secrets manager.",
    "API Key": "Revoke exposed keys, create replacements, and load them from a secrets manager.",
    "Secret Token": "Rotate the token and keep the new value out of source control.",
    "Bearer Token": "Revoke the token and obtain it securely at runtime.",
    "AWS Access Key": "Disable exposed credentials; use IAM roles or managed secret storage.",
    "GitHub Token": "Revoke the token in GitHub settings and use least-privilege replacements.",
    "JWT Token": "Revoke or expire the token and avoid committing active sessions.",
    "Database Credential": "Rotate database credentials and load connection strings securely.",
    "Private Key Indicator": "Check whether private-key material was exposed; replace compromised keys.",
    "High Entropy String": "Review this random-looking string and remove it if it contains a real secret.",
}
ENTROPY_CANDIDATES = re.compile(r"""["']([A-Za-z0-9]{16,})["']""")


def analyze_line(line, filename, line_number=None, commit=None):
    """Return deduplicated findings without storing the original code or value."""
    if is_placeholder(line):
        return []
    categories = scan_line(line)
    candidates = ENTROPY_CANDIDATES.findall(line)
    if not categories and any(is_suspicious(value) for value in candidates):
        categories.append("High Entropy String")
    findings = []
    for kind in dict.fromkeys(categories):
        entry = {
            "type": kind,
            "file": filename,
            "severity": "MEDIUM" if kind == "High Entropy String" else "HIGH",
            "recommendation": REMEDIATIONS.get(kind, "Review the finding and remove sensitive material."),
        }
        if line_number is not None:
            entry["line"] = line_number
        if commit is not None:
            entry["commit"] = commit
        findings.append(entry)
    return findings


def scan_file(path, display_name=None):
    results = []
    with open(path, "r", encoding="utf-8", errors="replace") as source:
        for number, line in enumerate(source, 1):
            results.extend(analyze_line(line, display_name or str(path), line_number=number))
    return results
