import pytest
from main import main, redact_pii

def test_redact_pii():
    test_cases = [
        ("user@example.com", "{{email}}"),
        ("abc1234567890abcdef1234567890abcdef", "{{token}}"),
        ("123-456-7890", "{{phone}}"),
        ("abcdef1234567890abcdef1234567890", "{{api_key}}")
    ]
    for input_text, expected_output in test_cases:
        assert redact_pii(input_text) == expected_output

def test_main(monkeypatch, capsys, tmp_path):
    log_file = tmp_path / "path" / "to" / "logfile.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    log_file.write_text(
        "user@example.com\n"
        "abc1234567890abcdef1234567890abcdef\n"
        "123-456-7890\n"
        "abcdef1234567890abcdef1234567890\n",
        encoding="utf-8"
    )
    output_file = tmp_path / "path" / "to" / "output.jsonl"

    monkeypatch.setattr("sys.argv", ["main.py", str(log_file), "--output", str(output_file)])
    result = main()
    assert result == 0
    captured = capsys.readouterr()
    expected = (
        '{"line": "{{email}}"}\n'
        '{"line": "{{token}}"}\n'
        '{"line": "{{phone}}"}\n'
        '{"line": "{{api_key}}"}\n'
    )
    assert captured.out == expected

def test_main_no_output_file(monkeypatch, capsys, tmp_path):
    log_file = tmp_path / "path" / "to" / "logfile.log"
    log_file.parent.mkdir(parents=True, exist_ok=True)
    log_file.write_text(
        "user@example.com\n"
        "abc1234567890abcdef1234567890abcdef\n"
        "123-456-7890\n"
        "abcdef1234567890abcdef1234567890\n",
        encoding="utf-8"
    )

    monkeypatch.setattr("sys.argv", ["main.py", str(log_file)])
    result = main()
    assert result == 0
    captured = capsys.readouterr()
    expected = (
        '{"line": "{{email}}"}\n'
        '{"line": "{{token}}"}\n'
        '{"line": "{{phone}}"}\n'
        '{"line": "{{api_key}}"}\n'
    )
    assert captured.out == expected
