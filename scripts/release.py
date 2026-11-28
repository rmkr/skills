from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import tomllib

from _shared import default_repo_root


def github(*arguments: str, data: dict | None = None):
    command = ["gh", "api", *arguments]
    if data is not None:
        command.extend(["--input", "-"])
    result = subprocess.run(
        command,
        input=json.dumps(data) if data is not None else None,
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    )
    return json.loads(result.stdout)


def git(*arguments: str) -> str:
    return subprocess.run(
        ["git", *arguments],
        cwd=default_repo_root(),
        stdout=subprocess.PIPE,
        text=True,
        check=True,
    ).stdout.strip()


def version_number(version: str) -> tuple[int, ...]:
    if not isinstance(version, str) or not re.fullmatch(
        r"[0-9]+\.[0-9]+\.[0-9]+", version
    ):
        raise SystemExit("The collection release version must have three numeric parts.")
    return tuple(int(part) for part in version.split("."))


def version_at_commit(commit: str) -> str:
    if git("ls-tree", commit, "--", "release.toml"):
        return tomllib.loads(git("show", f"{commit}:release.toml"))["version"]
    # The first push with release.toml compares against the legacy collection version.
    return tomllib.loads(git("show", f"{commit}:pyproject.toml"))["project"]["version"]


def main_still_authorizes(commit: str, version: str) -> bool:
    git("fetch", "--quiet", "--no-tags", "origin", "refs/heads/main")
    main_head = git("rev-parse", "FETCH_HEAD")
    try:
        git("merge-base", "--is-ancestor", commit, main_head)
    except subprocess.CalledProcessError as error:
        if error.returncode != 1:
            raise
        print("Skipped release because the validated commit is no longer on main.")
        return False
    if version_at_commit(main_head) != version:
        print("Skipped release because main declares a different collection version.")
        return False
    return True


def main(*, check_version_bump: bool = False) -> int:
    if (
        os.environ.get("GITHUB_REF") != "refs/heads/main"
        or os.environ.get("GITHUB_EVENT_NAME") != "push"
    ):
        raise SystemExit("Release publication requires a main push.")

    commit = os.environ["GITHUB_SHA"]
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    before = event["before"]
    if not all(re.fullmatch(r"[0-9a-f]{40}", sha) for sha in (commit, before)):
        raise SystemExit("The push event must identify the validated and previous commits.")
    if git("rev-parse", "HEAD") != commit:
        raise SystemExit("The checkout must match the validated commit.")
    version = tomllib.loads(
        (default_repo_root() / "release.toml").read_text()
    )["version"]
    current = version_number(version)
    bumped = before != "0" * 40 and current > version_number(version_at_commit(before))
    if check_version_bump:
        print("true" if bumped else "false")
        return 0
    if not bumped:
        print("Skipped release because this push did not increase the collection version.")
        return 0

    if not main_still_authorizes(commit, version):
        return 0

    endpoint = f"repos/{os.environ['GITHUB_REPOSITORY']}"
    tag = f"v{version}"
    pages = github("--paginate", "--slurp", f"{endpoint}/releases?per_page=100")
    existing = next(
        (item for page in pages for item in page if item["tag_name"] == tag), None
    )
    if existing is not None and not existing["draft"]:
        print(f"Release {tag} is already published.")
        return 0

    for reference in github(f"{endpoint}/git/matching-refs/tags/{tag}"):
        if reference["ref"] != f"refs/tags/{tag}":
            continue
        target = reference["object"]
        while target["type"] == "tag":
            target = github(f"{endpoint}/git/tags/{target['sha']}")["object"]
        if target["type"] != "commit" or target["sha"] != commit:
            raise SystemExit(f"Refusing to move existing tag {tag} to another commit.")

    notes = github(
        "--method", "POST", f"{endpoint}/releases/generate-notes",
        data={"tag_name": tag, "target_commitish": commit},
    )
    data = {
        "tag_name": tag,
        "target_commitish": commit,
        "name": tag,
        "body": notes["body"],
        "draft": False,
        "prerelease": False,
        "make_latest": "true",
    }
    if not main_still_authorizes(commit, version):
        return 0
    if existing is None:
        result = github("--method", "POST", f"{endpoint}/releases", data=data)
    else:
        result = github(
            "--method", "PATCH", f"{endpoint}/releases/{existing['id']}", data=data
        )
    print(result["html_url"])
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-version-bump", action="store_true")
    raise SystemExit(main(check_version_bump=parser.parse_args().check_version_bump))
