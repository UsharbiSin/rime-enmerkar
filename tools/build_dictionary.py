# 𒁾𒊭𒅆𒀉𒊑𒅎.
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import re
import stat
import tempfile
import unicodedata
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

from tools.version import ROOT, format_version, read_version

OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
NAMESPACE = "{http://oracc.org/ns/sl/1.0}"
MAX_XML_BYTES = 32 * 1024 * 1024
SUBSCRIPTS = str.maketrans("₀₁₂₃₄₅₆₇₈₉ₓ", "0123456789v")
READING_KEYS = str.maketrans({"ḫ":"h", "ṣ":"c", "ṭ":"x", "š":"f",
                            "ŋ":"j", "ʾ":",", "ś":"o"})
SAFE_CODE = re.compile(r"[a-z0-9,]+\Z")
DIGIT_NAMES = ("zero", "one", "two", "three", "four", "five",
               "six", "seven", "eight", "nine")


@dataclass(frozen=True)
class Extraction:
    entries: tuple[tuple[str, str], ...]
    statistics: dict[str, int]


def clean_to_safe_ascii(value: str) -> str:
    value = unicodedata.normalize("NFC", value).lower()
    value = value.translate(READING_KEYS).translate(SUBSCRIPTS)
    value = unicodedata.normalize("NFKD", value)
    return re.sub(r"[^a-z0-9,]", "", value)


def numeric_reading_alias(value: str) -> str | None:
    if not re.fullmatch(r"[0-9]+(?:/[0-9]+)?", value):
        return None
    return "n" + "".join("over" if char == "/" else DIGIT_NAMES[int(char)]
                         for char in value)


def valid_sign(text: str) -> bool:
    return bool(text) and all(
        (0x12000 <= ord(c) <= 0x123FF or 0x12400 <= ord(c) <= 0x1247F
         or 0x12480 <= ord(c) <= 0x1254F)
        and unicodedata.category(c) != "Cn"
        for c in text
    )


def sign_text(node: ET.Element) -> str | None:
    utf8 = node.find(NAMESPACE + "utf8")
    if utf8 is None:
        return None
    text = (utf8.text or "").strip()
    encoded = utf8.get("hex", "")
    decoded = ""
    if encoded:
        if not re.fullmatch(r"x[0-9a-fA-F]+(?:\.x[0-9a-fA-F]+)*", encoded):
            return None
        try:
            decoded = "".join(chr(int(piece[1:], 16)) for piece in encoded.split("."))
        except (ValueError, OverflowError):
            return None
    if text and decoded and text != decoded:
        return None
    text = text or decoded
    return text if valid_sign(text) else None


def extract(xml: bytes) -> Extraction:
    if not xml or len(xml) > MAX_XML_BYTES:
        raise ValueError("𒁾: 𒑱")
    if b"<!DOCTYPE" in xml.upper() or b"<!ENTITY" in xml.upper():
        raise ValueError("𒁾: <!DOCTYPE / <!ENTITY")
    root = ET.fromstring(xml)
    if root.tag != NAMESPACE + "signlist":
        raise ValueError(f"𒁾: {root.tag}")
    entries: set[tuple[str, str]] = set()
    aliases: set[tuple[str, str]] = set()
    stats: Counter[str] = Counter()
    for sign in root.iter(NAMESPACE + "sign"):
        stats["sign_records"] += 1
        text = sign_text(sign)
        if text is None:
            stats["skipped_unencoded_or_invalid_signs"] += 1
            continue
        stats["encoded_sign_records"] += 1
        for reading in sign.findall(NAMESPACE + "v"):
            value = reading.get("n", "")
            code = clean_to_safe_ascii(value)
            if not code or not SAFE_CODE.fullmatch(code):
                stats["skipped_empty_readings"] += 1
                continue
            entries.add((text, code))
            alias = numeric_reading_alias(value)
            if alias is not None:
                aliases.add((text, alias))
    if not entries:
        raise ValueError("𒅆𒀉𒊒𒌝: 𒑱")
    stats["source_reading_pairs"] = len(entries)
    stats["project_numeric_aliases"] = len(aliases - entries)
    entries.update(aliases)
    stats["entries"] = len(entries)
    stats["unique_sign_strings"] = len({text for text, _ in entries})
    stats["unique_codes"] = len({code for _, code in entries})
    return Extraction(tuple(sorted(entries)), dict(sorted(stats.items())))


