#!/usr/bin/env python3
"""
Sync MD5 and SHA-256 checksums in every board's README.md / README_EN.md
to match the current firmware binaries on disk.

Usage:
    python tools/sync_readme_checksums.py
"""

from __future__ import annotations

import hashlib
import pathlib
import re

import audit_convergence as ac

ROOT = pathlib.Path(__file__).resolve().parent.parent

MD5_RE = re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{32}(?![0-9a-fA-F])")
SHA_RE = re.compile(r"(?<![0-9a-fA-F])[0-9a-f]{64}(?![0-9a-fA-F])")


def hash_file(path: pathlib.Path) -> tuple[str, str, int]:
    data = path.read_bytes()
    return hashlib.md5(data).hexdigest(), hashlib.sha256(data).hexdigest(), len(data)


def collect_board_files(bdir: pathlib.Path) -> dict[str, tuple[str, str, int]]:
    out: dict[str, tuple[str, str, int]] = {}
    for p in list(bdir.glob("*.ROM")) + list(bdir.glob("*_8M.bin")):
        if p.name.upper().startswith("BACKUP_"):
            continue
        out[p.name] = hash_file(p)
    src_dir = bdir / "src"
    if src_dir.is_dir():
        for src_efi in sorted(src_dir.glob("*.efi")):
            out[f"src/{src_efi.name}"] = hash_file(src_efi)
    return out


def sync_markdown(md_path: pathlib.Path, files: dict[str, tuple[str, str, int]]) -> int:
    text = md_path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    updated_lines = 0

    # Sort longest names first so e.g. TFZH_V3R_DEF_8M.bin matches before TFZH_V3R_8M.bin
    names = sorted(files.keys(), key=len, reverse=True)

    for idx, line in enumerate(lines):
        # Skip prose lines specifically documenting the first 8MB [:0x800000] IFD/ME slice hash
        if "[:0x800000]" in line:
            continue
        # Match markdown table rows or bullet lines referencing one of the tracked binaries
        matched_name = None
        for name in names:
            if f"`{name}`" in line or f"`**{name}**`" in line or f"**`{name}`**" in line:
                matched_name = name
                break
        if matched_name is None:
            continue

        md5_val, sha_val, sz = files[matched_name]
        new_line = MD5_RE.sub(md5_val, line)
        new_line = SHA_RE.sub(sha_val, new_line)
        # Also keep src/*.efi byte size accurate if present on table row
        if matched_name.startswith("src/") and matched_name.endswith(".efi"):
            new_line = re.sub(r"\b\d{1,2},\d{3}\b", f"{sz:,}", new_line)
        if new_line != line:
            lines[idx] = new_line
            updated_lines += 1

    if updated_lines:
        md_path.write_text("".join(lines), encoding="utf-8")
    return updated_lines


def main() -> int:
    bdirs = sorted(
        [d for d in ROOT.iterdir() if d.is_dir() and d.name not in ac.EXCLUDED_DIRS and list(d.glob("*_8M.bin"))],
        key=lambda p: p.name,
    )
    total_files = 0
    total_lines = 0
    for bdir in bdirs:
        files = collect_board_files(bdir)
        for md_name in ("README.md", "README_EN.md"):
            md_path = bdir / md_name
            if not md_path.exists():
                continue
            n = sync_markdown(md_path, files)
            if n:
                total_files += 1
                total_lines += n
                print(f"[SYNC] {md_path.relative_to(ROOT)}: {n} lines updated")
    print(f"\nSynced {total_lines} lines across {total_files} README files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
