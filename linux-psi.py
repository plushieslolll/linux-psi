#!/usr/bin/env python3
"""Summarize Linux pressure stall information by time window"""
import sys
window = sys.argv[1] if len(sys.argv)>1 else '10'
if window not in ('10','60','300'):
    sys.exit('Choose 10, 60 or 300 seconds')
for line in sys.stdin:
    if not line.strip():
        continue
    kind, *parts = line.split()
    values = dict(p.split('=',1) for p in parts)
    if 'avg'+window not in values:
        sys.exit('Missing pressure average')
    try:
        average = float(values['avg'+window])
    except ValueError:
        sys.exit('Expected a numeric pressure average')
    if not 0 <= average <= 100:
        sys.exit('Pressure average must be between 0 and 100')
    print(f'{kind}: {average:.2f}% stalled over {window}s')
