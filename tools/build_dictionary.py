# 𒁾𒊭𒅆𒀉𒊑𒅎.
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import tempfile
import unicodedata
from urllib.parse import quote
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

from tools.keyboard import (DIRECT, KEYS, VARIANT, Entry, check_layout, ogsl_value,
                            reading_weights, spellings)
from tools.version import ROOT, format_version, read_version

OGSL_XML_URL = "https://raw.githubusercontent.com/oracc/coredata/master/sign/ogsl-sl.xml"
ENMERKAR_SOURCE = "Samples/IME/cpp/SampleIME/"
SIGN_LIST = ENMERKAR_SOURCE + "Dictionary/sign_list.utf-8.txt"
LAYOUT = ENMERKAR_SOURCE + "𒂗𒈨𒅕𒃸/layout_qwertŋ.txt"
NAMESPACE = "{http://oracc.org/ns/sl/1.0}"
MAX_XML_BYTES = 32 * 1024 * 1024
DIGIT_NAMES = ("zero", "one", "two", "three", "four", "five",
               "six", "seven", "eight", "nine")


@dataclass(frozen=True)
class Extraction:
    entries: tuple[Entry, ...]
    statistics: dict[str, int]
    aliases: tuple[Entry, ...] = ()


def clean_to_safe_ascii(value: str) -> str:
    normalized = ogsl_value(value)
    return spellings(normalized)[0] if normalized else ""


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
    entries: set[Entry] = set()
    aliases: set[Entry] = set()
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
            normalized = ogsl_value(value)
            if not normalized:
                stats["skipped_empty_or_unsupported_readings"] += 1
                continue
            entries.add((text, normalized))
            alias = numeric_reading_alias(value)
            if alias is not None:
                aliases.add((text, alias))
    if not entries:
        raise ValueError("𒅆𒀉𒊒𒌝: 𒑱")
    stats["source_reading_pairs"] = len(entries)
    stats["project_numeric_aliases"] = len(aliases - entries)
    stats["entries"] = len(entries)
    stats["unique_sign_strings"] = len({text for text, _ in entries})
    stats["unique_codes"] = len({code for _, code in entries})
    return Extraction(tuple(sorted(entries)), dict(sorted(stats.items())),
                      tuple(sorted(aliases)))


def parse_compositions(data: bytes) -> dict[str, str]:
    result = {}
    for number, row in enumerate(data.decode("utf-8-sig").splitlines(), 1):
        match = re.fullmatch(r'"([^"]+)"="([^"]+)"', row)
        if not match:
            raise ValueError(f"𒁾: {SIGN_LIST} {number}")
        value, text = match.groups()
        if (not all(c in KEYS for c in value) or value in result
                or (not valid_sign(text) and (value, text) != ("/", "\u200b"))):
            raise ValueError(f"𒈬: {value!r} {number}")
        result[value] = text
    if not result:
        raise ValueError(f"𒁾: {SIGN_LIST}")
    return result


def compose_dictionary(ogsl: Extraction, compositions: dict[str, str]) -> Extraction:
    primary: dict[str, str] = {}
    for value, text in compositions.items():
        for code in spellings(value):
            if code in primary:
                raise ValueError(f"𒈬: {value!r} → {code!r}")
            primary[code] = text

    # 𒄿𒀉𒌓𒊭𒀀𒈾𒈬𒊭𒀝𒈾𒀜𒆷𒌅𒊭𒀭𒈾.
    reserved = set(primary) | {VARIANT.sub("", key) for key in primary}
    supplements: set[Entry] = set()
    for text, value in ogsl.entries:
        for key in spellings(value):
            if key not in reserved:
                supplements.add((text, key))

    covered = set(primary.values()) | {text for text, _ in supplements}
    occupied = set(primary) | {code for _, code in supplements}
    extra_variants: dict[str, str] = {}
    for text, value in sorted(ogsl.entries):
        if text in covered:
            continue
        keys = spellings(value)
        variant = 1
        while any(f"{key}v{variant}" in occupied for key in keys):
            variant += 1
        for key in keys:
            code = f"{key}v{variant}"
            extra_variants[code] = text
            occupied.add(code)
        covered.add(text)

    entries = {(text, code) for code, text in primary.items()}
    entries.update((text, code) for code, text in extra_variants.items())
    entries.update(supplements)
    for text, code in ogsl.aliases:
        if code in occupied:
            raise ValueError(f"𒈬: {code}")
        entries.add((text, code))
    stats = dict(ogsl.statistics, enmerkar_compositions=len(compositions),
                 direct_characters=len(DIRECT),
                 enmerkar_aliases=len(primary) - len(compositions),
                 ogsl_supplement_pairs=len(supplements),
                 ogsl_extra_variants=len(extra_variants),
                 entries=len(entries), unique_codes=len({c for _, c in entries}),
                 unique_sign_strings=len({t for t, _ in entries if t != "\u200b"}))
    return Extraction(tuple(sorted(entries)), stats)


