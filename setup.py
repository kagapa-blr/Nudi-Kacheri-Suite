#!/usr/bin/env python3
"""Prepare the Nudi Kacheri Suite source folder on Windows, Linux or macOS.

  python setup.py                 (python3 setup.py on Linux and macOS)
  python setup.py update=1        discard all local changes and match the remote
  python setup.py --path FOLDER   use a clone in another folder

Downloads every submodule, then moves each component to the latest commit of its
branch in .gitmodules. Submodules inside a component stay on the commit that the
component records. Needs Python 3.8 or later and Git, nothing else.

update=0 (default) keeps local changes: a component that cannot be updated without
losing them is reported and left as it is. update=1 makes this repository and every
component identical to the remote branch. Edits, new files and commits that were not
pushed are discarded; files that Git ignores (build output, downloads) stay.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

DEFAULT_BRANCH = "master"


class SetupError(Exception):
    pass


def say(message):
    print("[setup] " + message, flush=True)


def git(folder, *arguments):
    """Run git and show its output. Stop if it fails."""
    result = subprocess.run(["git", *arguments], cwd=str(folder))
    if result.returncode != 0:
        raise SetupError("Git failed with exit code {}: git {}".format(
            result.returncode, " ".join(arguments)))


def git_quiet(folder, *arguments):
    """Run git without showing its output. Returns (succeeded, output)."""
    result = subprocess.run(["git", *arguments], cwd=str(folder), stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    return result.returncode == 0, result.stdout.strip()


def read_components(repository):
    """Return (path, branch) for each submodule in .gitmodules."""
    succeeded, output = git_quiet(repository, "config", "-f", ".gitmodules",
                                  "--get-regexp", r"^submodule\..*\.(path|branch)$")
    if not succeeded:
        raise SetupError("Could not read .gitmodules. {}".format(output))
    paths, branches = {}, {}
    for line in output.splitlines():
        key, _, value = line.partition(" ")
        name, _, field = key.rpartition(".")
        (paths if field == "path" else branches)[name] = value.strip()
    return [(path, branches.get(name, DEFAULT_BRANCH)) for name, path in paths.items()]


def update_component(folder, branch):
    """Switch to the branch and get its latest commits. Returns an error text or None."""
    for arguments in (("checkout", branch), ("pull", "--ff-only", "origin", branch)):
        succeeded, output = git_quiet(folder, *arguments)
        if not succeeded:
            return "git {} failed:\n{}".format(" ".join(arguments), output)
    return None


def match_remote(folder, name, branch):
    """Discard all local changes and move the branch to the latest remote commit."""
    remote = "origin/" + branch
    # Fetch first: without a connection nothing is discarded.
    git(folder, "fetch", "origin", "+refs/heads/{0}:refs/remotes/origin/{0}".format(branch))

    _, changes = git_quiet(folder, "status", "--short", "--ignore-submodules=all")
    if changes:
        say("{}: discarding local changes\n{}".format(name, changes))
    _, old_commit = git_quiet(folder, "rev-parse", "HEAD")
    succeeded, commits = git_quiet(folder, "log", "--oneline", "HEAD", "--not", "--remotes")
    if succeeded and commits:
        say("{}: discarding commits that were not pushed (to get them back: git branch NAME {})\n{}"
            .format(name, old_commit, commits))

    git(folder, "reset", "--quiet", "--hard")
    git(folder, "clean", "--quiet", "-fd")
    git(folder, "checkout", "--quiet", "--force", "-B", branch, remote)


def discard_and_update(repository):
    """Make the repository and every component identical to the remote."""
    say("Discarding local changes and getting the latest commits")
    match_remote(repository, repository.name, DEFAULT_BRANCH)
    git(repository, "submodule", "sync", "--recursive")
    for path, branch in read_components(repository):
        say("{} -> {}".format(path, branch))
        folder = repository / path
        if not (folder / ".git").exists():
            git(repository, "submodule", "update", "--init", "--", path)
        match_remote(folder, path, branch)
        git(folder, "submodule", "sync", "--quiet", "--recursive")
        git(folder, "submodule", "update", "--init", "--recursive", "--force")
        git(folder, "submodule", "--quiet", "foreach", "--recursive", "git clean --quiet -fd")

    say("Submodule status")
    git(repository, "submodule", "status", "--recursive")
    say("The repository and all submodules match the remote.")


def setup(repository, update):
    if not shutil.which("git"):
        raise SetupError("Git was not found. Install Git and run setup.py again.")
    if not (repository / ".git").exists():
        raise SetupError("{} is not a cloned repository.".format(repository))
    if not (repository / ".gitmodules").is_file():
        raise SetupError("There is no .gitmodules file in {}.".format(repository))

    say("Repository: {}".format(repository))
    if update:
        discard_and_update(repository)
        return

    say("Synchronizing submodule URLs")
    git(repository, "submodule", "sync", "--recursive")

    say("Downloading all submodules")
    git(repository, "submodule", "update", "--init", "--recursive")

    say("Getting the latest commits of each component")
    failed = []
    for path, branch in read_components(repository):
        say("{} -> {}".format(path, branch))
        error = update_component(repository / path, branch)
        if error:
            failed.append(path)
            print("WARNING: {}: {}".format(path, error), file=sys.stderr, flush=True)

    # The latest commits may record newer nested submodules.
    for path, _ in read_components(repository):
        if path not in failed:
            git(repository / path, "submodule", "update", "--init", "--recursive")

    say("Submodule status")
    git(repository, "submodule", "status", "--recursive")
    if failed:
        raise SetupError("Not updated to the latest commits: {}. See the warnings above."
                         .format(", ".join(failed)))
    say("The repository and all submodules are ready.")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--path", type=Path, default=Path(__file__).resolve().parent,
                        help="the cloned repository (default: the folder of this script)")
    parser.add_argument("--update", type=int, choices=(0, 1), default=0,
                        help="1: discard all local changes and match the remote (default: 0)")
    # "update=1" is accepted as well as "--update=1".
    options = parser.parse_args(
        ["--" + argument if argument.startswith("update=") else argument for argument in sys.argv[1:]])
    try:
        setup(options.path.resolve(), options.update == 1)
    except SetupError as error:
        print("ERROR: {}".format(error), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Stopped.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
