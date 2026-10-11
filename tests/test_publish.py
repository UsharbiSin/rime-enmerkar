# 𒁀𒀀𒊒𒌝
from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from tools import publish_release as release

SHA = "a" * 40
ENVIRONMENT = {"GITHUB_ACTIONS": "true", "GITHUB_REF": "refs/heads/𒁼",
               "GITHUB_REPOSITORY": "example/project", "GITHUB_SHA": SHA}


class PublishTests(unittest.TestCase):
    def test_fails_outside_stable_actions_job(self):
        for environment in ({}, dict(ENVIRONMENT, GITHUB_REF="refs/pull/1/merge"),
                            dict(ENVIRONMENT, GITHUB_REF="refs/heads/𒆕"),
                            dict(ENVIRONMENT, GITHUB_SHA="bad")):
            with self.subTest(environment=environment), \
                 patch.dict(release.os.environ, environment, clear=True), \
                 patch.object(release, "gh") as gh, self.assertRaises(RuntimeError):
                release.publish()
            gh.assert_not_called()

    def test_gh_missing_is_distinguished_from_other_failure(self):
        missing = subprocess.CompletedProcess([], 1, "", "gh: Not Found (HTTP 404)")
        forbidden = subprocess.CompletedProcess([], 1, "", "gh: Forbidden (HTTP 403)")
        with patch.object(release.subprocess, "run", return_value=missing):
            self.assertIsNone(release.gh("api", "example", missing_ok=True))
        with patch.object(release.subprocess, "run", return_value=forbidden):
            with self.assertRaises(RuntimeError):
                release.gh("api", "example", missing_ok=True)

    def test_published_version_is_not_modified(self):
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", return_value=SHA), \
             patch.object(release, "api", return_value={"draft": False}), \
             patch.object(release, "build") as build, \
             patch.object(release, "gh") as gh:
            self.assertFalse(release.publish())
            build.assert_not_called()
            gh.assert_not_called()

    def test_different_tag_target_is_rejected(self):
        responses = [None, {"object": {"type": "commit", "sha": "b" * 40}}]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "api", side_effect=responses), \
             patch.object(release, "build") as build, self.assertRaises(RuntimeError):
            release.publish()
        build.assert_not_called()

    def test_new_release_is_drafted_then_published(self):
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "api", return_value=None), \
             patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
             patch.object(release, "gh") as gh:
            self.assertTrue(release.publish())
        calls = gh.call_args_list
        self.assertEqual(len(calls), 2)
        self.assertEqual(calls[0].args[:2], ("release", "create"))
        self.assertIn("--draft", calls[0].args)
        self.assertIn(SHA, calls[0].args)
        self.assertEqual(calls[1].args[:2], ("release", "edit"))
        self.assertIn("--draft=false", calls[1].args)
        self.assertIn("--latest", calls[1].args)

    def test_existing_draft_can_resume_same_commit(self):
        responses = [{"draft": True, "target_commitish": SHA}, None]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "api", side_effect=responses), \
             patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
             patch.object(release, "gh") as gh:
            self.assertTrue(release.publish())
        self.assertEqual(gh.call_args_list[0].args[:2], ("release", "upload"))
        self.assertIn("--clobber", gh.call_args_list[0].args)
