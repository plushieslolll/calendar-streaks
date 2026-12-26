# calendar-streaks

Find the longest consecutive run of ISO calendar dates. Duplicates are ignored and the earliest tie wins.

Requires Python 3.10+ and uses only the standard library. Reads one UTF-8 file or standard input into memory. No network requests or input file changes.

## Try it

```sh
python3 main.py example.txt
python3 main.py < example.txt
```

### Sample input

```text
2026-01-02
2026-01-01
2026-01-04
```

### JSON output

```json
{
  "days": 2,
  "start": "2026-01-01",
  "end": "2026-01-02"
}
```

Run the tests from this directory with `python3 -m unittest`. Use `python3 main.py --help` for CLI options.
