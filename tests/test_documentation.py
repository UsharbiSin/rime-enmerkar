# 𒁀𒀀𒊒𒌝
from pathlib import Path
import re
import unittest

from tools.package_release import DOCUMENTS
from tools.version import ROOT

READMES = ("README.md", "README.en.md", "README.zh-CN.md")


class DocumentationTests(unittest.TestCase):
    def test_readme_navigation(self):
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            links = re.findall(r"\]\((README[^)]+)\)", text)
            with self.subTest(name=name):
                self.assertEqual(set(links), set(READMES) - {name})
                self.assertIn(name, DOCUMENTS)

    def test_platform_guides_exist(self):
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            for platform in ("linux", "macos", "windows", "android", "ios"):
                target = f"docs/install/{platform}.md"
                with self.subTest(name=name, platform=platform):
                    self.assertIn(f"]({target})", text)
                    self.assertTrue((ROOT / target).is_file())

    def test_local_markdown_links(self):
        paths = [*(ROOT / name for name in READMES), *(ROOT / "docs").rglob("*.md")]
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in target or target.startswith("#") or target == "../../releases":
                    continue
                with self.subTest(path=path.relative_to(ROOT), target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_symbol_shortcut_alternatives_remain_separate(self):
        pattern = re.compile(r";[A-Za-z0-9,](?: ;[A-Za-z0-9,])*")
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            for code in re.findall(r"`([^`\n]+)`", text):
                if code.startswith(";") and code != ";":
                    with self.subTest(name=name, code=code):
                        self.assertIsNotNone(pattern.fullmatch(code))
