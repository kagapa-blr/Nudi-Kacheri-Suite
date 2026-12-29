---
layout: default
title: Project Setup
permalink: /developer/en/project-setup.html
lang: en
---

# Nudi Kacheri Suite Project Setup

This guide prepares a local workspace for building Nudi Kacheri Suite with `build_tools` and for maintaining its component repositories under the `kagapa-blr` GitHub account. Nudi Kacheri Suite is maintained by KANNADA GANAKA PRATISTHANA.

## Quick start on Windows

On Windows, clone this repository with its submodules. They already sit next to `build_tools`, so no separate component clones are needed.

```powershell
git clone --recurse-submodules https://github.com/kagapa-blr/Nudi-Kacheri-Suite.git
cd Nudi-Kacheri-Suite\build_tools\tools\win
python .\automate.py check
```

`check` lists missing tools. The build needs Visual Studio with the C++ x64 tools, a 64-bit MSVC kit of Qt 6, Python, Node.js 20 or later, Java 11 or later, Ninja, CMake, Perl and 7-Zip. Packaging also needs Inno Setup 6. Continue with [Quick build and testing](quick-build-testing.html).

The rest of this page describes the Linux workspace.

## 1. Expected local layout

`build_tools` expects the source repositories to be sibling directories:

```text
$HOME/dev/
  build_tools/
  core/
  sdkjs/
  sdkjs-forms/
  nudikacheri-plugins/
  web-apps/
  dictionaries/
  core-fonts/
  desktop-sdk/
  desktop-apps/
  document-templates/
```

Do not clone the `Nudi-Kacheri-Suite` superproject into `core/`, `sdkjs/`, or another component directory. Its component entries are Git submodules, not ordinary source directories.

## 2. Clone the Kagapa build tools

```bash
cd $HOME/dev

git clone https://github.com/kagapa-blr/build_tools.git build_tools
cd build_tools
```

If `build_tools` already exists:

```bash
cd $HOME/dev/build_tools
git fetch origin
git checkout master
git pull --ff-only
```

## 3. Clone the Kagapa component repositories

Run these commands from the parent directory of `build_tools`:

```bash
cd $HOME/dev

git clone https://github.com/kagapa-blr/core.git core
git clone https://github.com/kagapa-blr/sdkjs.git sdkjs
git clone https://github.com/kagapa-blr/sdkjs-forms.git sdkjs-forms
git clone --depth 1 https://github.com/kagapa-blr/nudikacheri-plugins.git nudikacheri-plugins
git clone https://github.com/kagapa-blr/web-apps.git web-apps
git clone https://github.com/kagapa-blr/dictionaries.git dictionaries
git clone https://github.com/kagapa-blr/core-fonts.git core-fonts
git clone https://github.com/kagapa-blr/desktop-sdk.git desktop-sdk
git clone https://github.com/kagapa-blr/desktop-apps.git desktop-apps
git clone https://github.com/kagapa-blr/document-templates.git document-templates
```

The exact repositories used depend on the build module. A desktop build normally needs `core`, `sdkjs`, `web-apps`, `dictionaries`, `core-fonts`, `nudikacheri-plugins`, `desktop-sdk`, `desktop-apps`, and `document-templates`.

## 4. Create customized repositories under `kagapa-blr`

Create a fork for every component that will contain your changes. Keep the same repository name where possible:

```text
https://github.com/kagapa-blr/core
https://github.com/kagapa-blr/sdkjs
https://github.com/kagapa-blr/sdkjs-forms
https://github.com/kagapa-blr/nudikacheri-plugins
https://github.com/kagapa-blr/web-apps
https://github.com/kagapa-blr/dictionaries
https://github.com/kagapa-blr/core-fonts
https://github.com/kagapa-blr/desktop-sdk
https://github.com/kagapa-blr/desktop-apps
https://github.com/kagapa-blr/document-templates
```

Forking is preferred over copying because each fork keeps the upstream history and can pull future upstream changes.

The clone commands above already configure each Kagapa repository as `origin`. If you maintain a separate upstream remote, add it explicitly without replacing the Kagapa origin:

