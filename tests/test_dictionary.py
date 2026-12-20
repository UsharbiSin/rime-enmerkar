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

from tools.build_dictionary import (LAYOUT, NAMESPACE, OGSL_XML_URL, SIGN_LIST,
                                    Extraction, atomic_write, compose_dictionary,
                                    clean_to_safe_ascii, extract, load_locked_xml,
                                    numeric_reading_alias, reading_weights, render,
                                    load_enmerkar, parse_compositions, valid_sign)
from tools.keyboard import (CAPS_DIRECT, DIRECT, QWERTY, SHIFT_DIRECT, VOWELS,
                            check_layout, spellings)


def document(signs: str) -> bytes:
    return ('<signlist xmlns="'+NAMESPACE[1:-1]+'">'+signs+'</signlist>').encode()


def sign(character="𒀀", hex_value="x12000", reading="a") -> str:
    return f'<sign><utf8 hex="{hex_value}">{character}</utf8><v n="{reading}"/></sign>'


class DictionaryTests(unittest.TestCase):
    def test_qwerty_keyboard_mapping(self):
        self.assertEqual(clean_to_safe_ascii("ḫṣṭšŋʾś₀₁₂₃₄₅₆₇₈₉ₓ"), "h,.cj'o0123456789x")
        self.assertEqual(clean_to_safe_ascii("ŠA₂"), "ca2")

    def test_vowels_and_normalization(self):
        self.assertEqual(clean_to_safe_ascii("āēīūâêîû"), "aeiuaeiu")
        self.assertEqual(clean_to_safe_ascii("s\u030cs\u0323"), "c,")

    def test_layout_and_original_spelling(self):
        check_layout(("\ufeff" + " ".join(QWERTY) + " MORE").encode())
        with self.assertRaises(ValueError):
            check_layout(QWERTY.replace("š", "c").encode())
        for value, expected in [("ša", "ca"), ("ṣa", ",a"), ("ṭup", ".up"),
                                ("ʾa", "'a"), ("ŋal2", "jal2"), ("ja", "ya"),
                                ("du5+", "du5="), ("1/2", "1/2"), ("uxv1", "uxv1")]:
            with self.subTest(value=value):
                self.assertEqual(spellings(value)[0], expected)

    def test_oracc_eng_and_y_have_distinct_keys(self):
        self.assertEqual(spellings("ŋa3"), ("ja3",))
        self.assertEqual(spellings("ja3"), ("ya3",))
        self.assertEqual(clean_to_safe_ascii("ŋa₃"), "ja3")
        self.assertEqual(clean_to_safe_ascii("ya₃"), "ya3")
        self.assertEqual(spellings("piriŋ+"), ("pirij=",))
        self.assertEqual(spellings("diŋir"), ("dijir",))
        self.assertEqual(spellings("ajaŋ"), ("ayaj",))

    def test_oracc_aliases_are_optional_per_letter(self):
        self.assertEqual(spellings("š"), ("c", "sz"))
        self.assertEqual(spellings("ṣ"), (",", "s,"))
        self.assertEqual(spellings("ṭ"), (".", "t,"))
        self.assertEqual(spellings("ś"), ("o", "ss"))
        self.assertEqual(spellings("gišmaš"), ("gicmac", "gicmasz", "giszmac", "giszmasz"))
        self.assertEqual(spellings("lamassu"), ("lamassu",))

    def test_aliases_cannot_override_an_original_composition(self):
        with self.assertRaises(ValueError):
            compose_dictionary(Extraction((), {}), {"ša": "𒊭", "sza": "𒍝"})
        ogsl = Extraction((("𒄸", "ša"),), {})
        result = compose_dictionary(ogsl, {"ša": "𒊭", "šav1": "𒃻"})
        self.assertEqual({k: v for v, k in result.entries},
                         {"ca": "𒊭", "sza": "𒊭", "cav1": "𒃻", "szav1": "𒃻",
                          "cav2": "𒄸", "szav2": "𒄸"})

    def test_shift_layer_has_no_prefix(self):
        self.assertEqual(len(SHIFT_DIRECT), 46)
        self.assertTrue(all(len(key) == 1 for key in SHIFT_DIRECT))
        self.assertNotIn(";", SHIFT_DIRECT)
        for key, expected in zip('AC<>HOJYX!"',
                                 'ašṣṭḫśŋyₓ₁ʾ', strict=True):
            self.assertEqual(SHIFT_DIRECT[key], expected)

    def test_caps_lock_codes_are_separate_from_physical_shift_keys(self):
        self.assertEqual(len(CAPS_DIRECT), 28)
        self.assertTrue(set(SHIFT_DIRECT).isdisjoint(CAPS_DIRECT))
        self.assertTrue(all(len(key) == 2 and key.startswith("[") for key in CAPS_DIRECT))
        self.assertEqual(set(CAPS_DIRECT.values()), set("ABŠDEFGḪIŊKLMNŚPQRSTUVWXYZṢṬ"))

    def test_vowel_prefixes_have_only_precomposed_outputs(self):
        self.assertEqual(len(VOWELS), 20)
        self.assertEqual(len(DIRECT), 94)
        for mark, vowels in (("_", "āēīōū"), ("^", "âêîôû")):
            self.assertNotIn(mark, DIRECT)
            for key, glyph in zip("aeiou", vowels, strict=True):
                self.assertEqual(DIRECT[mark + key], glyph)
                self.assertEqual(DIRECT[mark + key.upper()], glyph.upper())
        self.assertFalse(any(key.startswith("[") and key[-1].isdigit() for key in DIRECT))

    def test_compositions_validate_keys_and_outputs(self):
        self.assertEqual(parse_compositions('"ša"="𒊭"\n"/"="\u200b"'.encode()),
                         {"ša": "𒊭", "/": "\u200b"})
        for raw in ("", 'a=𒀀', '"a"="A"', '"a"="\u200b"', '"ą"="𒀀"',
                    '"a"="𒀀"\n"a"="𒂊"', '"a"="\0"'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_compositions(raw.encode())

    def test_ogsl_does_not_displace_primary_or_numbered_forms(self):
        original = {"du": "𒁺", "duxv1": "𒄸", "duxv2": "𒇧"}
        ogsl = Extraction((("𒁺", "du"), ("𒇽", "dux"), ("𒅨", "emexgir2")), {})
        result = compose_dictionary(ogsl, original)
        self.assertEqual({code: sign for sign, code in result.entries},
                         {**original, "duxv3": "𒇽", "emexgir2": "𒅨"})
        self.assertEqual(result.statistics["ogsl_extra_variants"], 1)
        self.assertEqual(result.statistics["ogsl_supplement_pairs"], 1)

    def test_locked_layout_and_signs_reuse_verified_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            files = {LAYOUT: QWERTY.encode(), SIGN_LIST: '"ša"="𒊭"'.encode()}
            lock = {"repository": "https://github.com/eggrobin/Enmerkar",
                    "source_commit": "f" * 40,
                    "files": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()}}
            path = root / "lock.json"
            path.write_text(json.dumps(lock), encoding="utf-8")
            with patch("tools.build_dictionary.urlopen",
                       side_effect=[io.BytesIO(d) for d in files.values()]) as get:
                self.assertEqual(load_enmerkar(path, root), ({"ša": "𒊭"}, lock))
                self.assertEqual(get.call_count, 2)
                self.assertTrue(all("f" * 40 in c.args[0].full_url for c in get.call_args_list))
            with patch("tools.build_dictionary.urlopen") as get:
                self.assertEqual(load_enmerkar(path, root)[0], {"ša": "𒊭"})
                get.assert_not_called()
            (root / Path(SIGN_LIST).name).write_bytes(b"bad")
            with patch("tools.build_dictionary.urlopen", return_value=io.BytesIO(b"bad")), \
                 self.assertRaisesRegex(ValueError, "SHA-256"):
                load_enmerkar(path, root)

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
        self.assertNotIn("import_tables:", output)

    def test_reading_weights_are_numeric_and_local_to_each_reading(self):
        codes = ("du", "du0", "du2", "du9", "du10", "du25", "du100",
                 "duxv1", "duxv2", "duxv10")
        entries = tuple(("𒀀", code) for code in reversed(codes))
        weights = reading_weights(entries)
        self.assertEqual(sorted(codes, key=weights.get, reverse=True), list(codes))
        extra = (("𒀁", "duxv1"), ("𒀀", "me"), ("𒀀", "me3"))
        combined = reading_weights(extra + entries)
        self.assertEqual({code: combined[code] for code in codes}, weights)
        self.assertGreater(combined["me"], combined["me3"])

    def test_compound_indices_and_leading_quantities(self):
        codes = ("kuku", "ku2ku2", "ku2ku10", "ku10ku10", "kukux")
        weights = reading_weights(tuple(("𒀀", code) for code in codes))
        self.assertEqual(sorted(codes, key=weights.get, reverse=True), list(codes))

        with_quantities = reading_weights(tuple(("𒀀", code)
                                                for code in (*codes, "2kuku", "10kuku")))
        self.assertEqual({code: with_quantities[code] for code in codes}, weights)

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
        for filename in ("enmerkar.schema.yaml", "enmerkar.dict.yaml"):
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
        self.assertEqual(result.entries, (("𒑟", "1/8"),))
        self.assertEqual(result.aliases, (("𒑟", "noneovereight"),))
        self.assertEqual(result.statistics["source_reading_pairs"], 1)
        self.assertEqual(result.statistics["project_numeric_aliases"], 1)

    def test_published_codes_are_typeable_and_have_no_legacy_prefix(self):
        from tools.version import ROOT
        rows = (ROOT / "rime/enmerkar.dict.yaml").read_text(encoding="utf-8")
        pairs = set()
        direct = {}
        for line in rows.split("...\n", 1)[1].splitlines():
            text, code, weight = line.split("\t")
            self.assertGreater(int(weight), 0)
            if code in DIRECT:
                self.assertNotIn(code, direct)
                direct[code] = text
                continue
            self.assertRegex(code, r"^[a-z0-9.,'/;`=-]+$")
            self.assertTrue(valid_sign(text) or (text, code) == ("\u200b", "/"))
            self.assertNotIn((text, code), pairs)
            pairs.add((text, code))
        self.assertEqual(direct, DIRECT)
        self.assertEqual({c for _, c in pairs if c.startswith(";")}, {";", ";v1"})
        self.assertNotIn(("𒍝", "ca"), pairs)
        self.assertNotIn(("𒊭", "fa"), pairs)
        stats = json.loads((ROOT / "data/dictionary-stats.json").read_text())
        self.assertEqual(stats["entries"], len(pairs))
        self.assertEqual(stats["direct_characters"], len(direct))
        self.assertEqual(stats["enmerkar_compositions"], 15574)
        self.assertEqual(stats["enmerkar_aliases"], 3311)
        replacements = {"c": "sz", ",": "s,", ".": "t,", "o": "ss"}
        for sign, key in pairs:
            if key.startswith(("noneover", "x")) or "s," in key or "t," in key:
                continue
            for i, char in enumerate(key):
                if char in replacements:
                    alias = key[:i] + replacements[char] + key[i + 1:]
                    self.assertTrue((sign, alias) in pairs, (sign, key, alias))
        self.assertEqual(stats["unique_codes"], len({code for _, code in pairs}))
        self.assertEqual(stats["unique_sign_strings"],
                         len({g for g, _ in pairs if g != "\u200b"}))
