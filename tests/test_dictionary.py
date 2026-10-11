# 𒁀𒀀𒊒𒌝.
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

from tools.build_dictionary import (NAMESPACE, OGSL_XML_URL, clean_to_safe_ascii,
                                    extract, load_locked_xml, render, valid_sign)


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
        self.assertTrue(output.endswith("𒀀\ta\n"))
        self.assertNotIn("\x00",output)
        self.assertIn("  - enmerkar_symbols\n",output)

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