def render(entries: tuple[tuple[str, str], ...], version: str) -> str:
    header = (
        "# 𒁾𒊭𒅆𒀉𒊑𒅎.\n"
        "---\nname: enmerkar\n"
        f'version: "{version}"\n'
        "sort: original\nuse_preset_vocabulary: false\n"
        "...\n"
    )
    weights = reading_weights(entries)
    literals = "".join(f"{text}\t{key}\t1\n" for key, text in DIRECT.items())
    signs = "".join(f"{text}\t{code}\t{weights[code]}\n" for text, code in entries)
    return header + literals + signs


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
    return load_checked(expected_url, expected_sha, input_path, cache_path), lock


def load_checked(url: str, expected_sha: str, input_path: Path | None,
                 cache_path: Path | None) -> bytes:
    def checked(data: bytes) -> bool:
        return (len(data) <= MAX_XML_BYTES
                and hashlib.sha256(data).hexdigest() == expected_sha)

    if input_path is not None:
        with input_path.open("rb") as source:
            data = source.read(MAX_XML_BYTES + 1)
        if not checked(data):
            raise ValueError("𒁾: SHA-256")
        return data

    if cache_path is not None:
        try:
            with cache_path.open("rb") as source:
                cached = source.read(MAX_XML_BYTES + 1)
        except OSError:
            pass
        else:
            if checked(cached):
                return cached

    request = Request(url, headers={"User-Agent": "rime-enmerkar/1"})
    with urlopen(request, timeout=30) as response:
        data = response.read(MAX_XML_BYTES + 1)
    if not checked(data):
        raise ValueError("𒁾: SHA-256")
    if cache_path is not None:
        atomic_write(cache_path, data)
    return data


def load_enmerkar(lock_path: Path, cache_dir: Path) -> tuple[dict[str, str], dict]:
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    revision = lock.get("source_commit", "")
    if (not re.fullmatch(r"[0-9a-f]{40}", revision)
            or lock.get("repository") != "https://github.com/eggrobin/Enmerkar"):
        raise ValueError("𒁾: Enmerkar")

    def fetch(name: str) -> bytes:
        sha = lock["files"][name]
        if not re.fullmatch(r"[0-9a-f]{64}", sha):
            raise ValueError(f"𒁾: {name} SHA-256")
        url = f"https://raw.githubusercontent.com/eggrobin/Enmerkar/{revision}/{quote(name)}"
        return load_checked(url, sha, None, cache_dir / Path(name).name)

    check_layout(fetch(LAYOUT))
    return parse_compositions(fetch(SIGN_LIST)), lock


def main() -> int:
    parser = argparse.ArgumentParser(description="𒁾𒊭𒅆𒀉𒊑𒅎.")
    parser.add_argument("--lock", type=Path, default=ROOT / "data/ogsl.lock.json")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--output", type=Path, default=ROOT / "rime/enmerkar.dict.yaml")
    parser.add_argument("--report", type=Path, default=ROOT / "data/dictionary-stats.json")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    xml, lock = load_locked_xml(args.lock, args.input, ROOT / ".cache/ogsl-sl.xml")
    original, upstream = load_enmerkar(ROOT / "data/enmerkar.lock.json",
                                      ROOT / ".cache/enmerkar")
    result = compose_dictionary(extract(xml), original)
    rendered = render(result.entries, format_version(read_version())).encode("utf-8")
    report = dict(result.statistics, source_sha256=lock["sha256"],
                  enmerkar_sha256=upstream["files"][SIGN_LIST],
                  layout_sha256=upstream["files"][LAYOUT],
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