def reading_order(code: str) -> tuple[bool, tuple[float, ...], str]:
    indices = tuple(math.inf if part == "v" else int(part)
                    for part in re.findall(r"[0-9]+|v", code))
    return code[0].isdigit(), indices, code


def reading_weights(entries: tuple[tuple[str, str], ...]) -> dict[str, int]:
    # 𒆠𒈠𒈪𒈾𒋾𒋗𒀀𒊬𒈬𒄿𒈾𒋛𒀉𒊑𒅎𒊭𒆠𒅔.
    groups: dict[str, set[str]] = defaultdict(set)
    for _, code in entries:
        groups[re.sub(r"[0-9v]", "", code)].add(code)
    weights = {}
    for codes in groups.values():
        ordered = sorted(codes, key=reading_order, reverse=True)
        for weight, code in enumerate(ordered, start=1):
            weights[code] = weight
    return weights


def render(entries: tuple[tuple[str, str], ...], version: str) -> str:
    header = (
        "# 𒁾𒊭𒅆𒀉𒊑𒅎.\n"
        "---\nname: enmerkar\n"
        f'version: "{version}"\n'
        "sort: original\nuse_preset_vocabulary: false\n"
        "import_tables:\n  - enmerkar_symbols\n...\n"
    )
    weights = reading_weights(entries)
    return header + "".join(f"{text}\t{code}\t{weights[code]}\n"
                            for text, code in entries)


def atomic_write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        mode = stat.S_IMODE(path.stat().st_mode)
    except FileNotFoundError:
        mode = 0o644
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".enmerkar-", delete=False) as f:
        temporary = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        os.chmod(temporary, mode)
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def load_locked_xml(lock_path: Path, input_path: Path | None = None,
                    cache_path: Path | None = None) -> tuple[bytes, dict]:
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    revision = lock.get("source_commit", "")
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("𒁾: source_commit")
    expected_url = (
        f"https://raw.githubusercontent.com/oracc/coredata/{revision}/sign/ogsl-sl.xml"
    )
    if lock.get("requested_url") != OGSL_XML_URL or lock.get("pinned_url") != expected_url:
        raise ValueError("𒁾: pinned_url")
    expected_sha = lock.get("sha256", "")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_sha):
        raise ValueError("𒁾: sha256")
    def checked(data: bytes) -> bool:
        return (len(data) <= MAX_XML_BYTES
                and hashlib.sha256(data).hexdigest() == expected_sha)

    if input_path is not None:
        with input_path.open("rb") as source:
            xml = source.read(MAX_XML_BYTES + 1)
        if not checked(xml):
            raise ValueError("𒁾: SHA-256")
        return xml, lock

    if cache_path is not None:
        try:
            with cache_path.open("rb") as source:
                cached = source.read(MAX_XML_BYTES + 1)
        except OSError:
            pass
        else:
            if checked(cached):
                return cached, lock

    request = Request(expected_url, headers={"User-Agent": "rime-enmerkar/1"})
    with urlopen(request, timeout=30) as response:
        xml = response.read(MAX_XML_BYTES + 1)
    if not checked(xml):
        raise ValueError("𒁾: SHA-256")
    if cache_path is not None:
        atomic_write(cache_path, xml)
    return xml, lock


def main() -> int:
    parser = argparse.ArgumentParser(description="𒁾𒊭𒅆𒀉𒊑𒅎.")
    parser.add_argument("--lock", type=Path, default=ROOT / "data/ogsl.lock.json")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "rime/enmerkar.dict.yaml")
    parser.add_argument("--report", type=Path, default=ROOT / "data/dictionary-stats.json")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    xml, lock = load_locked_xml(args.lock, args.input, ROOT / ".cache/ogsl-sl.xml")
    result = extract(xml)
    rendered = render(result.entries, format_version(read_version())).encode("utf-8")
    report = dict(result.statistics, source_sha256=lock["sha256"],
                  dictionary_sha256=hashlib.sha256(rendered).hexdigest())
    report_data = (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()
    if args.check:
        if args.output.read_bytes() != rendered or args.report.read_bytes() != report_data:
            raise SystemExit("𒁾: SHA-256")
    else:
        atomic_write(args.output, rendered)
        atomic_write(args.report, report_data)
    print(json.dumps(report, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
