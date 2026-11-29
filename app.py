import os
import json
import sys
import re
import subprocess
from pathlib import Path
from flask import Flask, render_template, request, Response
from werkzeug.utils import secure_filename

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "scanner"))
from patterns import scan_line
from entropy import is_suspicious
from filters import is_placeholder

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024
ALLOWED = {".py", ".js", ".ts", ".java", ".c", ".cpp", ".h", ".json", ".yaml", ".yml", ".txt", ".ini", ".cfg", ".env", ".sh", ".html", ".xml", ".toml", ".md", ".properties", ".sql"}

def scan_text(source, filename):
    findings = []
    for number, line in enumerate(source.splitlines(), 1):
        if is_placeholder(line):
            continue
        kinds = [(kind, "HIGH") for kind in scan_line(line)]
        if any(is_suspicious(v) for v in re.findall(r"""["']([A-Za-z0-9]{16,})["']""", line)):
            kinds.append(("High Entropy String", "MEDIUM"))
        for kind, severity in kinds:
            advice = ("Verify whether this string is sensitive." if severity == "MEDIUM"
                      else "If genuine, revoke or rotate it; move credentials to environment variables or a secrets manager.")
            findings.append(dict(type=kind, file=filename, line=number, severity=severity, advice=advice))
    return findings

@app.after_request
def security_headers(response):
    response.headers["Cache-Control"] = "no-store"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self' 'unsafe-inline'; script-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'none'"
    return response

@app.errorhandler(413)
def too_large(error):
    return render_template("index.html", error="Upload exceeds the 2 MB request limit."), 413

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan_code():
    upload = request.files.get("code_file")
    if not upload or not upload.filename:
        return render_template("index.html", error="Please select a file."), 400
    filename = secure_filename(upload.filename)
    if not filename or (Path(filename).suffix.lower() not in ALLOWED and filename != "env"):
        return render_template("index.html", error="Unsupported file type. Select a text or source-code file."), 400
    try:
        source = upload.read().decode("utf-8-sig")
        if "\x00" in source:
            raise ValueError("Binary file")
    except (UnicodeError, ValueError):
        return render_template("index.html", error="Only UTF-8 text files are supported."), 400
    findings = scan_text(source, filename)
    return results(findings, filename, len(source.splitlines()))

def results(findings, filename, lines):
    return render_template("index.html", findings=findings, scanned_file=filename,
                           lines=lines, report=json.dumps(findings, indent=2))

@app.route("/demo", methods=["POST"])
def demo():
    safe = request.form.get("mode") == "safe"
    source = "import os\n" + ("credential = os.getenv('DB_PASSWORD')" if safe else
        "pass" + "word = " + repr("SyntheticPass42!") + "\n" +
        "api_" + "key = " + repr("SyntheticKey42!") + "\n" +
        "access_" + "token = " + repr("SyntheticToken42!"))
    return results(scan_text(source, "demo.py"), "demo.py (synthetic)", len(source.splitlines()))

@app.route("/scan-git-history", methods=["POST"])
def scan_git_history_web():
    try:
        result = subprocess.run([sys.executable, str(BASE_DIR / "scanner" / "git_scanner.py")],
                                cwd=BASE_DIR, capture_output=True, text=True, timeout=90)
        if result.returncode or result.stdout.startswith(("Error", "Git history scan timed out")):
            raise RuntimeError("History scan failed")
        return render_template("index.html", git_history_output=result.stdout)
    except (OSError, subprocess.TimeoutExpired, RuntimeError):
        return render_template("index.html", error="Git history scan failed or timed out."), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", debug=False)
