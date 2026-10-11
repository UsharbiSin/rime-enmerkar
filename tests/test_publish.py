# 𒁀𒀀𒊒𒌝
import json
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
             patch.object(release, "find_release", return_value={"draft": False}), \
             patch.object(release, "build") as build, \
             patch.object(release, "gh") as gh:
            self.assertFalse(release.publish())
            build.assert_not_called()
            gh.assert_not_called()

    def test_different_tag_target_is_rejected(self):
        responses = [{"object": {"type": "commit", "sha": "b" * 40}}]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
             patch.object(release, "api", side_effect=responses), \
             patch.object(release, "build") as build, self.assertRaises(RuntimeError):
            release.publish()
        build.assert_not_called()

    def test_new_release_is_drafted_then_published(self):
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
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
        draft = {"draft": True, "target_commitish": SHA}
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=draft), \
             patch.object(release, "api", return_value=None), \
             patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
             patch.object(release, "gh") as gh:
            self.assertTrue(release.publish())
        self.assertEqual(gh.call_args_list[0].args[:2], ("release", "upload"))
        self.assertIn("--clobber", gh.call_args_list[0].args)

    def test_lookup_finds_drafts_across_paginated_results(self):
        draft = {"tag_name": "𒑱.𒁹.𒑱", "draft": True, "target_commitish": SHA}
        pages = [[{"tag_name": "other", "draft": False}], [draft]]
        with patch.object(release, "gh", return_value=json.dumps(pages)) as gh:
            self.assertEqual(release.find_release("example/project", draft["tag_name"]), draft)
        gh.assert_called_once_with(
            "api", "--paginate", "--slurp", "repos/example/project/releases?per_page=100")

    def test_release_list_failure_is_not_an_absent_release(self):
        with patch.object(release, "gh", side_effect=RuntimeError("HTTP 403")):
            with self.assertRaisesRegex(RuntimeError, "HTTP 403"):
                release.find_release("example/project", "𒑱.𒁹.𒑱")

    def assert_publish_retry(self):
        state = {"draft": None, "edit_attempts": 0}

        def github(*args, **kwargs):
            if args[:3] == ("api", "--paginate", "--slurp"):
                return json.dumps([[], [state["draft"]] if state["draft"] else []])
            if args[0] == "api" and "/releases/tags/" in args[1]:
                return None
            if args[0] == "api" and "/git/ref/tags/" in args[1]:
                return None
            if args[:2] == ("release", "create"):
                if state["draft"] is not None:
                    raise RuntimeError("Duplicate release")
                state["draft"] = {"tag_name": args[2], "draft": True,
                                  "target_commitish": SHA}
            elif args[:2] == ("release", "edit"):
                state["edit_attempts"] += 1
                if state["edit_attempts"] == 1:
                    raise RuntimeError("Simulated interruption before publication")
                state["draft"]["draft"] = False
            elif args[:2] != ("release", "upload"):
                raise AssertionError(args)
            return ""

        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, "", SHA, ""]), \
             patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
             patch.object(release, "gh", side_effect=github) as gh:
            with self.assertRaisesRegex(RuntimeError, "interruption"):
                release.publish()
            self.assertTrue(state["draft"]["draft"])
            self.assertTrue(release.publish())
            self.assertFalse(state["draft"]["draft"])
        calls = [call.args[:2] for call in gh.call_args_list]
        self.assertEqual(calls.count(("release", "create")), 1)
        self.assertEqual(calls.count(("release", "upload")), 1)
        self.assertEqual(calls.count(("release", "edit")), 2)
        expected = release.format_version(release.read_version())
        for call in gh.call_args_list:
            if call.args[0] == "release":
                self.assertEqual(call.args[2], expected)

    def test_publish_retry_resumes_after_draft_publication_failure(self):
        self.assert_publish_retry()

    def test_publish_retry_uses_future_cuneiform_version(self):
        with patch.object(release, "read_version", return_value=(1, 60, 0)):
            self.assert_publish_retry()

    def test_annotated_tags_are_resolved_before_publishing(self):
        for count in (1, 2, release.MAX_TAG_DEPTH):
            with self.subTest(depth=count):
                chain = [{"object": {"type": "tag", "sha": f"{i:040x}"}}
                         for i in range(1, count + 1)]
                chain.append({"object": {"type": "commit", "sha": SHA}})
                with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
                     patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
                     patch.object(release, "find_release", return_value=None), \
                     patch.object(release, "api", side_effect=chain) as api, \
                     patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
                     patch.object(release, "gh") as gh:
                    self.assertTrue(release.publish())
                self.assertEqual(api.call_count, count + 1)
                for i, call in enumerate(api.call_args_list[1:], 1):
                    self.assertEqual(call.args, (f"repos/example/project/git/tags/{i:040x}",))
                self.assertEqual(gh.call_args_list[0].args[:2], ("release", "create"))

    def test_annotated_tag_cannot_select_a_different_commit(self):
        chain = [{"object": {"type": "tag", "sha": "1" * 40}},
                 {"object": {"type": "commit", "sha": "b" * 40}}]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
             patch.object(release, "api", side_effect=chain) as api, \
             patch.object(release, "build") as build, \
             patch.object(release, "gh") as gh, self.assertRaises(RuntimeError):
            release.publish()
        self.assertEqual(api.call_count, 2)
        build.assert_not_called()
        gh.assert_not_called()

    def test_invalid_tag_chains_do_not_publish(self):
        cycle = {"object": {"type": "tag", "sha": "1" * 40}}
        chains = [
            [{"object": {"type": "tree", "sha": SHA}}],
            [{"object": {"type": "blob", "sha": SHA}}],
            [{"object": {"type": "tag", "sha": "../bad"}}],
            [{"object": {"type": "tag", "sha": None}}],
            [cycle, cycle], [cycle, None], [{}],
        ]
        for chain in chains:
            with self.subTest(chain=chain), \
                 patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
                 patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
                 patch.object(release, "find_release", return_value=None), \
                 patch.object(release, "api", side_effect=chain), \
                 patch.object(release, "build") as build, \
                 patch.object(release, "gh") as gh, self.assertRaises(RuntimeError):
                release.publish()
            build.assert_not_called()
            gh.assert_not_called()

    def test_tag_lookup_errors_abort_publishing(self):
        chain = [{"object": {"type": "tag", "sha": "1" * 40}}, RuntimeError("HTTP 403")]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
             patch.object(release, "api", side_effect=chain), \
             patch.object(release, "build") as build, \
             self.assertRaisesRegex(RuntimeError, "HTTP 403"):
            release.publish()
        build.assert_not_called()

    def test_tag_chain_depth_is_bounded(self):
        chain = [{"object": {"type": "tag", "sha": f"{i:040x}"}}
                 for i in range(1, 4)]
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
             patch.object(release, "MAX_TAG_DEPTH", 2), \
             patch.object(release, "api", side_effect=chain) as api, \
             patch.object(release, "build") as build, self.assertRaises(RuntimeError):
            release.publish()
        self.assertEqual(api.call_count, 3)
        build.assert_not_called()

    def test_matching_lightweight_tag_is_accepted(self):
        reference = {"object": {"type": "commit", "sha": SHA}}
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=None), \
             patch.object(release, "api", return_value=reference) as api, \
             patch.object(release, "build", return_value=Path("dist/rime-enmerkar.zip")), \
             patch.object(release, "gh"):
            self.assertTrue(release.publish())
        self.assertEqual(api.call_count, 1)

    def test_draft_for_a_different_commit_is_rejected(self):
        draft = {"draft": True, "target_commitish": "b" * 40}
        with patch.dict(release.os.environ, ENVIRONMENT, clear=True), \
             patch.object(release.subprocess, "check_output", side_effect=[SHA, ""]), \
             patch.object(release, "find_release", return_value=draft), \
             patch.object(release, "api", return_value=None), \
             patch.object(release, "build") as build, self.assertRaises(RuntimeError):
            release.publish()
        build.assert_not_called()
