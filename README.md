# linux-psi

Summarize Linux pressure stall information by time window.

Pipe /proc/pressure/io, /proc/pressure/memory or /proc/pressure/cpu. Choose a 10, 60 or 300 second average.

## Try it

Requires Python 3.10+ with no third-party packages. Run from the downloaded repository.

```sh
python3 linux-psi.py 60 < example.txt
```

```text
some: 1.35% stalled over 60s
full: 0.02% stalled over 60s
```

Replace example.txt with your own input or pipe text to the script.

## JSON Lines

Write pressure windows as newline-delimited JSON for use in scripts. The default text output stays unchanged.

```sh
python3 linux-psi.py --jsonl 60 < example.txt
```

First output record

```json
{"kind": "some", "window_seconds": 60, "stalled_percent": 1.35}
```

## Test

Run `python3 test_cli.py` to check the command line examples.

## Input notes

Pressure averages must be finite percentages between 0 and 100. Invalid values now cause an error instead of a misleading report.
