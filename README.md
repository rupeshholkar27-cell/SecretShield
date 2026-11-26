# 🛡️ SecretShield

### Secure Code Secret Scanner – Detection and Prevention of Hard-Coded Secrets

SecretShield is a Python-based security project designed to detect hard-coded sensitive information in source code. It helps developers identify exposed passwords, API keys, secret tokens, and private key indicators.

The project provides both a Command-Line Interface (CLI) and a Flask-based Web Interface for scanning files and displaying security findings.

## 🚀 Features

- Detects hard-coded passwords, API keys, and secret tokens.
- Identifies suspicious high-entropy strings using Shannon Entropy.
- Filters common placeholder values to reduce false positives.
- Provides command-line scanning.
- Provides a web interface for uploading and scanning files.
- Generates JSON security reports.
- Includes a Git pre-commit hook to prevent commits containing detected secrets.
- Includes automated tests using Pytest.

## 🛠️ Technologies Used

- Python
- Flask
- HTML and CSS
- Regular Expressions
- Shannon Entropy
- Pytest
- Git and GitHub

## 📁 Project Structure

```text
SecretShield/
├── app.py
├── scanner/
│   ├── cli.py
│   ├── input.py
│   ├── patterns.py
│   ├── entropy.py
│   ├── filters.py
│   ├── report.py
│   └── test_code.py
├── templates/
│   └── index.html
├── tests/
│   └── test_patterns.py
├── .gitignore
└── README.md
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/rupeshholkar27-cell/SecretShield.git
```

### 2. Open the Project Folder

```bash
cd SecretShield
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install flask pytest
```

## ▶️ How to Run

### Command-Line Scanner

```bash
python scanner/cli.py .
```

### Web Application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

Upload a source code file to scan it and view the detected security findings.

## 🧪 Run Automated Tests

```bash
python -m pytest
```

## 📊 Example Detection

SecretShield can detect the following types of sensitive information:

| Secret Type | Example |
|---|---|
| | Password | `password = "YOUR_PASSWORD_HERE"` |
| API Key | `api_key = "YOUR_API_KEY_HERE"` |
| Secret Token | `secret_token = "YOUR_SECRET_TOKEN_HERE"` |
| Private Key | Private key header indicator |

*Note: These are fake demonstration values, not real credentials.*

## 🔐 Security Benefits

- Helps prevent accidental exposure of credentials.
- Encourages secure coding practices.
- Detects potential secrets before code is committed.
- Generates reports for security review.
- Supports early identification of security risks.

## 🔮 Future Scope

- Support for additional programming languages.
- Integration with CI/CD pipelines.
- Improved secret detection patterns.
- Advanced security reporting.
- GitHub Actions integration.

## 👨‍💻 Author

**Rupesh Holkar**

GitHub: https://github.com/rupeshholkar27-cell

## 📜 Disclaimer

SecretShield is an educational project developed to demonstrate secure coding practices. It is not a replacement for professional security auditing or dedicated enterprise secret-scanning tools.