# 𒈠𒉡𒌝
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
ZERO = "𒑱"
MAX_COMPONENT = 215999
GROUPS = (
    (36000, ("", "𒐬", "𒐭", "𒐮", "𒐰", "𒐱")),
    (3600, ("", "𒊹", "𒐣", "𒐤", "𒐦", "𒐧", "𒐨", "𒐩", "𒐪", "𒐫")),
    (600, ("", "𒐞", "𒐟", "𒐠", "𒐡", "𒐢")),
    (60, ("", "𒐕", "𒐖", "𒐗", "𒐘", "𒐙", "𒐚", "𒐛", "𒐜", "𒐝")),
    (10, ("", "𒌋", "𒌋𒌋", "𒌍", "𒐏", "𒐐")),
    (1, ("", "𒁹", "𒈫", "𒐈", "𒐉", "𒐊", "𒐋", "𒐌", "𒐍", "𒐎")),
)


def numeral(number: int) -> str:
    if type(number) is not int or not 0 <= number <= MAX_COMPONENT:
        raise ValueError(f"𒈬: {number!r}; 0..{MAX_COMPONENT}")
    if number == 0:
        return ZERO
    output = []
    for place, glyphs in GROUPS:
        digit, number = divmod(number, place)
        output.append(glyphs[digit])
    return "".join(output)


def parse_numeral(text: str) -> int:
    if text == ZERO:
        return 0
    if not text or ZERO in text:
        raise ValueError(f"𒈬: {text!r}")
    original = text
    total = 0
    for place, glyphs in GROUPS:
        for digit, glyph in sorted(enumerate(glyphs[1:], 1),
                                   key=lambda item: len(item[1]), reverse=True):
            if text.startswith(glyph):
                total += digit * place
                text = text[len(glyph):]
                break
    if text or numeral(total) != original:
        raise ValueError(f"𒈬: {original!r}")
    return total


def format_version(version: tuple[int, int, int]) -> str:
    if len(version) != 3:
        raise ValueError("𒈬: 𒐈")
    return ".".join(map(numeral, version))


def parse_version(text: str) -> tuple[int, int, int]:
    parts = text.split(".")
    if len(parts) != 3:
        raise ValueError(f"𒈬: {text!r}")
    major, minor, patch = map(parse_numeral, parts)
    return major, minor, patch


def read_version(path: Path = ROOT / "VERSION.json") -> tuple[int, int, int]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict) or set(value) != {"major", "minor", "patch"}:
        raise ValueError(f"𒁾: {path}")
    parts = tuple(value[key] for key in ("major", "minor", "patch"))
    format_version(parts)
    return parts


def sync_metadata(root: Path = ROOT) -> None:
    version = format_version(read_version(root / "VERSION.json"))
    changes = []
    for name, prefix in (("enmerkar.schema.yaml", "  "),
                         ("enmerkar_symbols.dict.yaml", "")):
        path = root / "rime" / name
        text, count = re.subn(
            rf"(?m)^{prefix}version:.*$",
            f'{prefix}version: "{version}"', path.read_text(encoding="utf-8"))
        if count != 1:
            raise ValueError(f"Expected exactly one version field: {path}")
        changes.append((path, text))
    for path, text in changes:
        path.write_text(text, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="𒁾𒊭𒊭𒉺𒊑𒅎.")
    sub = parser.add_subparsers(dest="action")
    sub.add_parser("show")
    sub.add_parser("sync")
    enc = sub.add_parser("encode")
    enc.add_argument("version")
    dec = sub.add_parser("decode")
    dec.add_argument("version")
    args = parser.parse_args()
    if args.action == "sync":
        sync_metadata()
        print(format_version(read_version()))
    elif args.action == "encode":
        if not re.fullmatch(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", args.version):
            parser.error("𒈬")
        print(format_version(tuple(map(int, args.version.split(".")))))
    elif args.action == "decode":
        print(".".join(map(str, parse_version(args.version))))
    else:
        print(format_version(read_version()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
