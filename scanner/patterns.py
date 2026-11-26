
import re

SECRET_PATTERNS = [
    {
        "name": "Password",
        "pattern": re.compile(
            r'(?i)(password|passwd)\s*[:=]\s*["\']([^"\']{4,})["\']'
        ),
    },
    {
        "name": "API Key",
        "pattern": re.compile(
            r'(?i)(api_key|apikey)\s*[:=]\s*["\']([^"\']{8,})["\']'
        ),
    },
    {
        "name": "Secret Token",
        "pattern": re.compile(
            r'(?i)(secret_token|secret|access_token|auth_token)\s*[:=]\s*["\']([^"\']{8,})["\']'
        ),
    },
    {
        "name": "Private Key Indicator",
        "pattern": re.compile(
            r'-----BEGIN (RSA|DSA|EC|OPENSSH) PRIVATE KEY-----'
        ),
    },
]


def scan_line(line):
    findings = []

    for rule in SECRET_PATTERNS:
        if rule["pattern"].search(line):
            findings.append(rule["name"])

    return findings
