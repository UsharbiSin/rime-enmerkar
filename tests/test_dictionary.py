# 𒁀𒀀𒊒𒌝.
import hashlib
import io
import os
import stat
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

from tools.build_dictionary import (NAMESPACE, OGSL_XML_URL, atomic_write,
                                    clean_to_safe_ascii, extract, load_locked_xml,
                                    numeric_reading_alias, reading_weights, render,
                                    valid_sign)


def document(signs: str) -> bytes:
    return ('<signlist xmlns="'+NAMESPACE[1:-1]+'">'+signs+'</signlist>').encode()


def sign(character="𒀀", hex_value="x12000", reading="a") -> str:
    return f'<sign><utf8 hex="{hex_value}">{character}</utf8><v n="{reading}"/></sign>'


class DictionaryTests(unittest.TestCase):
    def test_legacy_keyboard_mapping(self):
        self.assertEqual(clean_to_safe_ascii("ḫṣṭšŋʾś₀₁₂₃₄₅₆₇₈₉ₓ"), "hcxfj,o0123456789v")
        self.assertEqual(clean_to_safe_ascii("ŠA₂"), "fa2")

    def test_vowels_and_normalization(self):
        self.assertEqual(clean_to_safe_ascii("āēīūâêîû"), "aeiuaeiu")
        self.assertEqual(clean_to_safe_ascii("s\u030cs\u0323"), "fc")

    def test_extraction_and_deduplication(self):
        result=extract(document(sign()+sign()+sign("𒂗","x12097","en")))
        self.assertEqual(result.entries,(("𒀀","a"),("𒂗","en")))
        self.assertEqual(result.statistics["entries"],2)

    def test_null_and_non_cuneiform_rejected(self):
        xml=document(sign()+sign("","x0","o")+sign("a","x61","a"))
        result=extract(xml)
        self.assertEqual(result.entries,(("𒀀","a"),))
        self.assertEqual(result.statistics["skipped_unencoded_or_invalid_signs"],2)
        self.assertFalse(valid_sign("\x00"))
        self.assertFalse(valid_sign("𒀀\t𒂗"))

    def test_compound_and_mismatch(self):
        result=extract(document(sign("𒀀𒀀","x12000.x12000","aa")+
                                sign("𒂗","x12000","en")))
        self.assertEqual(result.entries,(("𒀀𒀀","aa"),))

    def test_absent_utf8_empty_value_invalid_hex(self):
        xml=document(sign()+'<sign><v n="x"/></sign>'+
                     sign("","xZZ","bad")+sign("𒀀","x12000","???"))
        result=extract(xml)
        self.assertEqual(result.entries,(("𒀀","a"),))

    def test_bad_xml_and_namespace(self):
        for xml in (b"", b"<x/>", b'<signlist/>',
                    b'<!DOCTYPE x [<!ENTITY e "x">]><signlist/>'):
            with self.subTest(xml=xml), self.assertRaises((ValueError,ET.ParseError)):
                extract(xml)

    def test_form_readings_are_not_silently_inherited(self):
        xml=document('<sign><utf8 hex="x12000">𒀀</utf8><v n="a"/>'
                     '<form><v n="different"/></form></sign>')
        self.assertEqual(extract(xml).entries,(("𒀀","a"),))

    def test_render_is_deterministic(self):
        entries=extract(document(sign())).entries
        output=render(entries,"𒑱.𒁹.𒑱")
        self.assertEqual(output,render(entries,"𒑱.𒁹.𒑱"))
        self.assertIn("sort: original\n", output)
        self.assertTrue(output.endswith("𒀀\ta\t1\n"))
        self.assertNotIn("\x00",output)
        self.assertIn("  - enmerkar_symbols\n",output)

    def test_reading_weights_are_numeric_and_local_to_each_reading(self):
        codes = ("du", "du0", "du2", "du9", "du10", "du25", "du100", "duv")
        entries = tuple(("𒀀", code) for code in reversed(codes))
        weights = reading_weights(entries)
        self.assertEqual(sorted(codes, key=weights.get, reverse=True), list(codes))
        extra = (("𒀁", "duv"), ("𒀀", "me"), ("𒀀", "me3"))
        combined = reading_weights(extra + entries)
        self.assertEqual({code: combined[code] for code in codes}, weights)
        self.assertGreater(combined["me"], combined["me3"])

    def test_compound_indices_and_leading_quantities(self):
        codes = ("kuku", "ku2ku2", "ku2ku10", "ku10ku10", "kukuv", "2kuku", "10kuku")
        weights = reading_weights(tuple(("𒀀", code) for code in codes))
        self.assertEqual(sorted(codes, key=weights.get, reverse=True), list(codes))

    def test_locked_file_integrity_and_domain(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp); xml=document(sign()); input_path=base/'source.xml'
            input_path.write_bytes(xml)
            revision='a'*40
            lock={"source_commit":revision,"requested_url":OGSL_XML_URL,
                  "pinned_url":f"https://raw.githubusercontent.com/oracc/coredata/{revision}/sign/ogsl-sl.xml",
                  "sha256":hashlib.sha256(xml).hexdigest()}
            path=base/'lock.json'; path.write_text(json.dumps(lock))
            self.assertEqual(load_locked_xml(path,input_path)[0],xml)
            input_path.write_bytes(xml+b' ')
            with self.assertRaises(ValueError): load_locked_xml(path,input_path)
            lock['pinned_url']='https://example.org/source.xml'
            path.write_text(json.dumps(lock))
            with self.assertRaises(ValueError): load_locked_xml(path,input_path)

    def test_metadata_versions_match(self):
        from tools.version import ROOT, format_version, read_version
        version = format_version(read_version())
        for filename in ("enmerkar.schema.yaml", "enmerkar_symbols.dict.yaml"):
            content = (ROOT / "rime" / filename).read_text(encoding="utf-8")
            self.assertIn(f'version: "{version}"', content)

    def source_fixture(self, root):
        xml = document(sign())
        revision = "a" * 40
        lock = {
            "source_commit": revision,
            "requested_url": OGSL_XML_URL,
            "pinned_url": (
                "https://raw.githubusercontent.com/oracc/coredata/"
                f"{revision}/sign/ogsl-sl.xml"
            ),
            "sha256": hashlib.sha256(xml).hexdigest(),
        }
        path = root / "lock.json"
        path.write_text(json.dumps(lock), encoding="utf-8")
        return xml, path, root / "cache.xml"

    def test_valid_cache_does_not_access_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            xml, lock, cache = self.source_fixture(Path(tmp))
            cache.write_bytes(xml)
            with patch("tools.build_dictionary.urlopen") as request:
                self.assertEqual(load_locked_xml(lock, cache_path=cache)[0], xml)
            request.assert_not_called()

    def test_stale_or_oversized_cache_is_refreshed(self):
        for old in (b"old revision", b"x" * 1025):
            with self.subTest(old_size=len(old)), tempfile.TemporaryDirectory() as tmp:
                xml, lock, cache = self.source_fixture(Path(tmp))
                cache.write_bytes(old)
                with patch("tools.build_dictionary.MAX_XML_BYTES", 1024), \
                     patch("tools.build_dictionary.urlopen", return_value=io.BytesIO(xml)) as request:
                    self.assertEqual(load_locked_xml(lock, cache_path=cache)[0], xml)
                self.assertEqual(cache.read_bytes(), xml)
                self.assertEqual(request.call_count, 1)
                self.assertIn("a" * 40, request.call_args.args[0].full_url)

    def test_bad_explicit_input_is_never_replaced_by_download(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            xml, lock, cache = self.source_fixture(root)
            cache.write_bytes(xml)
            explicit = root / "input.xml"
            explicit.write_bytes(b"wrong input")
            with patch("tools.build_dictionary.urlopen") as request, \
                 self.assertRaises(ValueError):
                load_locked_xml(lock, input_path=explicit, cache_path=cache)
            request.assert_not_called()
            self.assertEqual(explicit.read_bytes(), b"wrong input")
            self.assertEqual(cache.read_bytes(), xml)

    def test_invalid_download_does_not_replace_stale_cache(self):
        for downloaded in (b"wrong download", b"x" * 1025):
            with self.subTest(size=len(downloaded)), tempfile.TemporaryDirectory() as tmp:
                _, lock, cache = self.source_fixture(Path(tmp))
                cache.write_bytes(b"old revision")
                with patch("tools.build_dictionary.MAX_XML_BYTES", 1024), \
                     patch("tools.build_dictionary.urlopen", return_value=io.BytesIO(downloaded)), \
                     self.assertRaises(ValueError):
                    load_locked_xml(lock, cache_path=cache)
                self.assertEqual(cache.read_bytes(), b"old revision")

    def test_failed_download_does_not_replace_stale_cache(self):
        with tempfile.TemporaryDirectory() as tmp:
            _, lock, cache = self.source_fixture(Path(tmp))
            cache.write_bytes(b"old revision")
            with patch("tools.build_dictionary.urlopen", side_effect=TimeoutError), \
                 self.assertRaises(TimeoutError):
                load_locked_xml(lock, cache_path=cache)
            self.assertEqual(cache.read_bytes(), b"old revision")

    @unittest.skipIf(os.name == "nt", "POSIX file permission semantics")
    def test_atomic_write_keeps_existing_file_permissions(self):
        for mode in (0o644, 0o640, 0o600):
            with self.subTest(mode=mode), tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "dictionary.yaml"
                path.write_bytes(b"old")
                path.chmod(mode)
                atomic_write(path, b"new")
                self.assertEqual(path.read_bytes(), b"new")
                self.assertEqual(stat.S_IMODE(path.stat().st_mode), mode)

    @unittest.skipIf(os.name == "nt", "POSIX file permission semantics")
    def test_new_generated_file_is_readable(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dictionary.yaml"
            atomic_write(path, b"new")
            self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o644)

    def test_failed_atomic_replace_preserves_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dictionary.yaml"
            path.write_bytes(b"old")
            with patch("tools.build_dictionary.os.replace", side_effect=PermissionError), \
                 self.assertRaises(PermissionError):
                atomic_write(path, b"new")
            self.assertEqual(path.read_bytes(), b"old")
            self.assertEqual(list(Path(tmp).iterdir()), [path])

    def test_numeric_readings_have_typeable_project_aliases(self):
        self.assertEqual(numeric_reading_alias("1/8"), "noneovereight")
        self.assertEqual(numeric_reading_alias("18"), "noneeight")
        self.assertEqual(numeric_reading_alias("60"), "nsixzero")
        for value in ("", "du3", "1/", "1/2/3", "⅓", "1 / 8"):
            with self.subTest(value=value):
                self.assertIsNone(numeric_reading_alias(value))
        result = extract(document(sign("𒑟", "x1245f", "1/8")))
        self.assertEqual(result.entries, (("𒑟", "18"), ("𒑟", "noneovereight")))
        self.assertEqual(result.statistics["source_reading_pairs"], 1)
        self.assertEqual(result.statistics["project_numeric_aliases"], 1)

    def test_every_sign_has_a_nonnumeric_input_code(self):
        import re
        from collections import defaultdict
        from tools.version import ROOT
        rows = (ROOT / "rime/enmerkar.dict.yaml").read_text(encoding="utf-8")
        codes = defaultdict(set)
        for line in rows.split("...\n", 1)[1].splitlines():
            text, code, weight = line.split("\t")
            self.assertGreater(int(weight), 0)
            codes[text].update((code, re.sub(r"[0-9v]", "", code)))
        for sign, choices in codes.items():
            with self.subTest(sign=sign):
                self.assertTrue(any(re.fullmatch(r"[a-z,]+", code) for code in choices))
