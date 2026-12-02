#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — make.fun entry.

Writes one AI-generated kitten picture (kitten.jpg, bundled beside this
script) to /output/entry.png, after validating it against the competition
gate: a whole JPEG or PNG, at most 1 MiB, at most 1024x1024 pixels.

Standard library only. Exit codes:
  0  success
  2  source image missing
  3  source image too large (> 1 MiB)
  4  not a JPEG or PNG (magic bytes)
  5  dimensions unreadable or over 1024x1024
  6  cannot create /output
  7  copy failed or sha256 of the copy does not match the source
"""

import hashlib
import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.jpg")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024

EXIT_OK = 0
EXIT_MISSING = 2
EXIT_TOO_LARGE = 3
EXIT_BAD_MAGIC = 4
EXIT_BAD_DIMENSIONS = 5
EXIT_OUTPUT_DIR = 6
EXIT_COPY_FAILED = 7


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(data):
    """Return (width, height) of a PNG from its IHDR chunk, else None.

    A truncated or corrupt header, or zero dimensions, yields None so the
    caller fails cleanly with exit 5 instead of a struct.error traceback.
    """
    if len(data) < 24 or data[12:16] != b"IHDR":
        return None
    try:
        width, height = struct.unpack(">II", data[16:24])
    except struct.error:
        return None
    if width == 0 or height == 0:
        return None
    return width, height


def jpeg_dimensions(data):
    """Return (width, height) of a JPEG from its first SOF marker, else None.

    Every struct.unpack is bounds-checked first and wrapped in try/except,
    so a truncated or corrupt file yields None (caller exits 5) instead of
    a struct.error traceback. Zero dimensions are also rejected (None).
    """
    index = 2
    while index + 9 < len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            if index + 9 > len(data):
                return None
            try:
                height, width = struct.unpack(">HH", data[index + 5:index + 9])
            except struct.error:
                return None
            if width == 0 or height == 0:
                return None
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD9:
            index += 2
            continue
        if index + 4 > len(data):
            return None
        try:
            segment_length = struct.unpack(">H", data[index + 2:index + 4])[0]
        except struct.error:
            return None
        index += 2 + segment_length
    return None


def main():
    if not os.path.isfile(SOURCE):
        print(f"error: source image not found: {SOURCE}", file=sys.stderr)
        return EXIT_MISSING

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"error: source image is {size} bytes, over the "
              f"{MAX_BYTES} byte limit", file=sys.stderr)
        return EXIT_TOO_LARGE

    with open(SOURCE, "rb") as handle:
        head = handle.read(32)
    if head[:8] == b"\x89PNG\r\n\x1a\n":
        kind = "png"
    elif head[:3] == b"\xff\xd8\xff":
        kind = "jpeg"
    else:
        print("error: source image is neither JPEG nor PNG (magic bytes)",
              file=sys.stderr)
        return EXIT_BAD_MAGIC

    with open(SOURCE, "rb") as handle:
        data = handle.read()

    dimensions = (png_dimensions(data) if kind == "png"
                  else jpeg_dimensions(data))
    if dimensions is None:
        print(f"error: could not read {kind} dimensions", file=sys.stderr)
        return EXIT_BAD_DIMENSIONS
    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print(f"error: image is {width}x{height}, over the "
              f"{MAX_DIMENSION}x{MAX_DIMENSION} limit", file=sys.stderr)
        return EXIT_BAD_DIMENSIONS

    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create {OUTPUT_DIR}: {exc}", file=sys.stderr)
        return EXIT_OUTPUT_DIR

    try:
        shutil.copyfile(SOURCE, OUTPUT_PATH)
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError as exc:
        print(f"error: copy to {OUTPUT_PATH} failed: {exc}", file=sys.stderr)
        return EXIT_COPY_FAILED

    source_hash = sha256_file(SOURCE)
    output_hash = sha256_file(OUTPUT_PATH)
    if source_hash != output_hash:
        print("error: sha256 of the copy does not match the source",
              file=sys.stderr)
        return EXIT_COPY_FAILED

    print(f"wrote {OUTPUT_PATH}: {kind} {width}x{height}, {size} bytes, "
          f"sha256 {output_hash}")
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
