import pytest
from main import main

def test_ping(monkeypatch):
    monkeypatch.setattr("sys.argv", ["main.py", "--ping"])
    result = main()
    assert result == 0
