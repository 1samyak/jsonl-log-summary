# JSONL Log Summary

Read a JSON Lines file and produce deterministic counts by level and service without printing message payloads. Useful in local debugging pipelines, no dependencies.

    python log_summary.py example.jsonl
    python -m unittest -v

The example is synthetic. Each nonblank line must be a JSON object with string keys `level` and `service`. Levels are normalized to lowercase (debug/info/warning/error/critical); service labels must be simple alphanumeric names with dots, hyphens or underscores. Invalid records are tallied, not echoed. Other fields are ignored.

Streaming reads keep memory proportional to unique labels. Service labels are still printed, so do not include sensitive information in them. This is a local count summary, not a live log pipeline or a privacy scrubber.

Python 3.10+. MIT licensed.
