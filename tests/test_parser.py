import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from parser import mask_pii, extract_errors

def test_mask_pii():
    text = "Error connected from 192.168.1.1 and user admin@example.com"
    masked = mask_pii(text)
    assert "192.168.1.1" not in masked
    assert "[IP_REDACTED]" in masked
    assert "admin@example.com" not in masked
    assert "[EMAIL_REDACTED]" in masked

def test_extract_errors():
    lines = [
        "2023-10-01 INFO Everything is fine",
        "2023-10-01 ERROR Failed to connect to DB at 10.0.0.1",
        "2023-10-01 FATAL Server crashed",
        "Just some random text",
        "WARN Disk space low"
    ]
    
    errors, total = extract_errors(lines)
    assert total == 5
    assert len(errors) == 3
    assert "[IP_REDACTED]" in errors[0]
    assert "FATAL" in errors[1]
    assert "WARN" in errors[2]
