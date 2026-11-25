
import sys
import os

sys.path.insert(0, os.path.abspath("scanner"))

from patterns import scan_line


def test_password_detection():
    line = "pass" + "word = " + '"DemoPass12345"'
    result = scan_line(line)
    assert "Password" in result


def test_api_key_detection():
    line = "api_" + "key = " + '"DEMO_API_KEY_123456789"'
    result = scan_line(line)
    assert "API Key" in result


def test_token_detection():
    line = "access_" + "token = " + '"DEMO_TOKEN_123456789"'
    result = scan_line(line)
    assert "Secret Token" in result


def test_no_secret_detection():
    result = scan_line('username = "student"')
    assert result == []