```bash
cd $HOME/dev/core
git remote add upstream https://github.com/<upstream-owner>/core.git
git fetch --all
```

Repeat with the matching repository name for each component.

To update a customized component from its upstream remote:

```bash
cd $HOME/dev/core
git fetch upstream
git checkout master
git merge --ff-only upstream/master
git push origin master
```

Use a feature branch for your changes:

```bash
git checkout -b nudi-kacheri-customizations
```

## 5. Clone the superproject separately

The `Nudi-Kacheri-Suite` repository is a separate superproject. Clone it into its own directory only when you need its submodule manifest or documentation:

```bash
cd $HOME/dev
git clone https://github.com/kagapa-blr/Nudi-Kacheri-Suite.git Nudi-Kacheri-Suite
cd Nudi-Kacheri-Suite
git submodule sync --recursive
git submodule update --init --recursive
```

Its component directories are Git submodules. To make the superproject use your forks, update `.gitmodules` to point to the corresponding `kagapa-blr` URLs, then run:

```bash
git submodule sync --recursive
git submodule update --init --recursive
```

Commit both the `.gitmodules` change and the updated submodule commits in the superproject.

## 6. Verify the build_tools layout

```bash
cd $HOME/dev/build_tools
for repo in core sdkjs web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
  test -d "../$repo/.git" && echo "OK: $repo" || echo "MISSING: $repo"
done
```

A source repository must contain normal files such as `CMakeLists.txt`, `Makefile`, or source directories. If a directory contains only a Gitlink entry, the superproject was cloned in the wrong place for build_tools.

## 7. Build using the customized component forks

The current build_tools code derives repository URLs from its configured repository owner. The safest integration is to configure each component repository explicitly, keeping dependencies that are not customized on official upstream repositories.

The intended desktop command is:

```bash
cd $HOME/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

For an incremental local Nudi Kacheri Suite build and launch, use:

```bash
cd $HOME/dev/build_tools
./quick-build.sh build-run
```

The command also builds and registers the Nudi IBus engine for the current user,
then launches DesktopEditors directly. It does not add an application-menu
launcher or require system-wide installation.

When `build_tools` itself is cloned from `kagapa-blr`, it automatically derives
that owner and fetches component repositories from
`https://github.com/kagapa-blr/<component>.git`. You can override the detected
owner explicitly with `--git-owner=<owner>`. Use
`--git-protocol=https` while testing if you do not want SSH key configuration.

Each fork must use the component name expected by build_tools, for example
`kagapa-blr/core`, `kagapa-blr/sdkjs`, and `kagapa-blr/desktop-apps`. The
`kagapa-blr/Nudi-Kacheri-Suite` superproject is not a replacement for these
individual repositories.

Before enabling fork URLs in build_tools, verify that each requested `kagapa-blr/<component>` repository exists and has the requested branch:

```bash
for repo in core sdkjs web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
  git ls-remote --exit-code --heads "https://github.com/kagapa-blr/$repo.git" master >/dev/null \
    && echo "OK: kagapa-blr/$repo master" \
    || echo "MISSING OR NO MASTER: kagapa-blr/$repo"
done
```

Keep each component remote pointed at its matching `kagapa-blr/<component>` repository. The build expects independent repositories named after each component; `Nudi-Kacheri-Suite` is the superproject, not a replacement for them.

## 8. Recommended order of work

1. Fork the components that you intend to modify.
2. Clone official repositories as sibling directories.
3. Change each customized clone's `origin` to the matching `kagapa-blr` fork and retain `upstream`.
4. Confirm all customized forks have the build branch, usually `master`.
5. Add explicit fork selection to build_tools with `--git-owner kagapa-blr`.
6. Run a desktop build with `--update-light 1` while testing local changes.
7. Commit source changes in the component repository, then update the superproject submodule pointer if required.

## Important distinction

There are two independent concepts:

- `build_tools` source fetching: it expects independent sibling repositories such as `core/` and `desktop-apps/`.
- `Nudi-Kacheri-Suite`: it records exact commits of those repositories as Git submodules.

Keep both layouts separate until the build_tools fork-selection change is implemented and tested.
