"""Find the longest consecutive run of ISO calendar dates. Duplicates are ignored and the earliest tie wins."""
import argparse
import json
import sys


def transform(text):
    from datetime import date
    days = sorted(set(map(date.fromisoformat, text.split())))
    best = {"days":0, "start":None, "end":None}
    for i, day in enumerate(days):
        if not i or (day-days[i-1]).days != 1:
            start = day
        length = (day-start).days + 1
        if length > best["days"]:
            best = {"days":length, "start":str(start), "end":str(day)}
    return best


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=argparse.FileType("r", encoding="utf-8"),
                        default=sys.stdin, help="UTF-8 file (default: stdin)")
    args = parser.parse_args()
    try:
        result = transform(args.file.read())
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
