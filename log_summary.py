"""Count JSON Lines log classifications without outputting log messages."""
import argparse
from collections import Counter
import json
import re

LEVELS = frozenset(("debug", "info", "warning", "error", "critical"))
SERVICE = re.compile(r"[A-Za-z0-9_.-]{1,64}\Z")


def summarize(lines):
    """Accept iterable of JSON lines; skip blanks and count malformed entries."""
    by_level, by_service = Counter(), Counter()
    valid = malformed = blank = 0
    for line in lines:
        if not line.strip():
            blank += 1
            continue
        try:
            row = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            malformed += 1
            continue
        if not isinstance(row, dict):
            malformed += 1
            continue
        level = row.get("level", "")
        service = row.get("service", "")
        if not isinstance(level, str) or not isinstance(service, str):
            malformed += 1
            continue
        level = level.lower()
        if level not in LEVELS or not SERVICE.fullmatch(service):
            malformed += 1
            continue
        valid += 1
        by_level[level] += 1
        by_service[service] += 1
    return {"valid": valid, "malformed": malformed, "blank": blank,
            "by_level": dict(sorted(by_level.items())),
            "by_service": dict(sorted(by_service.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    args = parser.parse_args()
    try:
        with open(args.file, encoding="utf-8") as stream:
            print(json.dumps(summarize(stream), indent=2))
    except (OSError, UnicodeDecodeError) as exc:
        parser.exit(2, f"input error: {exc}\n")


if __name__ == "__main__":
    main()
