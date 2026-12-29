#!/usr/bin/env python3
"""Retain immutable theme releases before rebuilding; add optional history links."""
import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

ID = re.compile(r'[a-z][a-z0-9-]*')
VERSION = re.compile(r'(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)')
DIGEST = re.compile(r'[0-9a-f]{64}')
EXTENSIONS = ('.png', '.webp', '.jpg', '.jpeg')


def safe_path(root, key):
    """Reject symlinks at every level, including dangling links and dist itself."""
    if not isinstance(key, str) or not key.startswith('dist/') or '\\' in key:
        raise ValueError('Invalid catalogue artifact path')
    parts = key.split('/')
    if any(part in ('', '.', '..') for part in parts):
        raise ValueError('Invalid catalogue artifact path')
    current = root
    for part in parts:
        current = current / part
        if current.is_symlink():
            raise ValueError(f'Symlink in artifact path: {key}')
    return current


def immutable(root, key, data):
    path = safe_path(root, key)
    if path.exists():
        if not path.is_file() or path.read_bytes() != data:
            raise ValueError(f'Published version cannot be overwritten: {key}; bump the theme version')
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    # Exclusive creation cannot replace a release written earlier in this run.
    with path.open('xb') as target:
        target.write(data)


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode()


def write_history(root, key, value):
    path = safe_path(root, key)
    path.parent.mkdir(parents=True, exist_ok=True)
    handle, temporary = tempfile.mkstemp(prefix='.history-', dir=path.parent)
    try:
        with os.fdopen(handle, 'wb') as output:
            output.write(json_bytes(value))
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def identity(entry):
    if not isinstance(entry, dict):
        raise ValueError('Invalid release entry')
    slug, version = entry.get('id'), entry.get('version')
    if not isinstance(slug, str) or not ID.fullmatch(slug) or not isinstance(version, str) or not VERSION.fullmatch(version):
        raise ValueError('Invalid release identity')
    return slug, version, f'dist/versions/{slug}/{version}'


def artifact_bytes(root, entry, archived=False):
    slug, _, prefix = identity(entry)
    packages = {f'{prefix}/theme.muqun-theme'}
    if not archived:
        packages.add(f'dist/{slug}.muqun-theme')
    if entry.get('package') not in packages:
        raise ValueError('Package path does not match release identity')
    data = safe_path(root, entry['package']).read_bytes()
    digest, size = entry.get('sha256'), entry.get('bytes')
    if (not isinstance(digest, str) or not DIGEST.fullmatch(digest) or
            type(size) is not int or size != len(data) or size <= 0 or hashlib.sha256(data).hexdigest() != digest):
        raise ValueError(f'Artifact does not match catalogue: {slug} {entry["version"]}')
    preview, image = entry.get('preview'), None
    if preview is not None:
        if not isinstance(preview, str):
            raise ValueError('Invalid preview path')
        suffix = Path(preview).suffix
        pinned = f'{prefix}/preview{suffix}'
        legacy = re.fullmatch(r'dist/previews/' + re.escape(slug) + r'(?:-[0-9a-f]{64})?\.(?:png|webp|jpg|jpeg)', preview)
        if suffix not in EXTENSIONS or (preview != pinned and (archived or not legacy)):
            raise ValueError('Preview path does not match release identity')
        image = safe_path(root, preview).read_bytes()
    return data, image


def archived_entries(root, slug):
    directory = safe_path(root, f'dist/versions/{slug}')
    if not directory.exists():
        return []
    rows = []
    for path in directory.iterdir():
        if path.name == 'index.json':
            safe_path(root, f'dist/versions/{slug}/index.json')
            continue
        if not VERSION.fullmatch(path.name) or not path.is_dir():
            raise ValueError(f'Unexpected archive entry: {slug}/{path.name}')
        key = f'dist/versions/{slug}/{path.name}/entry.json'
        metadata = safe_path(root, key)
        if metadata.stat().st_size > 256 * 1024:
            raise ValueError('Release metadata is too large')
        row = json.loads(metadata.read_text())
        row_slug, version, _ = identity(row)
        if row_slug != slug or version != path.name:
            raise ValueError('Archived metadata does not match its directory')
        artifact_bytes(root, row, archived=True)
        rows.append(row)
    if len(rows) > 512:
        raise ValueError('Theme history exceeds the supported version limit')
    rows.sort(key=lambda row: tuple(map(int, row['version'].split('.'))), reverse=True)
    return rows


def archive(root, catalogue, publish=False):
    root = root.resolve()
    if not isinstance(catalogue, dict) or catalogue.get('format') != 'muqun-themes-index' or not isinstance(catalogue.get('themes'), list):
        raise ValueError('Invalid theme catalogue')
    archive_root = safe_path(root, 'dist/versions')
    if archive_root.exists():
        # Refuse any existing symlink before a recursive upload can traverse it.
        for path in archive_root.rglob('*'):
            if path.is_symlink():
                raise ValueError('Symlink in archive tree')
    rows, seen = [], set()
    for original in catalogue['themes']:
        slug, version, prefix = identity(original)
        if slug in seen:
            raise ValueError(f'Duplicate theme in latest catalogue: {slug}')
        seen.add(slug)
        data, image = artifact_bytes(root, original)
        entry = {**original, 'package': f'{prefix}/theme.muqun-theme'}
        entry.pop('history', None)
        if image is not None:
            entry['preview'] = f'{prefix}/preview{Path(original["preview"]).suffix}'
        else:
            entry.pop('preview', None)
        versions = archived_entries(root, slug)
        saved = next((row for row in versions if row['version'] == version), None)
        if saved is not None:
            if any(saved.get(field) != entry.get(field) for field in ('sha256', 'bytes', 'package', 'preview')):
                raise ValueError(f'Published version cannot be overwritten: {slug} {version}; bump the theme version')
            # Dates and metadata stay attached to the original release.
            entry = saved
        safe_path(root, f'dist/versions/{slug}/index.json')
        immutable(root, entry['package'], data)
        if image is not None:
            immutable(root, entry['preview'], image)
        immutable(root, f'{prefix}/entry.json', json_bytes(entry))
        if saved is None:
            versions.append(entry)
        versions.sort(key=lambda row: tuple(map(int, row['version'].split('.'))), reverse=True)
        if len(versions) > 512:
            raise ValueError('Theme history exceeds the supported version limit')
        write_history(root, f'dist/versions/{slug}/index.json', {'format': 'muqun-themes-index', 'themes': versions})
        # Latest aliases remain compatible with released App and CLI readers.
        rows.append({**original, 'history': f'dist/versions/{slug}/index.json'})
    return {**catalogue, 'themes': rows} if publish else catalogue


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--index', default='index.json', type=Path)
    parser.add_argument('--publish', action='store_true')
    args = parser.parse_args()
    result = archive(Path.cwd(), json.loads(args.index.read_text()), args.publish)
    if args.publish:
        args.index.write_bytes(json_bytes(result))
    print(f'Archived {len(result["themes"])} immutable releases')
