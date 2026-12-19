# 𒊭𒉺𒊒𒌝
from __future__ import annotations

import argparse
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile

from tools.build_dictionary import LAYOUT, SIGN_LIST
from tools.version import ROOT, format_version, parse_version, read_version

SCHEMAS = (
    "enmerkar.schema.yaml",
    "enmerkar.dict.yaml",
)
DOCUMENTS = (
    "README.md", "README.en.md", "README.zh-CN.md", "NOTICE.md", "LICENSE",
    "LICENSES/Enmerkar.txt", "data/ogsl.lock.json", "data/enmerkar.lock.json",
    "data/dictionary-stats.json",
    "docs/install/common.md", "docs/install/linux.md", "docs/install/macos.md",
    "docs/install/windows.md", "docs/install/android.md", "docs/install/ios.md",
    "docs/install/common.akk.md", "docs/install/common.zh-CN.md",
    "docs/install/linux.akk.md", "docs/install/linux.zh-CN.md",
    "docs/install/macos.akk.md", "docs/install/macos.zh-CN.md",
    "docs/install/windows.akk.md", "docs/install/windows.zh-CN.md",
    "docs/install/android.akk.md", "docs/install/android.zh-CN.md",
    "docs/install/ios.akk.md", "docs/install/ios.zh-CN.md",
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def schema_timestamp(data: bytes) -> tuple[int, ...]:
    # `RIME`𒌓𒊭𒁾𒄿𒁀𒅈𒊑.𒋳𒈠𒁾𒋗𒌦𒉡,𒌓𒇻𒌑𒊭𒉡𒌝.
    ticks = 1 + int(digest(data)[:7], 16)
    stamp = datetime(1980, 1, 1) + timedelta(seconds=2 * ticks)
    return stamp.timetuple()[:6]


def collect(root: Path = ROOT) -> dict[str, bytes]:
    version = format_version(read_version(root / "VERSION.json"))
    sources = {name: root / "rime" / name for name in SCHEMAS}
    sources.update({name: root / name for name in DOCUMENTS})
    sources.update({path.relative_to(root).as_posix(): path
                    for path in sorted((root / "docs/development").glob("*.md"))})
    files = {}
    for name, path in sources.items():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Missing or non-regular package source: {path}")
        files[name] = path.read_bytes()
    for name in SCHEMAS:
        text = files[name].decode("utf-8")
        prefix = "  " if name.endswith(".schema.yaml") else ""
        values = re.findall(rf'(?m)^{prefix}version:\s*"([^"]+)"\s*$', text)
        if values != [version]:
            raise ValueError(f"Version mismatch in {name}: {values!r}")
        if "\x00" in text:
            raise ValueError(f"NUL character in {name}")
    stats = json.loads(files["data/dictionary-stats.json"])
    lock = json.loads(files["data/ogsl.lock.json"])
    if digest(files["enmerkar.dict.yaml"]) != stats["dictionary_sha256"]:
        raise ValueError("Dictionary does not match the recorded SHA-256")
    if stats["source_sha256"] != lock["sha256"]:
        raise ValueError("Dictionary statistics and OGSL source lock disagree")
    upstream = json.loads(files["data/enmerkar.lock.json"])
    if (stats["enmerkar_sha256"] != upstream["files"][SIGN_LIST]
            or stats["layout_sha256"] != upstream["files"][LAYOUT]):
        raise ValueError("Dictionary statistics and Enmerkar source lock disagree")
    return dict(sorted(files.items()))


def previous_tag(root: Path, current: tuple[int, int, int]) -> str | None:
    result = subprocess.run(["git", "tag", "--list"], cwd=root, text=True,
                            capture_output=True, check=True)
    candidates = []
    for tag in result.stdout.splitlines():
        try:
            version = parse_version(tag)
        except ValueError:
            continue
        if version < current:
            ancestor = subprocess.run(["git", "merge-base", "--is-ancestor", tag, "HEAD"],
                                      cwd=root, capture_output=True)
            if ancestor.returncode == 0:
                candidates.append((version, tag))
    return max(candidates)[1] if candidates else None


def changes(root: Path, current: tuple[int, int, int]) -> str:
    previous = previous_tag(root, current)
    revision = f"{previous}..HEAD" if previous else "HEAD"
    result = subprocess.run(["git", "log", "--reverse", "--format=%s", revision],
                            cwd=root, capture_output=True, text=True, check=True)
    return "\n".join(f"- {line}" for line in result.stdout.splitlines() if line)


def build(root: Path = ROOT, destination: Path | None = None,
          change_text: str | None = None) -> Path:
    destination = destination or root / "dist"
    files = collect(root)
    components = read_version(root / "VERSION.json")
    version = format_version(components)
    lock = json.loads(files["data/ogsl.lock.json"])
    template = (root / ".github/release-template.md").read_text(encoding="utf-8")
    token = re.compile(r"\{\{(version|source_commit|changes)\}\}")
    if "{{" in token.sub("", template):
        raise ValueError("Unresolved release-note placeholder")
    replacements = {"version": version, "source_commit": lock["source_commit"],
                    "changes": changes(root, components) if change_text is None else change_text}
    notes = token.sub(lambda match: replacements[match.group(1)], template)
    destination.mkdir(parents=True, exist_ok=True)
    archive = destination / "rime-enmerkar.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED,
                         compresslevel=9) as output:
        for name, data in files.items():
            entry = zipfile.ZipInfo(name)
            if name.endswith(".schema.yaml"):
                entry.date_time = schema_timestamp(data)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            entry.compress_type = zipfile.ZIP_DEFLATED
            output.writestr(entry, data, compresslevel=9)
    manifest = {
        "version": version,
        "components": dict(zip(("major", "minor", "patch"), components)),
        "ogsl_source_commit": lock["source_commit"],
        "enmerkar_source_commit": json.loads(files["data/enmerkar.lock.json"])["source_commit"],
        "files": {name: digest(data) for name, data in files.items()},
    }
    (destination / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8")
    checksum_text = "".join(
        f"{digest((destination / name).read_bytes())}  {name}\n"
        for name in ("rime-enmerkar.zip", "manifest.json"))
    (destination / "SHA256SUMS").write_text(checksum_text, encoding="utf-8")
    (destination / "RELEASE.md").write_text(notes, encoding="utf-8")
    return archive


def main() -> int:
    parser = argparse.ArgumentParser(description="Build a portable RIME release archive.")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    print(build(destination=args.output))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
