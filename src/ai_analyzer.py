"""
Day 003 - AI Log Analyzer
src/ai_analyzer.py

Uses OpenAI to summarize extracted errors and recommend fixes.
"""

import os
import sys
import openai

def analyze_logs(error_lines: list[str]) -> str:
    """Send up to 50 error lines to OpenAI for root cause analysis."""
    
    # Token Limits protection
    if len(error_lines) > 50:
        error_lines = error_lines[-50:]
        
    if not error_lines:
        return "No errors found to analyze."
        
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    log_content = "\n".join(error_lines)
    
    prompt = (
        "You are an expert system administrator and DevOps engineer.\n"
        "I have extracted the following error and warning logs from a server/application.\n\n"
        f"{log_content}\n\n"
        "Please provide a structured Root Cause Analysis with:\n"
        "1. A brief summary of the errors.\n"
        "2. The likely root cause (or exact failing module).\n"
        "3. Actionable fixes in plain English."
    )
    
    print("🤖 Sending data to OpenAI for analysis...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful log analysis assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
        max_tokens=1000,
    )
    
    return response.choices[0].message.content.strip()
