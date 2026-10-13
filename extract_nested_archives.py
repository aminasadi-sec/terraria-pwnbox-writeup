#!/usr/bin/env python3
"""Safely walk a CTF-provided chain of single-file ZIP archives.

Usage:
    python3 scripts/extract_nested_archives.py ~/Downloads/flag.zip --output-dir ./work

The script reads one non-directory member per archive and writes the member's
basename into the output directory. It does not extract arbitrary archive paths.
Use only with archives you are authorized to analyze.
"""

from __future__ import annotations

import argparse
import zipfile
from pathlib import Path, PurePosixPath


def safe_member_basename(name: str) -> str:
    """Return a safe basename; reject absolute paths and traversal layouts."""
    normalized = name.replace("\\", "/")
    member_path = PurePosixPath(normalized)
    if member_path.is_absolute() or ".." in member_path.parts:
        raise ValueError(f"Unsafe archive member path: {name!r}")
    if len(member_path.parts) != 1 or not member_path.name:
        raise ValueError(f"Expected a single filename, got: {name!r}")
    return member_path.name


def extract_chain(source: Path, output_dir: Path, max_layers: int) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    current = source.resolve()
    if not current.is_file():
        raise FileNotFoundError(f"Input archive not found: {current}")

    # Copy the source into the work directory before modifying anything.
    if current.parent != output_dir.resolve():
        copied = output_dir.resolve() / current.name
        copied.write_bytes(current.read_bytes())
        current = copied

    for layer in range(1, max_layers + 1):
        if not zipfile.is_zipfile(current):
            print(f"Finished after {layer - 1} ZIP layer(s).")
            print(f"Final file: {current}")
            return current

        with zipfile.ZipFile(current) as archive:
            members = [entry for entry in archive.infolist() if not entry.is_dir()]
            if len(members) != 1:
                raise ValueError(
                    f"Layer {layer} contained {len(members)} files; expected exactly one."
                )
            member = members[0]
            output_name = safe_member_basename(member.filename)
            contents = archive.read(member)

        destination = output_dir.resolve() / output_name
        temporary = output_dir.resolve() / f".layer-{layer}.tmp"
        temporary.write_bytes(contents)
        current.unlink(missing_ok=True)
        temporary.replace(destination)
        current = destination
        print(f"Layer {layer}: {current.name}")

    raise RuntimeError(f"Stopped after the configured limit of {max_layers} layers.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="Path to the initial ZIP archive")
    parser.add_argument("--output-dir", type=Path, default=Path("work"))
    parser.add_argument("--max-layers", type=int, default=5000)
    args = parser.parse_args()

    if args.max_layers < 1:
        parser.error("--max-layers must be at least 1")

    try:
        extract_chain(args.archive, args.output_dir, args.max_layers)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        parser.exit(1, f"error: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
