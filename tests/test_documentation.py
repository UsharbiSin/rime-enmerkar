# 𒁀𒀀𒊒𒌝
from pathlib import Path
import re
import unittest

from tools.keyboard import VOWELS
from tools.package_release import DOCUMENTS
from tools.version import ROOT

READMES = ("README.md", "README.en.md", "README.zh-CN.md")
GUIDES = ("common", "linux", "macos", "windows", "android", "ios")
LANGUAGES = (("README.md", ".akk.md"),
             ("README.en.md", ".md"),
             ("README.zh-CN.md", ".zh-CN.md"))


class DocumentationTests(unittest.TestCase):
    def test_readme_navigation(self):
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            links = re.findall(r"\]\((README[^)]+)\)", text)
            with self.subTest(name=name):
                self.assertEqual(set(links), set(READMES) - {name})
                self.assertIn(name, DOCUMENTS)

    def test_platform_guides_exist(self):
        for readme, suffix in LANGUAGES:
            text = (ROOT / readme).read_text(encoding="utf-8")
            linked_guides = set(re.findall(
                r"\]\((docs/install/[^)#]+\.md)\)", text))
            expected_guides = {
                f"docs/install/{guide}{suffix}" for guide in GUIDES
            }
            with self.subTest(readme=readme):
                self.assertEqual(linked_guides, expected_guides)
            for guide in GUIDES:
                target = f"docs/install/{guide}{suffix}"
                with self.subTest(readme=readme, guide=guide):
                    self.assertIn(f"]({target})", text)
                    self.assertTrue((ROOT / target).is_file())
                    self.assertIn(target, DOCUMENTS)

    def test_every_guide_returns_to_matching_readme(self):
        for readme, suffix in LANGUAGES:
            for guide in GUIDES:
                path = ROOT / "docs/install" / (guide + suffix)
                text = path.read_text(encoding="utf-8")
                with self.subTest(readme=readme, guide=guide):
                    self.assertIn(f"](../../{readme})", text)
                    if guide != "common":
                        self.assertIn(f"](common{suffix})", text)
                    for other in (".akk.md", ".md", ".zh-CN.md"):
                        if other != suffix:
                            self.assertIn(f"]({guide}{other})", text)

    def test_guide_body_uses_matching_internal_language(self):
        for readme, suffix in LANGUAGES:
            for guide in GUIDES:
                text = (ROOT / "docs/install" / (guide + suffix)).read_text(encoding="utf-8")
                body = "\n".join(text.splitlines()[5:])
                for reference in re.findall(r"\]\(([^)]+\.md)(?:#[^)]*)?\)", body):
                    leaf = reference.rsplit("/", 1)[-1]
                    if any(leaf.startswith(g + ".") for g in GUIDES):
                        with self.subTest(readme=readme, guide=guide, reference=reference):
                            self.assertTrue(leaf.endswith(suffix))

    def test_translations_retain_guide_sections_and_code_fences(self):
        for guide in GUIDES:
            original = (ROOT / "docs/install" / f"{guide}.md").read_text(encoding="utf-8")
            expected_sections = len(re.findall(r"(?m)^## ", original))
            expected_fences = original.count("```")
            for suffix in (".akk.md", ".zh-CN.md"):
                text = (ROOT / "docs/install" / (guide + suffix)).read_text(encoding="utf-8")
                with self.subTest(guide=guide, suffix=suffix):
                    self.assertEqual(len(re.findall(r"(?m)^## ", text)), expected_sections)
                    self.assertEqual(text.count("```"), expected_fences)

    def test_local_markdown_links(self):
        paths = [*(ROOT / name for name in READMES), *(ROOT / "docs").rglob("*.md")]
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)]+)\)", text):
                if "://" in target or target.startswith("#") or target == "../../releases":
                    continue
                with self.subTest(path=path.relative_to(ROOT), target=target):
                    self.assertTrue((path.parent / target.split("#")[0]).exists())

    def test_documented_semicolon_codes_are_punctuation_only(self):
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            codes = set(re.findall(r"`(;[^`\n]*)`", text))
            with self.subTest(name=name):
                self.assertEqual(codes, {";", ";v1"})
                for key in ("Shift+C", "Shift+,", "Shift+.", "Shift+2", "Shift+X"):
                    self.assertIn(key, text)

    def test_guide_files_and_examples(self):
        for _, suffix in LANGUAGES:
            for name in GUIDES:
                path = ROOT / "docs/install" / (name + suffix)
                body = path.read_text(encoding="utf-8")
                with self.subTest(path=path.name):
                    self.assertNotRegex(body, r"`;[A-Za-z0-9]")
                    self.assertNotIn("enmerkar_symbols", body)
                    if name in ("common", "linux", "macos", "windows"):
                        self.assertIn("enmerkar.schema.yaml", body)
                        self.assertIn("enmerkar.dict.yaml", body)
                    for fence in re.findall(r"```[^\n]*\n(.*?)```", body, re.S):
                        self.assertNotIn("enmerkar_symbols", fence)

    def test_readmes_share_the_four_lookup_examples(self):
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            for key, alias, sign in (("ca", "sza", "𒊭"), (",a", "s,a", "𒍝"),
                                     (".up", "t,up", "𒁾"), ("oa", "ssa", "𒊓")):
                with self.subTest(name=name, key=key):
                    self.assertIn(f"| `{key}` | `{alias}` | {sign} |", text)

    def test_reading_examples_match_the_installed_dictionary(self):
        rows = (ROOT / "rime/enmerkar.dict.yaml").read_text(encoding="utf-8")
        first = {}
        for row in rows.split("...\n", 1)[1].splitlines():
            glyph, code, _ = row.split("\t")
            first.setdefault(code, glyph)
        for name in READMES:
            text = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                for code in ("ca3", ",a", ".up", "jal2", "ya", "dijir", "'a", "emexgir2", "duxv1"):
                    row = next(line for line in text.splitlines()
                               if line.startswith(f"| `{code}` |"))
                    self.assertEqual(row.strip("| ").split("|")[-1].strip(" `"), first[code])
                for sample in ("carrum", "šarrum", "ku3sig17", "ku₃sig₁₇"):
                    self.assertIn(f"`{sample}`", text)

    def test_caps_lock_examples_agree_across_languages(self):
        for name, suffix in LANGUAGES:
            guide = ROOT / "docs/install" / ("common" + suffix)
            with self.subTest(name=name):
                body = (ROOT / name).read_text(encoding="utf-8")
                self.assertIn("`Caps Lock`", body)
                self.assertIn("| `c , . h j o y` | `š ṣ ṭ ḫ ŋ ś y` | `Š Ṣ Ṭ Ḫ Ŋ Ś Y` |", body)
                for key, output in (("Shift+J", "ŋ"), ("Shift+Y", "y")):
                    self.assertIn(f"{key} | {output} |", body.replace("`", ""))
                for code in ("ya", "ye", "yi", "yu"):
                    self.assertIn(f"`{code}`", body)
                for code, glyph in VOWELS.items():
                    self.assertIn(f"`{code}` → {glyph}", body)
                for sample in ("Shift+-", "Shift+6", "₁₂₃₄₅₆₇₈₉₀", "b_itum", "c^u"):
                    self.assertIn(f"`{sample}`", body)
                check = guide.read_text(encoding="utf-8")
                self.assertIn("`_a_A^a^A16`", check)
                self.assertIn("`āĀâÂ₁₆`", check)
                self.assertIn("`enmerkar.custom.yaml`", check)
                self.assertIn('"key_binder/bindings/+": { __include: enmerkar.schema:/eng_key/y }',
                              check)
                self.assertIn("`manifest.json`", check)
                self.assertIn("`version`", check)

    def test_continuous_transliteration_mode_table(self):
        for name in READMES:
            body = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                self.assertIn("| `du10` | `du₁₀` → `Space` → 𒄭 | `du₁₀` |", body)
                self.assertIn("| `Shift+C` | `š` | `Š` |", body)
                self.assertIn("| `Shift+6` | `₆` | `^`", body)
                self.assertIn("| `Shift+-` | `-` | `_`", body)
                self.assertIn("`_a_A^a^A16`", body)
                self.assertIn("`āĀâÂ₁₆`", body)

    def test_installation_guides_and_release_notes(self):
        for _, suffix in LANGUAGES:
            for guide in GUIDES:
                path = ROOT / "docs/install" / (guide + suffix)
                with self.subTest(path=path.name):
                    text = path.read_text(encoding="utf-8")
                    self.assertIn("`Caps Lock`", text)
                    self.assertIn("_a", text)
                    self.assertIn("^a", text)
        for name in ("release-template.md", "release-template.en.md"):
            text = (ROOT / ".github" / name).read_text(encoding="utf-8")
            with self.subTest(name=name):
                for code in ("Shift+-", "Shift+6", "_a", "_A", "^a", "^A",
                             "_a_A^a^A16", "āĀâÂ₁₆"):
                    self.assertIn(f"`{code}`", text)
