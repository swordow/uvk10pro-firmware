#!/usr/bin/env python3
"""Apply a self-verifying K10P binary delta patch to an official UV-K10 Pro 8.01.49 .bin file."""
from __future__ import annotations

import argparse
import hashlib
import lzma
import os
from pathlib import Path
import struct
import sys
import tempfile

MAGIC = b"K10P"
VERSION = 1
HEADER_FMT = "<4sIII32s32s20s"
HEADER_SIZE = struct.calcsize(HEADER_FMT)
MAX_IMAGE_SIZE = 16 * 1024 * 1024
MAX_PATCH_SIZE = 16 * 1024 * 1024
LZMA_MEMLIMIT = 16 * 1024 * 1024
DEFAULT_PATCH = "firmware-uvk10pro-8.01.49x4.0.patch"
DEFAULT_OUTPUT = "firmware-uvk10pro-8.01.49x4.0.bin"


def _same_path(a: Path, b: Path) -> bool:
    try:
        if a.resolve() == b.resolve():
            return True
    except OSError:
        pass
    try:
        if a.exists() and b.exists() and os.path.samefile(a, b):
            return True
    except OSError:
        pass
    return False


def _read_regular_file(path: Path, label: str, max_size: int) -> bytes:
    try:
        if not path.exists():
            raise SystemExit(f"{label} does not exist: {path}")
        if path.is_dir() or not path.is_file():
            raise SystemExit(f"{label} is not a regular file: {path}")
        size = path.stat().st_size
        if size > max_size:
            raise SystemExit(f"{label} exceeds maximum supported size ({size} > {max_size} bytes): {path}")
        return path.read_bytes()
    except OSError as exc:
        raise SystemExit(f"Failed to read {label} ({path}): {exc}") from None


def _write_atomic(out_path: Path, data: bytes) -> None:
    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=out_path.parent,
            prefix=f".{out_path.name}.",
            suffix=".tmp",
            delete=False,
        ) as tmp:
            tmp_path = Path(tmp.name)
            tmp.write(data)
            tmp.flush()
        os.replace(tmp_path, out_path)
        tmp_path = None
    except OSError as exc:
        raise SystemExit(f"Failed to write output file ({out_path}): {exc}") from None
    finally:
        if tmp_path is not None:
            try:
                tmp_path.unlink()
            except OSError:
                pass


def apply_patch(orig_path: Path, patch_path: Path, out_path: Path) -> None:
    if out_path.exists() and out_path.is_dir():
        raise SystemExit(f"Output path is an existing directory: {out_path}")
    if not out_path.parent.is_dir():
        raise SystemExit(f"Output parent directory does not exist: {out_path.parent}")
    if _same_path(out_path, orig_path):
        raise SystemExit(f"Refusing to overwrite input official firmware file: {out_path}")
    if _same_path(out_path, patch_path):
        raise SystemExit(f"Refusing to overwrite patch file: {out_path}")

    patch_blob = _read_regular_file(patch_path, "Patch file", MAX_PATCH_SIZE)
    if len(patch_blob) <= HEADER_SIZE:
        raise SystemExit(f"Invalid patch file (too short): {patch_path}")

    magic, ver, orig_len, target_len, orig_sha256, target_sha256, target_sha1 = struct.unpack_from(
        HEADER_FMT, patch_blob, 0
    )
    if magic != MAGIC or ver != VERSION:
        raise SystemExit(f"Unsupported patch header in {patch_path}")
    if orig_len == 0 or orig_len > MAX_IMAGE_SIZE or target_len == 0 or target_len > MAX_IMAGE_SIZE:
        raise SystemExit(
            f"Invalid lengths in patch header (orig_len={orig_len}, target_len={target_len})"
        )

    orig = _read_regular_file(orig_path, "Input official firmware", MAX_IMAGE_SIZE)
    actual_orig_sha256 = hashlib.sha256(orig).digest()
    actual_orig_sha1 = hashlib.sha1(orig).hexdigest()
    if len(orig) != orig_len or actual_orig_sha256 != orig_sha256:
        raise SystemExit(
            "Input file does not match the required official 8.01.49 firmware.\n"
            f"  Expected size:    {orig_len} bytes\n"
            f"  Actual size:      {len(orig)} bytes\n"
            f"  Expected SHA-256: {orig_sha256.hex()}\n"
            f"  Actual SHA-256:   {actual_orig_sha256.hex()}\n"
            f"  Actual SHA-1:     {actual_orig_sha1}"
        )

    dec = lzma.LZMADecompressor(format=lzma.FORMAT_XZ, memlimit=LZMA_MEMLIMIT)
    try:
        delta = dec.decompress(patch_blob[HEADER_SIZE:], max_length=target_len + 1)
    except lzma.LZMAError as exc:
        raise SystemExit(f"Corrupt or unsupported LZMA patch payload: {exc}") from None

    if not dec.eof or dec.unused_data or len(delta) != target_len:
        raise SystemExit(
            "Corrupt patch payload: truncated stream, trailing data, or unexpected delta length "
            f"(eof={dec.eof}, trailing={len(dec.unused_data)}, got={len(delta)}, expected={target_len})"
        )

    padded = orig.ljust(target_len, b"\x00")[:target_len]
    target = bytes(a ^ b for a, b in zip(padded, delta))

    actual_target_sha256 = hashlib.sha256(target).digest()
    actual_target_sha1 = hashlib.sha1(target).digest()
    if (
        len(target) != target_len
        or actual_target_sha256 != target_sha256
        or actual_target_sha1 != target_sha1
    ):
        raise SystemExit(
            "Output checksum mismatch after patching; refusing to write output.\n"
            f"  Expected size:    {target_len} bytes\n"
            f"  Actual size:      {len(target)} bytes\n"
            f"  Expected SHA-1:   {target_sha1.hex()}\n"
            f"  Actual SHA-1:     {actual_target_sha1.hex()}\n"
            f"  Expected SHA-256: {target_sha256.hex()}\n"
            f"  Actual SHA-256:   {actual_target_sha256.hex()}"
        )

    _write_atomic(out_path, target)
    print(f"Patched firmware written: {out_path}")
    print(f"Size:    {len(target)} bytes")
    print(f"SHA-1:   {actual_target_sha1.hex()}")
    print(f"SHA-256: {actual_target_sha256.hex()}")


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Synthesize custom UV-K10 Pro 8.01.49x4.0 firmware from an official 8.01.49 .bin and binary delta patch."
    )
    parser.add_argument(
        "official_bin",
        type=Path,
        help="Path to your legitimately obtained official UV-K10 Pro 8.01.49 firmware .bin",
    )
    parser.add_argument(
        "-p",
        "--patch",
        type=Path,
        default=script_dir / DEFAULT_PATCH,
        help=f"Path to .patch file (default: {DEFAULT_PATCH})",
    )
    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        default=Path(DEFAULT_OUTPUT),
        help=f"Output firmware path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args()
    apply_patch(args.official_bin, args.patch, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
