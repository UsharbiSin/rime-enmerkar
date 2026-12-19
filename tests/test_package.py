# 𒁀𒀀𒊒𒌝
import hashlib
import json
import re
from pathlib import Path, PureWindowsPath
import shutil
import tempfile
import unittest
from unittest.mock import patch
import zipfile

from tools.package_release import DOCUMENTS, SCHEMAS, build, collect
from tools.version import ROOT, format_version, read_version


class PackageTests(unittest.TestCase):
    def fixture(self, destination):
        for name in (*DOCUMENTS, "VERSION.json", ".github/release-template.md",
                     "docs/development/generator.md", "docs/development/releases.md"):
            target = destination / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, target)
        (destination / "rime").mkdir()
        for name in SCHEMAS:
            shutil.copyfile(ROOT / "rime" / name, destination / "rime" / name)

    def test_archive_is_flat_safe_and_repeatable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / "rime/enmerkar.userdb").write_text("private text")
            (root / ".env").write_text("secret")
            first = build(root, root / "one", change_text="𒁾")
            second = build(root, root / "two", change_text="𒁾")
            self.assertEqual(first.read_bytes(), second.read_bytes())
            with zipfile.ZipFile(first) as archive:
                names = archive.namelist()
                self.assertEqual({n for n in names if n.endswith(".yaml")},
                                 {"enmerkar.schema.yaml", "enmerkar.dict.yaml"})
                for guide in ("common", "linux", "macos", "windows", "android", "ios"):
                    for suffix in (".md", ".akk.md", ".zh-CN.md"):
                        self.assertIn(f"docs/install/{guide}{suffix}", names)
                self.assertNotIn(".env", names)
                self.assertFalse(any("userdb" in n or n.startswith("rime/") for n in names))
                manifest = json.loads((first.parent / "manifest.json").read_text(encoding="utf-8"))
                expected = format_version(read_version(root / "VERSION.json"))
                self.assertEqual(manifest["version"], expected)
                for filename in SCHEMAS:
                    header = archive.read(filename).decode("utf-8").split("...\n", 1)[0]
                    self.assertEqual(re.findall(r'^ *version: "([^"]+)"$', header, re.M),
                                     [expected])
                upstream = json.loads(archive.read("data/enmerkar.lock.json"))
                self.assertEqual(manifest["enmerkar_source_commit"], upstream["source_commit"])
                self.assertEqual(set(manifest["files"]), set(names))
                for name in names:
                    self.assertEqual(hashlib.sha256(archive.read(name)).hexdigest(),
                                     manifest["files"][name])
            for line in (first.parent / "SHA256SUMS").read_text().splitlines():
                expected, name = line.split("  ", 1)
                self.assertEqual(hashlib.sha256((first.parent / name).read_bytes()).hexdigest(),
                                 expected)
            self.assertNotIn("{{", (first.parent / "RELEASE.md").read_text(encoding="utf-8"))

    def test_version_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            file = root / "rime/enmerkar.schema.yaml"
            file.write_text(file.read_text(encoding="utf-8").replace('version:', 'old_version:'),
                            encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Version mismatch"):
                collect(root)

    def test_schema_timestamp_tracks_content_across_upgrades(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            name = "enmerkar.schema.yaml"
            source = root / "rime" / name

            def timestamps():
                archive = build(root, root / "dist", change_text="𒁾")
                with zipfile.ZipFile(archive) as package:
                    return {entry.filename: entry.date_time for entry in package.infolist()}

            first = timestamps()
            self.assertGreater(first[name], (1980, 1, 1, 0, 0, 0))
            self.assertEqual(first[name][-1] % 2, 0)
            original = source.read_bytes()
            source.write_bytes(original + b"\n")
            changed = timestamps()
            self.assertEqual([key for key in first if first[key] != changed[key]], [name])
            source.write_bytes(original)
            self.assertEqual(timestamps(), first)

    def test_enmerkar_lock_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            path = root / "data/enmerkar.lock.json"
            lock = json.loads(path.read_text(encoding="utf-8"))
            for filename in lock["files"]:
                modified = json.loads(json.dumps(lock))
                modified["files"][filename] = "0" * 64
                path.write_text(json.dumps(modified), encoding="utf-8")
                with self.subTest(filename=filename), self.assertRaisesRegex(ValueError, "Enmerkar"):
                    collect(root)

    def test_dictionary_tampering_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            with (root / "rime/enmerkar.dict.yaml").open("a", encoding="utf-8") as output:
                output.write("𒀀\tincorrect\n")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                collect(root)

    def test_changelog_template_like_text_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            template = root / ".github/release-template.md"
            template.write_text("{{version}}\n{{changes}}\n{{source_commit}}\n",
                                encoding="utf-8")
            changes = "𒁾 {{version}} {{source_commit}} {{changes}} {{other}} {{"
            archive = build(root, root / "output", change_text=changes)
            notes = (archive.parent / "RELEASE.md").read_text(encoding="utf-8")
            lock = json.loads((root / "data/ogsl.lock.json").read_text())
            version = format_version(read_version(root / "VERSION.json"))
            self.assertEqual(notes, f"{version}\n{changes}\n{lock['source_commit']}\n")

    def test_development_document_paths_are_portable(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            relative_to = Path.relative_to

            def windows_relative(path, *args, **kwargs):
                return PureWindowsPath(*relative_to(path, *args, **kwargs).parts)

            with patch.object(Path, "relative_to", windows_relative):
                files = collect(root)
            self.assertIn("docs/development/generator.md", files.keys())
            self.assertIn("docs/development/releases.md", files.keys())
            self.assertFalse(any("\\" in name for name in files))

    def test_unknown_template_placeholder_fails_before_writing_assets(self):
        for template in ("{{unknown}}", "{{changes}}\n{{unknown}}", "{{unfinished"):
            with self.subTest(template=template), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                self.fixture(root)
                (root / ".github/release-template.md").write_text(template,
                                                                 encoding="utf-8")
                output = root / "output"
                with self.assertRaisesRegex(ValueError, "placeholder"):
                    build(root, output, change_text="𒁾")
                self.assertFalse(output.exists())

    def test_repeated_template_tokens_are_replaced_once_each(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / ".github/release-template.md").write_text(
                "{{changes}}\n{{version}}\n{{changes}}\n", encoding="utf-8")
            changes = "𒁾 {{source_commit}}"
            archive = build(root, root / "output", change_text=changes)
            version = format_version(read_version(root / "VERSION.json"))
            self.assertEqual((archive.parent / "RELEASE.md").read_text(encoding="utf-8"),
                             f"{changes}\n{version}\n{changes}\n")

    def test_missing_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / "NOTICE.md").unlink()
            with self.assertRaisesRegex(ValueError, "Missing"):
                collect(root)

    def test_release_language_templates_have_matching_placeholders(self):
        tokens = []
        for name in ("release-template.md", "release-template.en.md"):
            text = (ROOT / ".github" / name).read_text(encoding="utf-8")
            tokens.append(re.findall(r"\{\{([^{}]+)\}\}", text))
        expected = ["version", "changes", "source_commit"]
        self.assertEqual(tokens, [expected, expected])
