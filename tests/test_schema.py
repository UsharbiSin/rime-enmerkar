# 𒁀𒀀𒊒𒌝.
from collections import defaultdict
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import tempfile
import unittest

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
        if len(code) != 1 or not code.isdigit():
            self.assertFalse(output["PASSTHROUGH"])
        return output

    def assert_commit(self, code, expected):
        output = self.probe(code)
        self.assertEqual(output["COMMIT"], [expected])
        self.assertFalse(output["CANDIDATE"])

    def test_sign_readings(self):
        for code, sign in [("a", "𒀀"), ("en", "𒂗"), ("me", "𒈨"),
                           ("ir", "𒅕"), ("kar", "𒃸"), ("fa", "𒊭"), ("v", "𒄑𒉌")]:
            with self.subTest(code=code):
                self.assertIn(sign, self.probe(code)["CANDIDATE"])

    def test_symbol_shortcuts(self):
        rows = (ROOT / "rime/enmerkar_symbols.dict.yaml").read_text().split("...\n", 1)[1]
        for row in rows.splitlines():
            if not row.strip():
                continue
            sign, code = row.split("\t")
            with self.subTest(code=code):
                self.assert_commit(code + " ", sign)

    def test_digits_compose_until_space(self):
        for code, preedit, sign in [
            ("e2", "e₂", "𒂍"), ("du2", "du₂", "𒌅"), ("du10", "du₁₀", "𒄭"),
            ("du25", "du₂₅", "𒀲𒀴"), ("fa3", "ša₃", "𒊮"), ("dam0", "dam₀", "𒂖"),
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
            ("emegir", "emevgir2", "emeₓgir₂", "𒅨"),
            ("udifgun", "uvdifgun3", "uₓdišgun₃", "𒁹𒁯"),
            ("dede", "devdev", "deₓdeₓ", "𒌉𒌉"),
        ]:
            with self.subTest(code=code):
                menu = self.probe(base)
                self.assertIn((sign, reading), zip(menu["CANDIDATE"], menu["COMMENT"]))
                self.assertEqual(self.probe(code)["PREEDIT"], [reading])
                self.assert_commit(code + " ", sign)
        self.assertEqual(self.probe("duv")["PREEDIT"], ["duₓ"])
        self.assertEqual(self.probe("v")["PREEDIT"], ["v"])

    def test_missing_index_is_not_split_into_two_readings(self):
        output = self.probe("du18")
        self.assertFalse(output["COMMIT"])
        self.assertFalse(output["CANDIDATE"])
        self.assert_commit("du18{BackSpace}0 ", "𒄭")

    def test_digits_do_not_start_a_reading(self):
        for digit in "0123456789":
            with self.subTest(digit=digit):
                output = self.probe(digit)
                self.assertEqual(output["PASSTHROUGH"], [digit])
                self.assertFalse(output["COMMIT"])
                self.assertFalse(output["CANDIDATE"])
                self.assertFalse(any(output["PREEDIT"]))

    def test_numeric_order_across_pages(self):
        output = self.probe("du")
        indices = ["", *range(2, 18), 19, 20, 24, 25, 26, "x", "x", "x", "x"]
        subscripts = str.maketrans("0123456789x", "₀₁₂₃₄₅₆₇₈₉ₓ")
        expected = ["du" + str(i).translate(subscripts) for i in indices]
        self.assertEqual(output["COMMENT"][:len(expected)], expected)
        self.assertEqual(output["CANDIDATE"][:3], ["𒁺", "𒌅", "𒆕"])
        self.assertEqual(output["CANDIDATE"][22:26], ["𒁲", "𒄸", "𒇽", "𒋀𒅁"])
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
                self.assertIn((sign, code), zip(output["CANDIDATE"], output["COMMENT"]))
