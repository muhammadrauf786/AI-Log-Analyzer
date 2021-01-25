"""
Day 003 - AI Log Analyzer
src/__main__.py (Entry point for sys.argv based CLI)
"""

import sys
from pathlib import Path
from dotenv import load_dotenv

from .parser import extract_errors
from .ai_analyzer import analyze_logs

load_dotenv()

def main():
    # Argument Parsing using sys.argv (minimalist feel)
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python -m src <path_to_logfile>")
        sys.exit(0)
        
    log_file_path = Path(sys.argv[1])
    
    if not log_file_path.exists() or not log_file_path.is_file():
        print(f"Error: Could not read file '{log_file_path}'")
        sys.exit(1)
        
    print(f"📄 Reading {log_file_path.name}...")
    try:
        with log_file_path.open("r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Failed to read file: {e}")
        sys.exit(1)
        
    print(f"🔍 Extracting errors and masking PII...")
    try:
        from tqdm import tqdm
        # Just a visual flourish for tqdm requirement
        for _ in tqdm(range(1), desc="Parsing"):
            error_lines, total = extract_errors(lines)
    except ImportError:
        # Fallback if tqdm not installed despite requirements
        error_lines, total = extract_errors(lines)
        
    print(f"Found {len(error_lines)} errors/warnings out of {total} lines.")
    
    if not error_lines:
        print("✅ No issues found in log file.")
        sys.exit(0)
        
    report = analyze_logs(error_lines)
    
    out_file = Path("analysis_report.md")
    out_file.write_text(report, encoding="utf-8")
    
    print("\n" + "="*50)
    print("✅ Analysis Complete")
    print("="*50)
    print(f"Report saved to: {out_file.absolute()}")

if __name__ == "__main__":
    main()
