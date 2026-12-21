#!/usr/bin/env python3
"""Summarize Linux pressure stall information by time window"""
import json
import sys

jsonl = sys.argv[1:2] == ['--jsonl']
if jsonl:
    del sys.argv[1]

if sys.argv[1:] in (["-h"], ["--help"]):
    print("Usage: python3 linux-psi.py [--jsonl] [10|60|300]")
    print(__doc__)
    print('Use --jsonl first for one JSON object per result.')
    print('Pipe /proc/pressure/io, /proc/pressure/memory or /proc/pressure/cpu. Choose a 10, 60 or 300 second average. Default: 10 seconds.')
    print('Example: python3 linux-psi.py 60 < example.txt')
    sys.exit(0)

window = sys.argv[1] if len(sys.argv)>1 else '10'
if window not in ('10','60','300'):
    sys.exit('Choose 10, 60 or 300 seconds')
for line in sys.stdin:
    if not line.strip():
        continue
    kind, *parts = line.split()
    values = {}
    for part in parts:
        key, sep, value = part.partition('=')
        if not sep or not key or not value or key in values:
            sys.exit(f'Invalid pressure field: {part}')
        values[key] = value
    if 'avg'+window not in values:
        sys.exit('Missing pressure average')
    try:
        average = float(values['avg'+window])
    except ValueError:
        sys.exit('Expected a numeric pressure average')
    if not 0 <= average <= 100:
        sys.exit('Pressure average must be between 0 and 100')
    if jsonl:
        print(json.dumps({
            'kind': kind,
            'window_seconds': int(window),
            'stalled_percent': average,
        }, allow_nan=False))
    else:
        print(f'{kind}: {average:.2f}% stalled over {window}s')
