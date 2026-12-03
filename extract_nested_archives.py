#!/usr/bin/env python3
"""Walk single-file ZIP layers offline without modifying the input archive."""
from __future__ import annotations

import argparse
import shutil
import stat
import tempfile
import zipfile
from pathlib import Path


def safe_member_basename(name: str) -> str:
    if not name or name in {'.', '..'} or any(c in name for c in '/\\:\x00'):
        raise ValueError(f'Unsafe member name: {name!r}')
    return name


def extract_chain(source: Path, output_dir: Path, max_layers: int = 5000,
                  max_member_bytes: int = 64 * 1024 * 1024,
                  max_total_bytes: int = 2 * 1024 * 1024 * 1024) -> Path:
    if min(max_layers, max_member_bytes, max_total_bytes) < 1:
        raise ValueError('Limits must be positive')
    source = source.resolve(strict=True)
    if not source.is_file() or not zipfile.is_zipfile(source):
        raise ValueError('Expected an input ZIP file')
    output_dir.mkdir(parents=True, exist_ok=True)
    output_dir = output_dir.resolve()
    total = 0
    with tempfile.TemporaryDirectory(prefix='.zip-walk-', dir=output_dir) as work:
        current = source
        for layer in range(1, max_layers + 1):
            with zipfile.ZipFile(current) as archive:
                members = [m for m in archive.infolist() if not m.is_dir()]
                if len(members) != 1:
                    raise ValueError(f'Layer {layer}: expected exactly one file')
                member = members[0]
                name = safe_member_basename(member.filename)
                mode = stat.S_IFMT(member.external_attr >> 16)
                if mode not in (0, stat.S_IFREG):
                    raise ValueError('Non-regular archive member')
                if member.file_size > max_member_bytes or total + member.file_size > max_total_bytes:
                    raise ValueError('Extraction size limit exceeded')
                next_file = Path(work) / f'layer-{layer % 2}'
                written = 0
                with archive.open(member) as reader, next_file.open('wb') as writer:
                    while chunk := reader.read(64 * 1024):
                        written += len(chunk)
                        if written > max_member_bytes or total + written > max_total_bytes:
                            raise ValueError('Extraction size limit exceeded')
                        writer.write(chunk)
                total += written
            if not zipfile.is_zipfile(next_file):
                destination = output_dir / name
                # Exclusive creation prevents overwriting existing files or following symlinks.
                with destination.open('xb') as writer, next_file.open('rb') as reader:
                    shutil.copyfileobj(reader, writer)
                print(f'Finished after {layer} ZIP layer(s): {destination}')
                return destination
            current = next_file
    raise RuntimeError(f'Stopped after {max_layers} layers')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('archive', type=Path)
    parser.add_argument('--output-dir', type=Path, default=Path('work'))
    parser.add_argument('--max-layers', type=int, default=5000)
    parser.add_argument('--max-member-bytes', type=int, default=64 * 1024 * 1024)
    parser.add_argument('--max-total-bytes', type=int, default=2 * 1024 * 1024 * 1024)
    args = parser.parse_args()
    try:
        extract_chain(args.archive, args.output_dir, args.max_layers,
                      args.max_member_bytes, args.max_total_bytes)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError, NotImplementedError) as exc:
        parser.exit(1, f'error: {exc}\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
