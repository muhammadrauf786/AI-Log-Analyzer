# AI Log Analyzer: Logs to Root Cause, Honest Limits

A small Python sketch: regex-filter ERROR, FATAL, EXCEPTION and WARN lines from a log file, mask IPv4 addresses and emails, send the last fifty matches to a model, and save a Markdown root cause report. Read the limits before trusting it on call.

Write-up with honest limits: https://muhammadrauf.com/ai-log-analyzer-root-cause/

## Honest scope

- Credit: local filtering before upload, masking before the model call, last-fifty cap, temperature 0.2, missing file and clean log exit honestly, missing key exits with failure, all verified.
- One regex decides: bracketed levels, CRITICAL, JSON level fields and Nginx 500 lines extract nothing, verified. INFO lines mentioning ERROR and a word containing error are extracted as errors, verified. No grouping, counting or deduplication, repeats crowd out distinct failures.
- Stack trace continuation lines are dropped, verified, so the model gets the exception headline without frames, then is asked for the exact failing module. No context window.
- Masking covers IPv4 and email only. Passwords, tokens, bearer headers, phone numbers, IPv6, card numbers, national identifiers, usernames and home paths survive, verified. Invalid addresses and version strings are masked, long email domains survive, verified. No upload warning or payload preview.
- Fifty lines is not a size cap: fifty long lines produced a prompt over 250,000 characters, verified. Dropped matches and covered time range are never disclosed. Whole file loaded into memory, decode errors silently ignored, extra arguments ignored.
- Provider failure crashes with no report, verified. Empty reply writes an empty report under a success banner, verified. Missing reply content crashes, verified. Log text is unfenced prompt input, verified. Fixed report filename silently overwrites.
- Old README documented a nonexistent script, stats-only and output flags and a severity rating, none of which exist. Licence was empty, now MIT holder Muhammad Rauf. One test file imports a nonexistent module, verified. The ignore file had a leading space before the environment filename, now fixed.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Log-Analyzer.git
cd AI-Log-Analyzer
pip install -r requirements.txt
python -m src app.log
```

Set OPENAI_API_KEY in the environment or a local .env file. Matched log lines are uploaded to the model provider after IPv4 and email masking only, so confirm your data policy allows it and check lines for secrets first.

## Testing

Checked 28 December 2026. All six Python files compile. Parsing and masking exercised directly, analysis with model and environment libraries stubbed: thirteen of twenty-three sample lines extracted, bracketed, CRITICAL, JSON and Nginx lines missed, INFO lines mentioning ERROR kept, traceback frames dropped, secrets surviving masking, fifty long lines over 250,000 prompt characters, missing key failure exit, provider crash, empty reply, missing content crash, unfenced instruction line. Two parser tests pass directly. The other test file imports a nonexistent module, suite not run as a suite, pytest not installed. No live model call, no real log touched.

## Build order

1. Parse bracketed, CRITICAL, JSON and Nginx formats with anchored levels.
2. Group multiline stack traces and repeated failures with counts and times.
3. Widen masking, preview payload, ask before upload.
4. Cap characters, disclose drops, stream the file, validate arguments.
5. Guard the model call and save a local fallback report on failure.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
