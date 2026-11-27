
import re

SECRET_PATTERNS = [
    # Passwords
    {
        "name": "Password",
        "pattern": re.compile(
            r'(?i)(password|passwd)\s*[:=]\s*["\']([^"\']{4,})["\']'
        ),
    },

    # Generic API keys
    {
        "name": "API Key",
        "pattern": re.compile(
            r'(?i)(api_key|apikey)\s*[:=]\s*["\']([^"\']{8,})["\']'
        ),
    },

    # Secret tokens
    {
        "name": "Secret Token",
        "pattern": re.compile(
            r'(?i)(secret_token|secret|access_token|auth_token)\s*[:=]\s*["\']([^"\']{8,})["\']'
        ),
    },

    # Bearer tokens
    {
        "name": "Bearer Token",
        "pattern": re.compile(
            r'(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{12,}'
        ),
    },

    # AWS Access Key ID
    {
        "name": "AWS Access Key",
        "pattern": re.compile(
            r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'
        ),
    },

    # GitHub tokens
    {
        "name": "GitHub Token",
        "pattern": re.compile(
            r'\bgh[pousr]_[A-Za-z0-9]{30,255}\b'
        ),
    },

    # JWT tokens
    {
        "name": "JWT Token",
        "pattern": re.compile(
            r'\beyJ[A-Za-z0-9_-]{5,}\.eyJ[A-Za-z0-9_-]{5,}\.[A-Za-z0-9_-]{10,}\b'
        ),
    },

    # Database connection strings with credentials
    {
        "name": "Database Credential",
        "pattern": re.compile(
            r'(?i)\b(?:mongodb(?:\+srv)?|mysql|postgres(?:ql)?|redis)://[^/\s:@]+:[^@\s]+@'
        ),
    },

    # Private key indicators
    {
        "name": "Private Key Indicator",
        "pattern": re.compile(
            r'-----BEGIN (?:RSA|DSA|EC|OPENSSH|PGP|PRIVATE) PRIVATE KEY-----'
        ),
    },
]


def scan_line(line):
    findings = []

    for rule in SECRET_PATTERNS:
        if rule["pattern"].search(line):
            findings.append(rule["name"])

    return findings
