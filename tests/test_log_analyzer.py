"""tests/test_log_analyzer.py"""
import sys
from pathlib import Path
from unittest.mock import patch, MagicMock

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from log_analyzer import parse_log_file, build_summary, LOG_PATTERN


def write_log(path, content):
    f = path / "test.log"
    f.write_text(content)
    return f


def test_parse_log_errors(tmp_path):
    log = write_log(tmp_path, "2024-01-01 ERROR database connection failed\n2024-01-01 INFO server started\n")
    grouped = parse_log_file(log)
    assert "ERROR" in grouped
    assert len(grouped["ERROR"]) == 1
    assert "INFO" in grouped


def test_parse_log_warnings(tmp_path):
    log = write_log(tmp_path, "2024-01-01 WARNING memory low\n2024-01-01 WARN disk space low\n")
    grouped = parse_log_file(log)
    # Both WARN and WARNING should be captured
    warn_count = len(grouped.get("WARN", [])) + len(grouped.get("WARNING", []))
    assert warn_count == 2


def test_parse_log_unmatched(tmp_path):
    log = write_log(tmp_path, "This line has no level\nAnother unmatched line\n")
    grouped = parse_log_file(log)
    assert "UNMATCHED" in grouped
    assert len(grouped["UNMATCHED"]) == 2


def test_build_summary_contains_levels(tmp_path):
    log = write_log(tmp_path, "2024-01-01 ERROR crash\n2024-01-01 INFO boot\n")
    grouped = parse_log_file(log)
    summary = build_summary(grouped)
    assert "ERROR" in summary
    assert "INFO" in summary


def test_log_pattern_matches_various_formats():
    samples = [
        "2024-01-01T12:00:00 ERROR something failed",
        "ERROR: null pointer exception",
        "CRITICAL system meltdown detected",
        "[WARNING] disk almost full",
    ]
    for s in samples:
        assert LOG_PATTERN.search(s), f"Pattern did not match: {s}"
