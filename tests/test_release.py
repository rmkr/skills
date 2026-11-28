from __future__ import annotations

import contextlib
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import release

REAL_GITHUB = release.github
ENDPOINT = "repos/example/skills"
ENVIRONMENT = {
    "GITHUB_REF": "refs/heads/main",
    "GITHUB_EVENT_NAME": "push",
    "GITHUB_REPOSITORY": "example/skills",
}


def git(root: Path, *arguments: str) -> str:
    return subprocess.check_output(
        ["git", *arguments], cwd=root, text=True
    ).strip()


class ReleaseTests(unittest.TestCase):
    def setUp(self) -> None:
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        workspace = Path(directory.name)
        self.origin = workspace / "origin"
        self.root = workspace / "checkout"
        self.event = workspace / "event.json"
        git(workspace, "init", "--quiet", "--initial-branch=main", "origin")
        git(self.origin, "config", "user.name", "Release Tests")
        git(self.origin, "config", "user.email", "release@example.test")
        git(self.origin, "config", "commit.gpgSign", "false")
        legacy = self.commit_file("pyproject.toml", '[project]\nversion = "0.3.3"\n')
        migration = self.commit_file("release.toml", 'version = "0.3.3"\n')
        self.commit = self.commit_file("release.toml", 'version = "0.3.4"\n')
        git(workspace, "clone", "--quiet", str(self.origin), str(self.root))
        self.enterContext(patch.dict(
            os.environ, {**ENVIRONMENT, "GITHUB_EVENT_PATH": str(self.event)}
        ))
        self.set_push(migration, self.commit)
        self.legacy = legacy
        self.migration = migration
        self.enterContext(patch.object(release, "default_repo_root", return_value=self.root))
        self.api = self.enterContext(patch.object(release, "github"))
        self.output = self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def commit_file(self, name: str, contents: str) -> str:
        (self.origin / name).write_text(contents)
        git(self.origin, "add", name)
        git(self.origin, "commit", "--quiet", "-m", f"Update {name}")
        return git(self.origin, "rev-parse", "HEAD")

    def set_push(self, before: str, commit: str) -> None:
        git(self.root, "fetch", "--quiet", "origin")
        git(self.root, "checkout", "--quiet", "--detach", commit)
        self.event.write_text(json.dumps({"before": before}))
        os.environ["GITHUB_SHA"] = commit

    def responses(self, pages: list, references: list | None = None) -> None:
        self.api.side_effect = [
            pages,
            [] if references is None else references,
            {"body": "Generated notes"},
            {"html_url": "https://github.com/example/skills/releases/tag/v0.3.4"},
        ]

    def test_new_version_publishes_the_validated_commit(self) -> None:
        self.responses([[]])
        self.assertEqual(release.main(), 0)
        call = self.api.call_args
        self.assertEqual(call.args, ("--method", "POST", f"{ENDPOINT}/releases"))
        self.assertEqual(call.kwargs["data"]["target_commitish"], self.commit)
        self.assertEqual(call.kwargs["data"]["tag_name"], "v0.3.4")
        self.assertEqual(call.kwargs["data"]["body"], "Generated notes")
        self.assertFalse(call.kwargs["data"]["draft"])

    def test_existing_draft_on_a_later_page_is_published(self) -> None:
        self.responses([[], [{"id": 42, "tag_name": "v0.3.4", "draft": True}]])
        self.assertEqual(release.main(), 0)
        self.assertEqual(
            self.api.call_args.args,
            ("--method", "PATCH", f"{ENDPOINT}/releases/42"),
        )
        self.assertEqual(self.api.call_args.kwargs["data"]["target_commitish"], self.commit)

    def test_release_run_can_retry_the_original_commit_after_an_ordinary_merge(self) -> None:
        self.commit_file("README.md", "An unrelated merge\n")
        self.responses([[{"id": 42, "tag_name": "v0.3.4", "draft": True}]])
        self.assertEqual(release.main(), 0)
        self.assertEqual(self.api.call_args.kwargs["data"]["target_commitish"], self.commit)

    def test_ordinary_push_cannot_publish_an_unpublished_version(self) -> None:
        followup = self.commit_file("README.md", "An unrelated merge\n")
        self.set_push(self.commit, followup)
        self.assertEqual(release.main(check_version_bump=True), 0)
        self.assertEqual(self.output.getvalue(), "false\n")
        self.assertEqual(release.main(), 0)
        self.api.assert_not_called()

    def test_moving_version_to_release_toml_does_not_count_as_a_bump(self) -> None:
        self.set_push(self.legacy, self.migration)
        self.assertEqual(release.main(check_version_bump=True), 0)
        self.assertEqual(self.output.getvalue(), "false\n")
        self.api.assert_not_called()

    def test_version_check_treats_version_components_as_numbers(self) -> None:
        previous = self.commit_file("release.toml", 'version = "0.3.9"\n')
        new = self.commit_file("release.toml", 'version = "0.3.10"\n')
        self.set_push(previous, new)
        self.assertEqual(release.main(check_version_bump=True), 0)
        self.assertEqual(self.output.getvalue(), "true\n")
        self.api.assert_not_called()

    def test_published_version_is_preserved(self) -> None:
        self.responses([[{"id": 42, "tag_name": "v0.3.4", "draft": False}]])
        self.assertEqual(release.main(), 0)
        self.assertEqual(self.api.call_count, 1)

    def test_old_release_run_does_not_publish_after_a_newer_bump(self) -> None:
        self.commit_file("release.toml", 'version = "0.3.5"\n')
        self.assertEqual(release.main(), 0)
        self.api.assert_not_called()

    def test_release_rechecks_main_after_generating_notes(self) -> None:
        def respond(*args, data=None):
            if args[-1].endswith("/releases/generate-notes"):
                self.commit_file("release.toml", 'version = "0.3.5"\n')
                return {"body": "Generated notes"}
            if args[-1] == f"{ENDPOINT}/releases?per_page=100":
                return [[]]
            if args[-1] == f"{ENDPOINT}/git/matching-refs/tags/v0.3.4":
                return []
            self.fail(f"Unexpected GitHub API call: {args}")

        self.api.side_effect = respond
        self.assertEqual(release.main(), 0)
        self.assertEqual(self.api.call_count, 3)

    def test_pull_requests_manual_runs_and_other_branches_cannot_publish(self) -> None:
        for changes in (
            {"GITHUB_EVENT_NAME": "pull_request"},
            {"GITHUB_EVENT_NAME": "workflow_dispatch"},
            {"GITHUB_REF": "refs/heads/feature"},
        ):
            with self.subTest(changes=changes), patch.dict(os.environ, changes):
                with self.assertRaises(SystemExit):
                    release.main()
        self.api.assert_not_called()

    def test_invalid_version_or_commit_stops_before_api_calls(self) -> None:
        with patch.dict(os.environ, {"GITHUB_SHA": "main"}):
            with self.assertRaises(SystemExit):
                release.main()
        (self.root / "release.toml").write_text('version = "0.3.4rc1"\n')
        with self.assertRaises(SystemExit):
            release.main()
        self.api.assert_not_called()

    def test_existing_tag_on_another_commit_is_never_moved(self) -> None:
        self.responses([[]], [{
            "ref": "refs/tags/v0.3.4",
            "object": {"type": "commit", "sha": "b" * 40},
        }])
        with self.assertRaisesRegex(SystemExit, "Refusing to move"):
            release.main()
        self.assertEqual(self.api.call_count, 2)

    def test_matching_annotated_tag_can_be_released(self) -> None:
        self.api.side_effect = [
            [[]],
            [{"ref": "refs/tags/v0.3.4", "object": {"type": "tag", "sha": "c" * 40}}],
            {"object": {"type": "commit", "sha": self.commit}},
            {"body": "Generated notes"}, {"html_url": "release-url"},
        ]
        self.assertEqual(release.main(), 0)
        self.assertEqual(self.api.call_args.args[1], "POST")

    def test_api_failure_does_not_attempt_publication(self) -> None:
        self.api.side_effect = subprocess.CalledProcessError(1, ["gh", "api"])
        with self.assertRaises(subprocess.CalledProcessError):
            release.main()
        self.assertEqual(self.api.call_count, 1)

    def test_github_helper_passes_json_without_shell_expansion(self) -> None:
        with patch.object(release.subprocess, "run") as run:
            run.return_value.stdout = '{"id":42}'
            body = {"body": "A literal $value and two\nlines"}
            self.assertEqual(
                REAL_GITHUB("--method", "POST", f"{ENDPOINT}/releases", data=body),
                {"id": 42},
            )
        self.assertEqual(
            run.call_args.args[0],
            ["gh", "api", "--method", "POST", f"{ENDPOINT}/releases", "--input", "-"],
        )
        self.assertEqual(json.loads(run.call_args.kwargs["input"]), body)
        self.assertTrue(run.call_args.kwargs["check"])

if __name__ == "__main__":
    unittest.main()
