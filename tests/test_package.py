# 𒁀𒀀𒊒𒌝
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from tools.package_release import DOCUMENTS, SCHEMAS, build, collect
from tools.version import ROOT


class PackageTests(unittest.TestCase):
    def fixture(self, destination):
        for name in (*DOCUMENTS, "VERSION.json", ".github/release-template.md"):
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
                for name in SCHEMAS:
                    self.assertIn(name, names)
                self.assertNotIn(".env", names)
                self.assertFalse(any("userdb" in n or n.startswith("rime/") for n in names))
                manifest = json.loads((first.parent / "manifest.json").read_text(encoding="utf-8"))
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

    def test_dictionary_tampering_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            with (root / "rime/enmerkar.dict.yaml").open("a", encoding="utf-8") as output:
                output.write("𒀀\tincorrect\n")
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                collect(root)

    def test_missing_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self.fixture(root)
            (root / "NOTICE.md").unlink()
            with self.assertRaisesRegex(ValueError, "Missing"):
                collect(root)
