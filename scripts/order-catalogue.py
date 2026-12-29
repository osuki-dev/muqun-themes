#!/usr/bin/env python3
"""Attach stable publication dates and order the shared gallery newest first.

The CLI owns package generation and validation. This publishing step owns
catalogue chronology, so rebuilding a package never makes an old theme new.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
from pathlib import Path


def timestamp(value):
    if not isinstance(value, str):
        return None
    try:
        parsed = dt.datetime.fromisoformat(value.replace('Z', '+00:00'))
        return parsed.timestamp() if parsed.tzinfo else None
    except (ValueError, OverflowError):
        return None


def order_catalogue(root, catalogue, previous):
    dates = {row['id']: row.get('publishedAt') for row in previous.get('themes', [])}
    rows = []
    for entry in catalogue['themes']:
        identity = entry['id']
        if not re.fullmatch(r'[a-z][a-z0-9-]*', identity):
            raise ValueError(f'Invalid theme id: {identity}')
        published = dates.get(identity)
        if timestamp(published) is None:
            # First appearance on the publishing branch, including merge commits.
            history = subprocess.check_output([
                'git', 'log', '--first-parent', '--diff-filter=A', '--reverse',
                '--format=%cI', 'HEAD', '--', f'src/{identity}/theme.json',
            ], cwd=root, text=True).splitlines()
            if not history or timestamp(history[0]) is None:
                raise ValueError(f'Missing publication history for {identity}; fetch full history')
            published = history[0]
        rows.append({**entry, 'publishedAt': published})
    rows.sort(key=lambda row: (-timestamp(row['publishedAt']), row['id']))
    return {**catalogue, 'themes': rows}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index', type=Path, default=Path('index.json'))
    parser.add_argument('--previous', type=Path, default=Path('previous-index.json'))
    args = parser.parse_args()
    result = order_catalogue(
        Path.cwd(), json.loads(args.index.read_text()),
        json.loads(args.previous.read_text()) if args.previous.exists() else {},
    )
    args.index.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(f'Ordered {len(result["themes"])} themes by first publication, newest first')
