#!/usr/bin/env python3
"""Prepare the Nudi Kacheri Suite source folder on Windows, Linux or macOS.

  python setup.py                 (python3 setup.py on Linux and macOS)
  python setup.py --path FOLDER   use a clone in another folder

Downloads every submodule, then moves each component to the latest commit of its
branch in .gitmodules. Submodules inside a component stay on the commit that the
component records. Needs Python 3.8 or later and Git, nothing else.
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


def setup(repository):
    if not shutil.which("git"):
        raise SetupError("Git was not found. Install Git and run setup.py again.")
    if not (repository / ".git").exists():
        raise SetupError("{} is not a cloned repository.".format(repository))
    if not (repository / ".gitmodules").is_file():
        raise SetupError("There is no .gitmodules file in {}.".format(repository))

    say("Repository: {}".format(repository))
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
    options = parser.parse_args()
    try:
        setup(options.path.resolve())
    except SetupError as error:
        print("ERROR: {}".format(error), file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Stopped.", file=sys.stderr)
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
