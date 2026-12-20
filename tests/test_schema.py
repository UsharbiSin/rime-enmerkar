# 𒁀𒀀𒊒𒌝.
from collections import defaultdict
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import unittest

from tools.keyboard import DIRECT, SHIFT_DIRECT

ROOT = Path(__file__).resolve().parents[1]


class SchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.shared = Path(os.environ.get("RIME_SHARED_DIR", "/usr/share/rime-data"))
        cls.compiler = shutil.which("c++")
        required = [shutil.which("rime_deployer"), shutil.which("pkg-config"),
                    cls.compiler, (cls.shared / "default.yaml").is_file()]
        if not all(required):
            if os.environ.get("ENMERKAR_REQUIRE_RIME") == "1":
                raise RuntimeError("RIME integration dependencies are missing")
            raise unittest.SkipTest("RIME, rime-data, pkg-config and C++ are required")
        (ROOT / ".cache").mkdir(exist_ok=True)
        temporary = tempfile.TemporaryDirectory(prefix="enmerkar-", dir=ROOT / ".cache")
        cls.addClassCleanup(temporary.cleanup)
        cls.directory = Path(temporary.name)
        cls.user = cls.directory / "user"
        cls.user.mkdir()
        for path in (ROOT / "rime").glob("*.yaml"):
            shutil.copy2(path, cls.user / path.name)
        (cls.user / "default.custom.yaml").write_text(
            'patch:\n  schema_list:\n    - schema: enmerkar\n  "menu/page_size": 5\n',
            encoding="utf-8")
        subprocess.run(["rime_deployer", "--build", str(cls.user), str(cls.shared),
                        str(cls.user / "build")], check=True, capture_output=True,
                       text=True, timeout=120)
        cls.probe_binary = cls.directory / "rime_probe"
        flags = subprocess.check_output(
            ["pkg-config", "--cflags", "--libs", "rime"], text=True)
        subprocess.run([cls.compiler, "-std=c++17", str(ROOT / "tests/rime_probe.cc"),
                        "-o", str(cls.probe_binary), *shlex.split(flags)], check=True,
                       capture_output=True, text=True, timeout=90)

    def probe(self, code):
        result = subprocess.run([str(self.probe_binary), str(self.user), str(self.shared),
                                 code], capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, (code, result.stdout, result.stderr))
        self.assertNotIn("Error loading table", result.stderr)
        self.assertNotIn("Error opening table file", result.stderr)
        output = defaultdict(list)
        for line in result.stdout.splitlines():
            key, value = line.split("\t", 1)
            output[key].append(value)
        self.assertFalse(output["PASSTHROUGH"])
        return output

    def assert_commit(self, code, expected):
        output = self.probe(code)
        self.assertEqual(output["COMMIT"], [expected])
        self.assertFalse(output["CANDIDATE"])

    def test_sign_readings(self):
        for code, sign in [("a", "𒀀"), ("en", "𒂗"), ("me", "𒈨"),
                           ("ir", "𒅕"), ("kar", "𒃸"), ("ca", "𒊭"), ("v=", "𒄑𒉌")]:
            with self.subTest(code=code):
                self.assertIn(sign, self.probe(code)["CANDIDATE"])

    def test_direct_transliteration_needs_no_space(self):
        for code, sign in SHIFT_DIRECT.items():
            with self.subTest(code=code):
                self.assert_commit(code, sign)

    def test_continuous_shift_examples(self):
        self.assert_commit("carrum ", "𒈗")
        self.assert_commit("CARRUM", "šarrum")
        self.assert_commit("KU#SIG!&", "ku₃sig₁₇")
        self.assert_commit("CARRUMca ", "šarrum𒊭")

    def test_caps_lock_examples_commit_immediately(self):
        for code, text in [("Lock+c", "š"), ("Lock+Shift+c", "Š"),
                           ("Lock+1", "₁"), ("Lock+6", "₆"), ("Lock+KP_6", "₆")]:
            with self.subTest(code=code):
                output = self.probe("{" + code + "}")
                self.assertEqual(output["COMMIT"], [text])
                self.assertFalse(output["CANDIDATE"])
                self.assertFalse(output["PREEDIT"])

    def test_caps_lock_alphabet(self):
        for keys in ("abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"):
            with self.subTest(keys=keys):
                self.assert_commit("".join("{Lock+" + k + "}" for k in keys),
                                   "abšdefgḫiŋklmnśpqrstuvwₓyz")
                self.assert_commit("".join("{Lock+Shift+" + k + "}" for k in keys),
                                   "ABŠDEFGḪIŊKLMNŚPQRSTUVWXYZ")
        self.assert_commit("{Lock+comma}{Lock+period}{Lock+apostrophe}", "ṣṭʾ")
        for symbols in ("{Lock+Shift+less}{Lock+Shift+greater}",
                        "{Lock+Shift+comma}{Lock+Shift+period}"):
            self.assert_commit(symbols, "ṢṬ")

    def test_number_row_and_keypad_give_subscripts(self):
        for prefix in ("Lock+", "Lock+KP_"):
            keys = "".join("{" + prefix + k + "}" for k in "1234567890")
            self.assert_commit(keys, "₁₂₃₄₅₆₇₈₉₀")
        self.assert_commit("{Shift+asciicircum}{Shift+underscore}", "₆-")
        self.assert_commit("{Shift+6}{Shift+minus}", "₆-")
        self.assert_commit("du6 ", "𒇯")

    def test_all_marked_vowels_commit_on_the_second_key(self):
        for mark, outputs in (("underscore", "āēīōū"), ("asciicircum", "âêîôû")):
            prefix = "{Lock+Shift+" + mark + "}"
            for key, glyph in zip("aeiou", outputs, strict=True):
                for modifier, result in (("Lock+", glyph), ("Lock+Shift+", glyph.upper())):
                    with self.subTest(mark=mark, key=key, modifier=modifier):
                        code = key if "Shift" in modifier else key.upper()
                        output = self.probe(prefix + "{" + modifier + code + "}")
                        self.assertEqual(output["COMMIT"], [result])
                        self.assertFalse(output["CANDIDATE"])
                        self.assertFalse(output["PREEDIT"])

    def test_vowel_prefixes_and_alternate_key_reports(self):
        self.assert_commit("{Lock+Shift+minus}{Lock+a}{Lock+Shift+6}{Lock+Shift+U}", "āÛ")
        self.assert_commit("{Lock+underscore}{Lock+I}{Lock+asciicircum}{Lock+O}", "īô")
        self.assert_commit("{Lock+O}{Lock+Shift+o}{Lock+Shift+minus}{Lock+O}"
                           "{Lock+Shift+6}{Lock+Shift+o}", "śŚōÔ")
        self.assert_commit("{Lock+B}{Lock+Shift+underscore}{Lock+I}"
                           "{Lock+T}{Lock+U}{Lock+M}{Lock+2}", "bītum₂")

    def test_caps_lock_installation_example(self):
        keys = ("{Lock+Shift+underscore}{Lock+A}{Lock+Shift+underscore}{Lock+Shift+a}"
                "{Lock+Shift+asciicircum}{Lock+A}{Lock+Shift+asciicircum}{Lock+Shift+a}"
                "{Lock+1}{Lock+6}")
        self.assert_commit(keys, "āĀâÂ₁₆")

    def test_prefix_waits_and_can_be_cancelled(self):
        for mark, expected in (("minus", "_"), ("6", "^")):
            prefix = "{Lock+Shift+" + mark + "}"
            pending = self.probe(prefix)
            self.assertFalse(pending["COMMIT"])
            self.assertFalse(pending["CANDIDATE"])
            self.assertEqual(pending["PREEDIT"], [expected])
            for key in ("Lock+Escape", "Lock+BackSpace", "Lock+Shift+Escape",
                        "Lock+Shift+BackSpace"):
                self.assert_commit(prefix + "{" + key + "}{Lock+O}", "ś")
            self.assert_commit(prefix + "{Lock+space}", expected)
            self.assert_commit(prefix + "{Lock+Return}", expected)
            self.assert_commit(prefix + "{Lock+Caps_Lock}ca ", "𒊭")
            self.assert_commit(prefix + "{Caps_Lock}ca ", "𒊭")

    def test_caps_lock_transitions_do_not_expose_internal_codes(self):
        self.assert_commit("{Lock+Shift+c}{Lock+Shift+minus}{Lock+A}{Lock+R}{Lock+U}ca ",
                           "Šāru𒊭")
        self.assert_commit("du{Down}{Lock+Shift+c}{Lock+1}", "𒌅Š₁")
        self.assert_commit("du{Down}{Caps_Lock}{Lock+Shift+minus}{Lock+A}", "𒌅ā")
        self.assert_commit("du{Down}{Lock+A}", "𒌅a")
        self.assert_commit("du{Down}{Lock+Return}", "𒌅")
        self.assert_commit("du10{Lock+C}", "𒄭š")
        self.assert_commit("[C", "[š")
        self.assert_commit("[1 ", "[𒁹")
        self.assert_commit("du][ ", "𒁺")
        self.assert_commit("du5= ", "𒂆")
        self.assert_commit("gu7- ", "𒅗")

    def test_semicolon_is_cuneiform_punctuation(self):
        self.assertEqual(self.probe(";")["PREEDIT"], [":"])
        self.assert_commit("; ", "𒑱")
        self.assert_commit(";v1 ", "𒑲")
        for code in (";f", ";c", ";a", ";x", ";2", ";sz"):
            with self.subTest(code=code):
                output = self.probe(code)
                self.assertFalse(output["COMMIT"])
                self.assertFalse(output["CANDIDATE"])

    def test_qwerty_keys(self):
        for keys, reading, glyph in [
            ("ca", "ša", "𒊭"), (",a", "ṣa", "𒍝"), (".up", "ṭup", "𒁾"),
            ("jal2", "ŋal₂", "𒅅"), ("ya", "ya", "𒉿"), ("'a", "ʾa", "𒀪"),
            ("oa", "śa", "𒊓"), ("ha", "ḫa", "𒄩"), ("carrum", "šarrum", "𒈗"),
        ]:
            with self.subTest(keys=keys):
                self.assertEqual(self.probe(keys)["PREEDIT"], [reading])
                self.assert_commit(keys + " ", glyph)
        for key, glyph in [("d", "𒀭"), ("f", "𒊩"), ("m", "𒁹")]:
            self.assert_commit(key + " ", glyph)
        self.assertNotIn("𒊭", self.probe("fa")["CANDIDATE"])

    def test_oracc_eng_and_y_are_distinct_across_modes(self):
        for keys, reading, sign in [
            ("dijir", "diŋir", "𒀭"), ("ju10", "ŋu₁₀", "𒈬"),
            ("ja3", "ŋa₃", "𒃷"), ("ya3", "ya₃", "𒉌"),
            ("aja2", "aŋa₂", "𒉘"), ("aya2", "aya₂", "𒀀"),
            ("aja3", "aŋa₃", "𒂆"), ("aya3", "aya₃", "𒌨"),
            ("jaxv1", "ŋaₓv1", "𒂍"), ("yaxv1", "yaₓv1", "𒀀𒀀"),
            ("ja10", "ŋa₁₀", "𒀀"), ("ya10", "ya₁₀", "𒀀"),
            ("pirij=", "piriŋ+", "𒊌"),
        ]:
            with self.subTest(keys=keys):
                self.assertEqual(self.probe(keys)["PREEDIT"], [reading])
                self.assert_commit(keys + " ", sign)
        self.assertEqual(self.probe("ja")["COMMENT"][0], "ŋa₂")
        self.assertEqual(self.probe("ya")["COMMENT"][0], "ya")
        self.assert_commit("JY", "ŋy")
        self.assert_commit("{Lock+j}{Lock+y}{Lock+Shift+j}{Lock+Shift+y}", "ŋyŊY")
        self.assert_commit("ja2{Lock+y}ya{Lock+j}", "𒂷y𒉿ŋ")

    def test_akkadian_glide_readings(self):
        for keys, glyph in {
            "ya": "𒉿", "ye": "𒉿", "yi": "𒉿", "yu": "𒉿", "ya3": "𒉌",
            "ya4": "𒎎", "ya10": "𒀀", "yaxv1": "𒀀𒀀", "yaxv2": "𒌓𒉌",
            "yi2": "𒅀", "yi3": "𒂊",
        }.items():
            with self.subTest(keys=keys):
                self.assert_commit(keys + " ", glyph)
        self.assert_commit("CIPRIYA", "šipriya")

    def test_custom_eng_key_round_trip(self):
        previous = self.user
        with tempfile.TemporaryDirectory(dir=self.directory) as tmp:
            self.user = Path(tmp)
            try:
                for name in ("enmerkar.dict.yaml", "enmerkar.schema.yaml", "default.custom.yaml"):
                    shutil.copy2(previous / name, self.user / name)
                patch = self.user / "enmerkar.custom.yaml"
                for index, key in enumerate(("j", "y", "j")):
                    patch.write_text(
                        'patch:\n  "key_binder/bindings/+": '
                        '{ __include: enmerkar.schema:/eng_key/' + key + ' }\n',
                        encoding="utf-8")
                    os.utime(patch, (1700000000 + index,) * 2)
                    subprocess.run(["rime_deployer", "--build", str(self.user),
                                    str(self.shared), str(self.user / "build")],
                                   check=True, capture_output=True, timeout=120)
                    other = "y" if key == "j" else "j"
                    self.assertEqual(self.probe(key + "al2")["PREEDIT"], ["ŋal₂"])
                    self.assertEqual(self.probe(other + "a")["PREEDIT"], ["ya"])
                    for code, glyph in ((key + "al2", "𒅅"), (key + "a3", "𒃷"),
                                        (other + "a3", "𒉌"), ("piri" + key + "=", "𒊌"),
                                        ("di" + key + "ir", "𒀭"), ("du10", "𒄭")):
                        self.assert_commit(code + " ", glyph)
                    self.assert_commit(key.upper() + other.upper(), "ŋy")
                    for k, pair in ((key, "ŋŊ"), (other, "yY")):
                        for reported in (k, k.upper()):
                            self.assert_commit("{Shift+" + reported + "}", pair[0])
                            self.assert_commit("{Lock+" + reported + "}{Lock+Shift+"
                                               + reported + "}", pair)
                    self.assert_commit("du{Down}{Lock+" + key + "}", "𒌅ŋ")
            finally:
                self.user = previous

    def test_shift_keys(self):
        for key, expected in [("C", "š"), ("<", "ṣ"), (">", "ṭ"), ("J", "ŋ"),
                              ("X", "ₓ"), ("Y", "y"), ('"', "ʾ"), ("@", "₂")]:
            with self.subTest(key=key):
                self.assert_commit(key, expected)
        self.assert_commit("A", "a")
        self.assert_commit("~", "⫶")
        self.assert_commit(":", ":")

    def test_oracc_readings_keep_their_indices(self):
        for keys, alias, expected in [
            ("ca", "sza", "ša"), (",a", "s,a", "ṣa"), (".up", "t,up", "ṭup"),
            ("oa", "ssa", "śa"), ("ca3", "sza3", "ša₃"), ("ao", "ass", "aś"),
            ("caman=", "szaman=", "šaman+"), ("ance-", "ansze-", "anše-"),
        ]:
            with self.subTest(keys=keys, alias=alias):
                first, other = self.probe(keys), self.probe(alias)
                self.assertEqual(other["PREEDIT"], [expected])
                self.assertEqual(other["PREEDIT"], first["PREEDIT"])
                self.assertEqual(other["CANDIDATE"], first["CANDIDATE"])
                self.assertEqual(other["COMMENT"], first["COMMENT"])
                self.assert_commit(alias + " ", first["CANDIDATE"][0])
        self.assert_commit("sza{Down} " * 3 + "sza ", "𒃻𒃻𒃻𒊭")

    def test_mixed_spellings_and_literal_double_s(self):
        for code in ("gicmac", "giszmac", "gicmasz", "giszmasz"):
            with self.subTest(code=code):
                self.assertEqual(self.probe(code)["PREEDIT"], ["gišmaš"])
                self.assert_commit(code + " ", "𒀣")
        for code, display in (("lamassu", "lamassu"), ("dussa2", "dussa₂")):
            self.assertEqual(self.probe(code)["PREEDIT"], [display])

    def test_digits_compose_until_space(self):
        for code, preedit, sign in [
            ("e2", "e₂", "𒂍"), ("du2", "du₂", "𒌅"), ("du10", "du₁₀", "𒄭"),
            ("du25", "du₂₅", "𒀲𒀴"), ("ca3", "ša₃", "𒊮"), ("dam0", "dam₀", "𒂖"),
            ("ku3sig17", "ku₃sig₁₇", "𒆬𒄀"), ("du{KP_1}{KP_0}", "du₁₀", "𒄭"),
        ]:
            with self.subTest(code=code):
                output = self.probe(code)
                self.assertFalse(output["COMMIT"])
                self.assertEqual(output["PREEDIT"], [preedit])
                self.assertEqual(output["CANDIDATE"][0], sign)
                self.assert_commit(code + " ", sign)

    def test_partial_index_and_backspace(self):
        output = self.probe("a1")
        self.assertFalse(output["COMMIT"])
        self.assertEqual(output["PREEDIT"], ["a₁"])
        self.assertIn("𒊷", output["CANDIDATE"])
        self.assert_commit("du2{BackSpace}3 ", "𒆕")
        self.assert_commit("du10{BackSpace}1 ", "𒅗")

    def test_unknown_indices_in_compound_readings(self):
        for base, code, reading, sign in [
            ("emegir", "emexgir2", "emeₓgir₂", "𒅨"),
            ("udicgun", "uxdicgun3", "uₓdišgun₃", "𒁹𒁯"),
            ("dede", "dexdex", "deₓdeₓ", "𒌉𒌉"),
        ]:
            with self.subTest(code=code):
                menu = self.probe(base)
                self.assertIn((sign, reading), zip(menu["CANDIDATE"], menu["COMMENT"]))
                self.assertEqual(self.probe(code)["PREEDIT"], [reading])
                self.assert_commit(code + " ", sign)
        self.assertEqual(self.probe("dux")["PREEDIT"], ["duₓ"])
        self.assertEqual(self.probe("duxv2")["PREEDIT"], ["duₓv2"])

    def test_missing_index_is_not_split_into_two_readings(self):
        output = self.probe("du18")
        self.assertFalse(output["COMMIT"])
        self.assertFalse(output["CANDIDATE"])
        self.assert_commit("du18{BackSpace}0 ", "𒄭")

    def test_quantities_fractions_and_list_numbers(self):
        for code, preedit, sign in [
            ("1", "1", "𒁹"), ("30", "30", "𒌍"), ("1/2", "1/2", "𒈦"),
            ("1/8", "1/8", "𒑟"), ("1ban2", "1ban₂", "𒑏"),
            ("xmzl164", "xmzl164", "𒂗"), ("xmea99", "xmea99", "𒂗"),
            ("{KP_3}{KP_0}", "30", "𒌍"), ("{KP_1}{KP_Divide}{KP_2}", "1/2", "𒈦"),
        ]:
            with self.subTest(code=code):
                output = self.probe(code)
                self.assertFalse(output["COMMIT"])
                self.assertEqual(output["PREEDIT"], [preedit])
                self.assert_commit(code + " ", sign)

    def test_forms_and_pagination(self):
        for keys, sign in (("gu7-", "𒅗"), ("du5=", "𒂆"), ("du5+", "𒂆"),
                           ("du5", "𒂅"), ("a2-", "𒁕"), ("ha=", "𒄫")):
            with self.subTest(keys=keys):
                self.assert_commit(keys + " ", sign)
        self.assertEqual(self.probe("du5=")["PREEDIT"], ["du₅+"])
        self.assert_commit("du] ", "𒇯")
        self.assert_commit("du][ ", "𒁺")
        self.assert_commit("du{Page_Down}{Page_Up}{Return}", "𒁺")
        self.assert_commit("du2{KP_Enter}", "𒌅")
        self.assert_commit("/ ", "\u200b")
        self.assert_commit("/v1 ", "𒑰")

    def test_all_dictionary_first_choices_commit_only_on_space(self):
        expected = {}
        rows = (ROOT / "rime/enmerkar.dict.yaml").read_text(encoding="utf-8")
        for row in rows.split("...\n", 1)[1].splitlines():
            sign, code, _ = row.split("\t")
            if code not in DIRECT:
                expected.setdefault(code, sign)
        result = subprocess.run([str(self.probe_binary), str(self.user), str(self.shared)],
                                input="\n".join(expected) + "\n", text=True,
                                encoding="utf-8", capture_output=True, timeout=180)
        self.assertEqual(result.returncode, 0, result.stderr)
        results = [r.split("\t", 1) for r in result.stdout.splitlines()]
        self.assertEqual(len(results), len(expected))
        for (code, sign), pair in zip(expected.items(), results):
            self.assertEqual(pair, [code, sign])

    def test_variant_numbers_sort_numerically(self):
        expected = ["𒄸", "𒇧", "𒇽", "𒋀𒅁"]
        self.assertEqual(self.probe("dux")["CANDIDATE"][:4], expected)
        for number, sign in enumerate(expected, 1):
            self.assert_commit(f"duxv{number} ", sign)
        self.assertEqual(self.probe("gurx")["CANDIDATE"][8:11], ["𒌅", "𒌈", "𒌋𒂵"])
        self.assert_commit("gurxv10 ", "𒌈")

    def test_numeric_order_across_pages(self):
        output = self.probe("du")
        indices = ["", *range(2, 18), 19, 20, 24, 25, 26]
        subscripts = str.maketrans("0123456789x", "₀₁₂₃₄₅₆₇₈₉ₓ")
        expected = ["du" + str(i).translate(subscripts) for i in indices]
        expected.extend(f"duₓv{i}" for i in range(1, 5))
        self.assertEqual(output["COMMENT"][:len(expected)], expected)
        self.assertEqual(output["CANDIDATE"][:3], ["𒁺", "𒌅", "𒆕"])
        self.assertEqual(output["CANDIDATE"][22:26], ["𒄸", "𒇧", "𒇽", "𒋀𒅁"])
        self.assert_commit("du= ", "𒇯")
        self.assert_commit("du=- ", "𒁺")

    def test_index_prefix_keeps_numeric_order(self):
        self.assertEqual(self.probe("du1")["CANDIDATE"][:3], ["𒄭", "𒅗", "𒌇"])
        self.assertEqual(self.probe("du2")["CANDIDATE"][:5],
                         ["𒌅", "𒁕", "𒂄", "𒀲𒀴", "𒋛𒀀"])

    def test_zero_ties_and_leading_quantities(self):
        self.assertEqual(self.probe("dam")["COMMENT"][:4],
                         ["dam", "dam₀", "dam₂", "dam₃"])
        self.assertEqual(self.probe("e")["CANDIDATE"][:3], ["𒂊", "𒃬", "𒂍"])
        self.assertEqual(self.probe("u")["COMMENT"][:4], ["u", "u₂", "u₃", "u₄"])

    def test_commits_do_not_change_the_menu(self):
        before = self.probe("du")
        after = self.probe("du{Down} " * 3 + "du10 " * 3 + "du")
        self.assertEqual(after["COMMIT"], ["𒌅𒌅𒌅𒄭𒄭𒄭"])
        reopened = self.probe("du")
        for key in ("CANDIDATE", "COMMENT"):
            self.assertEqual(after[key], before[key])
            self.assertEqual(reopened[key], before[key])

    def test_space_commit(self):
        self.assert_commit("a ", "𒀀")

    def test_numeric_aliases_keep_literal_letters(self):
        for prefix in ("no", "none", "noneov", "noneover"):
            with self.subTest(prefix=prefix):
                self.assertEqual(self.probe(prefix)["PREEDIT"], [prefix])
        for code, sign in (("noneovereight", "𒑟"),
                           ("noneoversix", "𒑡"), ("noneoverfour", "𒑢")):
            with self.subTest(code=code):
                output = self.probe(code)
                self.assertEqual(output["PREEDIT"], [code])
                self.assertIn(sign, output["CANDIDATE"])
