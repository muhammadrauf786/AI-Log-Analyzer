"""
Day 003 - AI Log Analyzer
src/parser.py

Handles log parsing, masking PII, and extracting errors via Regex.
"""

import re
from typing import Dict, List, Tuple
from functools import wraps
import time

LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}[^\s]*)?\s*"
    r"(?P<level>ERROR|FATAL|EXCEPTION|WARN)(?:ING)?[\s:]+(?P<message>.+)",
    re.IGNORECASE,
)

# PII Patterns for basic masking
IPV4_PATTERN = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b")

def measure_time(func):
    """Decorator to measure execution time of parsing."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"[Timer] {func.__name__} took {end_time - start_time:.4f} seconds.")
        return result
    return wrapper

def mask_pii(text: str) -> str:
    """Scrub IP addresses and emails from the text."""
    text = IPV4_PATTERN.sub("[IP_REDACTED]", text)
    text = EMAIL_PATTERN.sub("[EMAIL_REDACTED]", text)
    return text

@measure_time
def extract_errors(log_lines: List[str]) -> Tuple[List[str], int]:
    """
    Parse a list of log lines, returning ONLY errors/warnings 
    (with PII masked) and the total number of lines processed.
    """
    errors = []
    for line in log_lines:
        line = line.rstrip()
        # Regex Pre-Filtering to save tokens
        if LOG_PATTERN.search(line):
            masked_line = mask_pii(line)
            errors.append(masked_line)
            
    return errors, len(log_lines)
