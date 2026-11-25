import sys
import os

sys.path.insert(0, os.path.abspath("scanner"))

from patterns import scan_line


def test_password_detection():
    result = scan_line('password = "DemoPass12345"')
    assert "Password" in result


def test_api_key_detection():
    result = scan_line('api_key = "DEMO_API_KEY_123456789"')
    assert "API Key" in result


def test_token_detection():
    result = scan_line('access_token = "DEMO_TOKEN_123456789"')
    assert "Secret Token" in result


def test_no_secret_detection():
    result = scan_line('username = "student"')
    assert result == []