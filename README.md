# JSONL Log Summary

Need to count which services produced errors without printing the log messages themselves? This script streams a local JSON Lines file and reports only the classification counts. It also makes malformed or blank records visible instead of dropping them silently.

```sh
python log_summary.py example.jsonl
```

The synthetic fixture prints:

```json
{
  "valid": 3,
  "malformed": 0,
  "blank": 0,
  "by_level": {"error": 1, "info": 2},
  "by_service": {"api": 2, "jobs": 1}
}
```

Each nonblank record must be a JSON object with string `level` and `service`. Levels are case-insensitive: debug, info, warning, error and critical. Service names may contain ASCII letters/digits, dots, underscores or hyphens (1–64 characters). The counters ignore other fields and never echo log messages or malformed rows. Service labels themselves still appear in the output, so avoid using secrets or private identifiers as labels. This is not a general privacy scrubber or a live ingestion pipeline.

Memory use grows with unique labels, not record count. Import `summarize(lines)` for an iterable of JSON lines. An unreadable file or invalid UTF-8 returns exit 2; malformed JSON records are counted but don't change exit status on an otherwise successful read.

## Test locally

Python 3.10+, no external packages.

```sh
python -m unittest -v
```

MIT licensed.
