# 𒊭𒉺𒊒𒌝
from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

from tools.package_release import build
from tools.version import ROOT, format_version, parse_version, read_version

ASSETS = ("rime-enmerkar.zip", "manifest.json", "SHA256SUMS")
MAX_TAG_DEPTH = 16


def gh(*arguments: str, missing_ok: bool = False) -> str | None:
    result = subprocess.run(["gh", *arguments], text=True, capture_output=True)
    if result.returncode:
        if missing_ok and "HTTP 404" in result.stderr:
            return None
        raise RuntimeError(result.stderr.strip() or "GitHub CLI request failed")
    return result.stdout


def api(path: str, missing_ok: bool = False) -> dict | None:
    value = gh("api", path, missing_ok=missing_ok)
    return None if value is None else json.loads(value)


def find_release(repository: str, tag: str) -> dict | None:
    response = gh("api", "--paginate", "--slurp",
                  f"repos/{repository}/releases?per_page=100")
    pages = json.loads(response)
    matches = [release for page in pages for release in page
               if release["tag_name"] == tag]
    if len(matches) > 1:
        raise RuntimeError("Multiple releases have the requested tag")
    return matches[0] if matches else None


def resolve_tag_commit(repository: str, reference: dict | None) -> str:
    seen: set[str] = set()
    for depth in range(MAX_TAG_DEPTH + 1):
        target = reference.get("object") if isinstance(reference, dict) else None
        if not isinstance(target, dict):
            raise RuntimeError("Invalid release tag reference")
        revision = target.get("sha")
        if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise RuntimeError("Invalid release tag object identifier")
        if target.get("type") == "commit":
            return revision
        if target.get("type") != "tag":
            raise RuntimeError("A release tag must resolve to a commit")
        if revision in seen or depth == MAX_TAG_DEPTH:
            raise RuntimeError("Cyclic or excessively deep release tag chain")
        seen.add(revision)
        reference = api(f"repos/{repository}/git/tags/{revision}")
    raise RuntimeError("Unresolved release tag reference")


def publish(root: Path = ROOT) -> bool:
    repository = os.environ.get("GITHUB_REPOSITORY", "")
    revision = os.environ.get("GITHUB_SHA", "")
    if (os.environ.get("GITHUB_ACTIONS") != "true"
            or os.environ.get("GITHUB_REF") != "refs/heads/𒁼"
            or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository)
            or not re.fullmatch(r"[0-9a-f]{40}", revision)):
        raise RuntimeError("Publishing is restricted to the stable-branch Actions job")
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
    if head != revision:
        raise RuntimeError("The checked-out commit is not the triggering commit")
    current = read_version(root / "VERSION.json")
    tag = format_version(current)
    tag_path = quote(tag, safe="")
    existing = find_release(repository, tag)
    if existing and not existing["draft"]:
        print(f"Already published: {tag}; no release or tag was changed.")
        return False
    for previous in subprocess.check_output(["git", "tag", "--list"], cwd=root,
                                             text=True).splitlines():
        try:
            previous_version = parse_version(previous)
        except ValueError:
            continue
        if previous_version > current:
            raise RuntimeError("The version is older than an existing release tag")
    ref = api(f"repos/{repository}/git/ref/tags/{tag_path}", missing_ok=True)
    if ref is not None and resolve_tag_commit(repository, ref) != revision:
        raise RuntimeError("An existing tag points to a different commit")
    if existing and existing["target_commitish"] != revision:
        raise RuntimeError("An existing draft targets a different commit")
    archive = build(root)
    directory = archive.parent
    assets = [str(directory / name) for name in ASSETS]
    if existing:
        gh("release", "upload", tag, *assets, "--repo", repository, "--clobber")
    else:
        gh("release", "create", tag, *assets, "--repo", repository,
           "--draft", "--target", revision, "--title", tag,
           "--notes-file", str(directory / "RELEASE.md"))
    gh("release", "edit", tag, "--repo", repository, "--draft=false", "--latest",
       "--notes-file", str(directory / "RELEASE.md"))
    print(f"Published: {tag}")
    return True


if __name__ == "__main__":
    publish()
