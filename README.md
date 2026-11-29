# 🛡 SecretShield 2.0 – Secure Code Secret Scanner

**Detection and Prevention of Hard-Coded Secrets**

SecretShield is a Python-based security tool designed to detect potential hard-coded secrets in source code and Git commit history. It helps developers identify exposed passwords, API keys, secret tokens and suspicious high-entropy strings.

The project combines pattern-based detection, Shannon entropy analysis, filtering techniques and Git integration to improve source-code security.

## ✨ Features

- **Regex-Based Detection:** Identifies potential passwords, API keys, secret tokens, bearer tokens, AWS access keys, GitHub tokens, JWTs, database credentials and private-key indicators.
- **Shannon Entropy Analysis:** Detects suspicious random-looking strings that may represent hidden credentials.
- **Placeholder Filtering:** Filters common placeholder values to reduce false-positive findings.
- **Command-Line Scanner:** Scans source-code files and directories.
- **Flask Web Interface:** Allows users to upload source-code files and view scan results.
- **Git History Scanning:** Scans added lines in previous Git commits to identify potential historical secrets.
- **Pre-Commit Protection:** Runs the scanner before a Git commit and can block commits when potential secrets are detected.
- **JSON Reports:** Generates structured reports containing security findings.
- **Automated Testing:** Uses Pytest to test detection functionality.

## 🛠 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flask | Web application |
| Regular Expressions | Secret pattern detection |
| Shannon Entropy | Suspicious string detection |
| Git | Version control and history scanning |
| JSON | Security report generation |
| Pytest | Automated testing |

## 📁 Project Structure

```text
SecretShield/
│
├── app.py
├── scanner/
│   ├── cli.py
│   ├── input.py
│   ├── patterns.py
│   ├── entropy.py
│   ├── filters.py
│   ├── report.py
│   ├── git_scanner.py
│   └── test_code.py
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_patterns.py
│
├── README.md
├── report.json
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/rupeshholkar27-cell/SecretShield.git
```

### 2. Navigate to the project folder

```bash
cd SecretShield
```

### 3. Create a virtual environment

Windows:

```powershell
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```powershell
pip install -r requirements.txt
```

## 🚀 How to Run

### 1. Run the Command-Line Scanner

To scan a directory:

```powershell
python scanner/cli.py .
```

### 2. Run Git History Scanning

```powershell
python scanner/cli.py --git-history
```

This scans added lines in the repository's Git commit history.

### 3. Run the Flask Web Application

```powershell
python app.py
```

Open the following address in your browser:

http://127.0.0.1:5000

The web application provides two scanning options:

- Code Security Scan – Upload a source-code file and identify potential secrets.
- Git History Security Scan – Scan previous Git commits for potential secrets.

## 📊 Security Scan Results

The scanner displays information such as:

- Secret type
- File name or path
- Line number (for source-code scans)
- Commit ID (for Git history scans)
- Severity level

### Severity Levels

| Severity | Meaning |
|---|---|
| HIGH | Potentially sensitive credential requiring urgent review |
| MEDIUM | Suspicious string requiring further investigation |

**Note:** Findings are potential security risks, not confirmation that a genuine credential has been exposed.

## 🧪 Run Automated Tests

Execute the following command:

```powershell
python -m pytest
```

The suite contains 18 cases covering detection, safe inputs, upload validation and HTTP security headers. Run the command above to verify the current results.

## 🔐 Git Pre-Commit Protection

SecretShield includes a Git pre-commit hook that runs the scanner before a commit is created.

If potential secrets are detected, the hook can block the commit, helping prevent accidental exposure of sensitive information.

## 🎯 Project Objectives

1. Detect potential hard-coded secrets in source code.
2. Identify suspicious strings using entropy analysis.
3. Reduce false positives through placeholder filtering.
4. Scan Git history for previously committed potential secrets.
5. Help developers identify security risks before committing code.
6. Provide understandable security reports through CLI and web interfaces.

## ⚠️ Limitations

- The scanner cannot guarantee detection of every possible secret.
- Some findings may be false positives and require manual verification.
- Entropy-based detection identifies suspicious strings but cannot confirm that they are credentials.
- Removing a secret from a Git commit does not automatically remove it from the repository's history.
- This is an educational project and should not be treated as a replacement for professional security auditing.

## Web security and demo

Uploads are processed in memory, limited to 2 MB per request, validated as UTF-8 text and never executed. Findings omit credential values and include remediation advice. The application binds to localhost and uses no-store, CSP and anti-framing headers. This is a local educational application, not a public multi-user service.

The redesigned dashboard includes drag-and-drop uploads, severity distribution, local JSON export and a built-in Demo Lab. Select Scan insecure sample and then Scan secure sample to compare results without creating files.

Demo: upload a text file containing a synthetic hard-coded credential, show the severity and remediation, then replace the assignment with an environment-variable lookup and scan again. Upload a binary file to demonstrate validation. Run the history scan and pytest.

## Architecture

```mermaid
flowchart LR
 A[Local user] --> B[Flask upload validation]
 B --> C[Regex and entropy detection]
 C --> D[Redacted findings and remediation]
 E[Git history] --> F[History scanner]
 F --> D
```

## 🔮 Future Enhancements

- Add more secret detection patterns.
- Improve false-positive reduction.
- Integrate with CI/CD pipelines.
- Extend downloadable reports to Git history findings.
- Improve scanning performance for large repositories.

## 👨‍💻 Author

**Rupesh Holkar**

GitHub: [rupeshholkar27-cell](https://github.com/rupeshholkar27-cell)

## 🔗 Project Repository

[SecretShield – GitHub](https://github.com/rupeshholkar27-cell/SecretShield)

---

**SecretShield – Secure Your Code. Detect Hidden Secrets.**