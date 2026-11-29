import io
import pytest
from app import app, scan_text

@pytest.mark.parametrize("name", ["empty", "safe", "placeholder"])
def test_clean(name):
    source = {"empty": "", "safe": "print(42)", "placeholder": "pass"+"word = 'changeme'"}[name]
    assert scan_text(source, "demo.py") == []

@pytest.mark.parametrize("kind,key,value", [
    ("Password", "pass"+"word", "Synthetic123"),
    ("API Key", "api_"+"key", "SyntheticKey123"),
    ("Secret Token", "access_"+"token", "SyntheticToken123"),
])
def test_detection(kind,key,value):
    findings = scan_text(f"{key} = {value!r}", "demo.py")
    assert any(f["type"] == kind for f in findings)
    assert value not in str(findings)

@pytest.mark.parametrize("name,data,status", [
    ("demo.py", b"print(42)", 200),
    ("demo.exe", b"abc", 400),
    ("demo.py", bytes([0]), 400),
    ("demo.py", bytes([255]), 400),
    ("demo.py", b"x" * (2*1024*1024), 413),
])
def test_upload(name,data,status):
    response = app.test_client().post("/scan", data={"code_file": (io.BytesIO(data), name)})
    assert response.status_code == status

def test_headers():
    response = app.test_client().get("/")
    assert response.headers["Cache-Control"] == "no-store"
    assert response.headers["X-Frame-Options"] == "DENY"

@pytest.mark.parametrize("mode,expected", [("unsafe", b"Potential credentials detected"), ("safe", b"No potential secrets detected")])
def test_demo(mode, expected):
    response = app.test_client().post("/demo", data={"mode": mode})
    assert response.status_code == 200
    assert expected in response.data
    assert b"Export JSON report" in response.data
    assert b"SyntheticPass42!" not in response.data
