
import os
import sys
import json
import subprocess
import tempfile

from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCANNER_PATH = os.path.join(BASE_DIR, "scanner", "cli.py")
GIT_SCANNER_PATH = os.path.join(BASE_DIR, "scanner", "git_scanner.py")
REPORT_PATH = os.path.join(BASE_DIR, "report.json")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan_code():
    uploaded_file = request.files.get("code_file")

    if not uploaded_file or not uploaded_file.filename:
        return render_template("index.html", error="Please select a file.")

    filename = secure_filename(uploaded_file.filename)

    if not filename:
        return render_template("index.html", error="Invalid filename.")

    try:
        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, filename)
            uploaded_file.save(file_path)

            result = subprocess.run(
                [sys.executable, SCANNER_PATH, temp_dir],
                cwd=BASE_DIR,
                capture_output=True,
                text=True,
                timeout=30
            )

            findings = []

            if os.path.exists(REPORT_PATH):
                with open(REPORT_PATH, "r", encoding="utf-8") as report:
                    findings = json.load(report)

            return render_template(
                "index.html",
                findings=findings,
                scanned_file=filename,
                scan_output=result.stdout,
                error=result.stderr if result.returncode not in (0, 1) else None
            )

    except subprocess.TimeoutExpired:
        return render_template(
            "index.html",
            error="Scan timed out. Please try a smaller file."
        )

    except Exception as e:
        return render_template(
            "index.html",
            error=f"Scan failed: {e}"
        )


@app.route("/scan-git-history", methods=["POST"])
def scan_git_history_web():
    try:
        result = subprocess.run(
            [sys.executable, GIT_SCANNER_PATH],
            cwd=BASE_DIR,
            capture_output=True,
            text=True,
            timeout=90
        )

        return render_template(
            "index.html",
            git_history_output=result.stdout,
            error=result.stderr if result.returncode != 0 else None
        )

    except subprocess.TimeoutExpired:
        return render_template(
            "index.html",
            error="Git history scan timed out."
        )

    except Exception as e:
        return render_template(
            "index.html",
            error=f"Git history scan failed: {e}"
        )


if __name__ == "__main__":
    app.run(debug=False)
