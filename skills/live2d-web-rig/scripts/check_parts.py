"""Validate a page with inline PNG layers or a local parts manifest without running page code."""
import argparse
import base64
import json
import re
import struct
import sys
import zlib
from pathlib import Path


def read_parts(path):
    text = path.read_text(encoding="utf-8-sig")
    if path.suffix.lower() in (".html", ".htm"):
        declaration = re.search(r"\bconst\s+layers\s*=\s*(?=\[)", text)
        if not declaration:
            raise ValueError("No const layers array found")
        parts, _ = json.JSONDecoder().raw_decode(text, declaration.end())
    else:
        parts = json.loads(text)
    if not isinstance(parts, list) or not parts:
        raise ValueError("Expected a nonempty array of parts")
    return parts


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Invalid PNG signature")
    pos, size, pixels = 8, None, False
    while pos + 12 <= len(data):
        n, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 8 + n
        if end + 4 > len(data):
            raise ValueError("Truncated PNG chunk")
        if zlib.crc32(data[pos + 4:end]) != struct.unpack_from(">I", data, end)[0]:
            raise ValueError("PNG chunk CRC mismatch")
        if size is None and kind != b"IHDR":
            raise ValueError("Missing PNG header")
        if kind == b"IHDR":
            if n != 13 or size is not None:
                raise ValueError("Invalid PNG header")
            size = struct.unpack_from(">II", data, pos + 8)
        if kind == b"IDAT" and n:
            pixels = True
        if kind == b"IEND":
            if n or not pixels or end + 4 != len(data):
                raise ValueError("Invalid PNG image data or end chunk")
            return size
        pos = end + 4
    raise ValueError("Missing PNG end chunk")


def check(part, root, seen, embedded_only):
    if not isinstance(part, dict):
        raise ValueError("Expected an object for each part")
    key = part.get("id")
    if not isinstance(key, str) or not re.fullmatch(r"[\w-]+", key):
        raise ValueError("Part IDs may contain only letters, digits, underscores, and hyphens")
    if key.casefold() in seen:
        raise ValueError("Duplicate ID or case-insensitive name collision")
    seen.add(key.casefold())
    if not isinstance(part.get("layer"), str) or not part["layer"].strip():
        raise ValueError("Missing layer group")
    for field in ("x", "y", "w", "h"):
        if type(part.get(field)) is not int or (field in ("w", "h") and part[field] <= 0):
            raise ValueError(f"Invalid pixel value for {field}")
    if "src" in part or embedded_only:
        prefix = "data:image/png;base64,"
        src = part.get("src")
        if not isinstance(src, str) or not src.startswith(prefix):
            raise ValueError("Expected an embedded PNG data URL")
        data = base64.b64decode(src[len(prefix):], validate=True)
    else:
        image = root / (key + ".png")
        if not image.is_file() or image.resolve().parent != root:
            raise ValueError("Missing PNG in the manifest directory")
        data = image.read_bytes()
    actual = png_size(data)
    expected = (part["w"], part["h"])
    if actual != expected:
        raise ValueError(f"Manifest size {expected} differs from PNG size {actual}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="index.html or manifest.json")
    path = parser.parse_args().file.resolve()
    try:
        parts = read_parts(path)
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    seen, errors = set(), 0
    for i, part in enumerate(parts):
        try:
            check(part, path.parent, seen, path.suffix.lower() in (".html", ".htm"))
        except (OSError, ValueError) as exc:
            key = str(part.get("id", "?"))[:80] if isinstance(part, dict) else "?"
            print(f"[{i}] {key!r}  {exc}", file=sys.stderr)
            errors += 1
    noun = "part" if len(parts) == 1 else "parts"
    print(f"Checked {len(parts)} {noun}, {errors} failed")
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
