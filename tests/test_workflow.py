# 𒁀𒀀𒊒𒌝
import re
import unittest

from tools.version import ROOT


class WorkflowTests(unittest.TestCase):
    def test_release_runs_share_a_non_replacing_queue(self):
        workflow = (ROOT / ".github/workflows/check-and-release.yml").read_text(
            encoding="utf-8")
        match = re.search(r"(?m)^concurrency:\n((?:[ \t]+[^\n]*\n)+)", workflow)
        self.assertIsNotNone(match)
        block = match.group(1)
        self.assertRegex(block, r"(?m)^  queue: max$")
        self.assertRegex(block, r"(?m)^  cancel-in-progress: false$")
        self.assertIn("${{ github.workflow }}-${{ github.ref }}", block)
