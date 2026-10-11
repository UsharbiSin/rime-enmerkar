# 𒁀𒀀𒊒𒌝.
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.version import (MAX_COMPONENT, format_version, numeral,
                           parse_numeral, parse_version, read_version)


class VersionTests(unittest.TestCase):
    def test_named_numerals(self):
        expected = {0:"𒑱", 1:"𒁹", 2:"𒈫", 3:"𒐈", 9:"𒐎", 10:"𒌋",
                    20:"𒌋𒌋", 30:"𒌍", 40:"𒐏", 50:"𒐐", 59:"𒐐𒐎",
                    60:"𒐕", 61:"𒐕𒁹", 120:"𒐖", 600:"𒐞",
                    3600:"𒊹", 3601:"𒊹𒁹", 36000:"𒐬", 180000:"𒐱"}
        for value, text in expected.items():
            with self.subTest(value=value):
                self.assertEqual(numeral(value), text)
                self.assertEqual(parse_numeral(text), value)

    def test_exhaustive_small_roundtrip(self):
        for value in range(3601):
            self.assertEqual(parse_numeral(numeral(value)), value)

    def test_large_boundaries(self):
        for value in (35999, 36000, 36001, 72000, 108000, 144000, 180000,
                      MAX_COMPONENT - 1, MAX_COMPONENT):
            self.assertEqual(parse_numeral(numeral(value)), value)

    def test_zero_has_no_positional_padding(self):
        for value in (60, 120, 600, 3600, 36000):
            self.assertNotIn("-", numeral(value))
            self.assertNotIn("𒑱", numeral(value))
        self.assertEqual(format_version((1,60,0)), "𒁹.𒐕.𒑱")

    def test_invalid_or_noncanonical_input(self):
        for value in ("", "𒁹-𒑱", "𒁹𒑱", "𒑱𒁹", "𒁹𒁹", "60", "𒐐𒌋"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_numeral(value)
        for value in (-1, True, 1.0, MAX_COMPONENT + 1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                numeral(value)

    def test_version_roundtrip(self):
        value=(1,60,0)
        self.assertEqual(parse_version(format_version(value)), value)
        for text in ("𒁹.𒁹", "𒁹.𒁹.𒁹.𒁹", "1.60.0"):
            with self.assertRaises(ValueError):
                parse_version(text)

    def test_strict_version_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"VERSION.json"
            path.write_text(json.dumps({'major':0,'minor':1,'patch':0}))
            self.assertEqual(read_version(path),(0,1,0))
            for invalid in ({'major':True,'minor':1,'patch':0},
                            {'major':1,'minor':0,'patch':0,'other':1}, []):
                path.write_text(json.dumps(invalid))
                with self.assertRaises(ValueError):
                    read_version(path)

    def test_sync_metadata(self):
        from tools.version import sync_metadata
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "rime").mkdir()
            (root / "VERSION.json").write_text('{"major":1,"minor":60,"patch":0}')
            (root / "rime/enmerkar.schema.yaml").write_text('schema:\n  version: "old"\n')
            (root / "rime/enmerkar_symbols.dict.yaml").write_text('version: "old"\n')
            sync_metadata(root)
            for file in (root / "rime").glob("*.yaml"):
                self.assertIn('version: "𒁹.𒐕.𒑱"', file.read_text(encoding="utf-8"))

    def test_sync_validates_all_targets_before_writing(self):
        from tools.version import sync_metadata
        for invalid in (None, b"no_version: 1\n", b"version: 1\nversion: 2\n", b"\xff"):
            with self.subTest(invalid=invalid), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "rime").mkdir()
                (root / "VERSION.json").write_text('{"major":1,"minor":60,"patch":0}')
                schema = root / "rime/enmerkar.schema.yaml"
                original = b'schema:\n  version: "old"\n'
                schema.write_bytes(original)
                symbols = root / "rime/enmerkar_symbols.dict.yaml"
                if invalid is not None:
                    symbols.write_bytes(invalid)
                with self.assertRaises((FileNotFoundError, ValueError, UnicodeDecodeError)):
                    sync_metadata(root)
                self.assertEqual(schema.read_bytes(), original)
                if invalid is not None:
                    self.assertEqual(symbols.read_bytes(), invalid)

    def test_sync_read_failure_does_not_change_the_first_target(self):
        from tools.version import sync_metadata
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "rime").mkdir()
            (root / "VERSION.json").write_text('{"major":1,"minor":60,"patch":0}')
            schema = root / "rime/enmerkar.schema.yaml"
            original = b'schema:\n  version: "old"\n'
            schema.write_bytes(original)
            read_text = Path.read_text

            def read(path, *args, **kwargs):
                if path.name == "enmerkar_symbols.dict.yaml":
                    raise PermissionError(path)
                return read_text(path, *args, **kwargs)

            with patch.object(Path, "read_text", read), self.assertRaises(PermissionError):
                sync_metadata(root)
            self.assertEqual(schema.read_bytes(), original)
