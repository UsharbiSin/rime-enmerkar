# 𒁀𒀀𒊒𒌝.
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
            "patch:\n  schema_list:\n    - schema: enmerkar\n", encoding="utf-8")
        subprocess.run(["rime_deployer", "--build", str(cls.user), str(cls.shared),
                        str(cls.user / "build")], check=True, capture_output=True,
                       text=True, timeout=120)
        cls.probe_binary = cls.directory / "rime_probe"
        flags = subprocess.check_output(
            ["pkg-config", "--cflags", "--libs", "rime"], text=True)
        subprocess.run([cls.compiler, "-std=c++17", str(ROOT / "tests/rime_probe.cc"),
                        "-o", str(cls.probe_binary), *shlex.split(flags)], check=True,
                       capture_output=True, text=True, timeout=90)

    def probe(self, code, expected, committed=False):
        result = subprocess.run([str(self.probe_binary), str(self.user), str(self.shared),
                                 code, expected], capture_output=True, text=True,
                                timeout=30)
        self.assertEqual(result.returncode, 0, (code, expected, result.stdout, result.stderr))
        self.assertNotIn("Error loading table", result.stderr)
        self.assertNotIn("Error opening table file", result.stderr)
        if committed:
            self.assertIn(f"COMMIT\t{expected}", result.stdout.splitlines())

    def test_sign_readings(self):
        for code, sign in [("a", "𒀀"), ("en", "𒂗"), ("me", "𒈨"),
                           ("ir", "𒅕"), ("kar", "𒃸"), ("fa", "𒊭"), ("v", "𒄑𒉌")]:
            with self.subTest(code=code): self.probe(code, sign)

    def test_symbol_shortcuts(self):
        rows = (ROOT / "rime/enmerkar_symbols.dict.yaml").read_text().split("...\n", 1)[1]
        for row in rows.splitlines():
            if not row.strip():
                continue
            sign, code = row.split("\t")
            with self.subTest(code=code):
                self.probe(code, sign)

    def test_numeric_candidate_selection(self):
        self.probe("a1", "𒀀", committed=True)

    def test_space_commit(self):
        self.probe("a ", "𒀀", committed=True)

    def test_numeric_only_signs_are_reachable(self):
        for code, sign in (("noneovereight", "𒑟"),
                           ("noneoversix", "𒑡"), ("noneoverfour", "𒑢")):
            with self.subTest(code=code):
                self.probe(code, sign)
