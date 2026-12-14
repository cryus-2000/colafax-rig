"""Check a COLAFAX page or local part manifest without executing the page."""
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
            raise ValueError("未找到 const layers 数组")
        parts, _ = json.JSONDecoder().raw_decode(text, declaration.end())
    else:
        parts = json.loads(text)
    if not isinstance(parts, list) or not parts:
        raise ValueError("需要非空的裁片数组")
    return parts


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("PNG 签名错误")
    pos, size, pixels = 8, None, False
    while pos + 12 <= len(data):
        n, kind = struct.unpack_from(">I4s", data, pos)
        end = pos + 8 + n
        if end + 4 > len(data):
            raise ValueError("PNG 数据块被截断")
        if zlib.crc32(data[pos + 4:end]) != struct.unpack_from(">I", data, end)[0]:
            raise ValueError("PNG 数据块 CRC 不匹配")
        if size is None and kind != b"IHDR":
            raise ValueError("缺少 PNG 文件头")
        if kind == b"IHDR":
            if n != 13 or size is not None:
                raise ValueError("PNG 文件头异常")
            size = struct.unpack_from(">II", data, pos + 8)
        if kind == b"IDAT" and n:
            pixels = True
        if kind == b"IEND":
            if n or not pixels or end + 4 != len(data):
                raise ValueError("PNG 图像数据或结束块异常")
            return size
        pos = end + 4
    raise ValueError("PNG 缺少结束块")


def check(part, root, seen, embedded_only):
    if not isinstance(part, dict):
        raise ValueError("条目应为对象")
    key = part.get("id")
    if not isinstance(key, str) or not re.fullmatch(r"[\w-]+", key):
        raise ValueError("id 仅支持字母、数字、下划线与连字符")
    if key.casefold() in seen:
        raise ValueError("id 重复或存在大小写冲突")
    seen.add(key.casefold())
    if not isinstance(part.get("layer"), str) or not part["layer"].strip():
        raise ValueError("缺少分组 layer")
    for field in ("x", "y", "w", "h"):
        if type(part.get(field)) is not int or (field in ("w", "h") and part[field] <= 0):
            raise ValueError(f"无效的像素参数 {field}")
    if "src" in part or embedded_only:
        prefix = "data:image/png;base64,"
        src = part.get("src")
        if not isinstance(src, str) or not src.startswith(prefix):
            raise ValueError("需要内嵌 PNG data URL")
        data = base64.b64decode(src[len(prefix):], validate=True)
    else:
        image = root / (key + ".png")
        if not image.is_file() or image.resolve().parent != root:
            raise ValueError("缺少同目录 PNG")
        data = image.read_bytes()
    actual = png_size(data)
    expected = (part["w"], part["h"])
    if actual != expected:
        raise ValueError(f"清单尺寸 {expected} 与 PNG 尺寸 {actual} 不同")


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
    print(f"检查 {len(parts)} 个裁片，异常 {errors} 个")
    return int(errors > 0)


if __name__ == "__main__":
    sys.exit(main())
