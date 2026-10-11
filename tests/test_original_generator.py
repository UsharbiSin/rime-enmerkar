# 𒁀𒀀𒊒𒌝
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import build_rime_dict as original


class OriginalGeneratorTests(unittest.TestCase):
    def test_original_keyboard_and_subscript_mapping(self):
        self.assertEqual(original.clean_to_safe_ascii("ḫṣṭšŋʾś₀₁₂₃₄₅₆₇₈₉ₓ"),
                         "hcxfj,o0123456789v")
        self.assertEqual(original.clean_to_safe_ascii("ŠA₂"), "fa2")
        self.assertEqual(original.clean_to_safe_ascii("?a-b!"), "ab")

    def test_original_output_without_network(self):
        xml = (b'<signlist xmlns="http://oracc.org/ns/sl/1.0">'
               b'<sign><utf8 hex="x12000"/><v n="a"/><v n="a"/></sign>'
               b'</signlist>')
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "enmerkar.dict.yaml"
            with patch.object(original, "OUTPUT_FILE", str(output)), \
                 patch.object(original.urllib.request, "urlopen", return_value=io.BytesIO(xml)), \
                 contextlib.redirect_stdout(io.StringIO()):
                original.build_dict_from_ogsl()
            text = output.read_text(encoding="utf-8")
            self.assertTrue(text.endswith("𒀀\ta\n"))
            self.assertEqual(text.count("𒀀\ta\n"), 1)
            self.assertIn('version: "4.0 (Crash-Free)"', text)
            self.assertNotIn("import_tables", text)

    def test_namespace_local_name(self):
        element = original.ET.fromstring('<x:sign xmlns:x="urn:test"/>')
        self.assertEqual(original.get_tag_name(element), "sign")
