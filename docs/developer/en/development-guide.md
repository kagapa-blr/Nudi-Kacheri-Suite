---
layout: default
title: Development and Packaging Guide
permalink: /developer/en/development-guide.html
lang: en
---

# Nudi Kacheri Suite Development Guide

This guide explains how the `kagapa-blr` component repositories work together to build and package Nudi Kacheri Suite, maintained by KANNADA GANAKA PRATISTHANA.

The project is not one source repository. It is a coordinated set of repositories plus `build_tools`, which downloads, configures, compiles, deploys, and packages them.

## 1. Workspace layout

Keep repositories as siblings in one folder. The Linux examples in this guide use `$HOME/dev`:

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

Current fork remotes should look like this:

```text
https://github.com/kagapa-blr/build_tools.git
https://github.com/kagapa-blr/core.git
https://github.com/kagapa-blr/sdkjs.git
https://github.com/kagapa-blr/sdkjs-forms.git
https://github.com/kagapa-blr/nudikacheri-plugins.git
https://github.com/kagapa-blr/web-apps.git
https://github.com/kagapa-blr/dictionaries.git
https://github.com/kagapa-blr/core-fonts.git
https://github.com/kagapa-blr/desktop-sdk.git
https://github.com/kagapa-blr/desktop-apps.git
https://github.com/kagapa-blr/document-templates.git
```

Check them all:

```bash
cd $HOME/dev
for repo in build_tools core sdkjs sdkjs-forms nudikacheri-plugins web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
  printf '%-24s ' "$repo"
  git -C "$repo" remote get-url origin
  git -C "$repo" branch --show-current
done
```

## 2. What each repository does

### `build_tools`

The build orchestrator. It updates source repositories, prepares Python/Qt/sysroot/dependencies, invokes native and JavaScript builds, deploys output, and creates packages.

Important files:

- `tools/linux/automate.py`: Linux setup and high-level build entry point
- `configure.py`: writes build configuration
- `make.py`: runs the configured native, JavaScript, and deployment stages
- `scripts/base.py`: shared command, Git, compiler, environment, and filesystem helpers
- `scripts/config.py`: configuration parsing and platform selection
- `scripts/make_common.py` and `scripts/build_sln.py`: native component build orchestration
- `scripts/build_js.py`: JavaScript build orchestration
- `scripts/deploy_desktop.py`: assembles Desktop Editors output
- `scripts/package_desktop.py`: creates Linux Desktop Editors packages

Changes to repository selection, build options, or packaging belong here.

### `core`

Native C++ engine and document-processing layer. It contains rendering, conversion, document-format support, graphics, fonts integration, file conversion tools, and native libraries used by Desktop Editors.

Modify `core` for:

- DOCX/XLSX/PPTX/PDF/ODF conversion behavior
- rendering and layout behavior
- native document APIs
- file-format compatibility
- native performance and memory behavior

Typical areas include `Common/`, `DesktopEditor/`, `PdfFile/`, `XlsFile/`, `PPTX/`, and related native modules. The exact module depends on the feature.

### `sdkjs`

Shared JavaScript SDK and editor logic for documents, spreadsheets, presentations, PDFs, forms, and their browser/native integration.

Modify `sdkjs` for:

- editor behavior and commands
- document model interactions
- JavaScript API behavior
- menus, panels, dialogs, and editor-side workflows
- shared client-side logic used by Desktop and server products

Important areas include `word/`, `cell/`, `slide/`, `pdf/`, `common/`, and `api.js`.

### `sdkjs-forms`

Form-specific JavaScript functionality, APIs, properties, events, and form controls.

Modify it for:

- form field behavior
- form properties and events
- form API changes
- specialized form controls

### `web-apps`

User-facing web application layer. It supplies the editor pages, UI resources, localization, configuration, and frontend workflows consumed by Desktop Editors and Document Server.

Modify it for:

- toolbar and menu UI
- panels, dialogs, and navigation
- application-level editor workflows
- UI localization and frontend configuration
- browser-facing presentation of editor features

Important files and directories include `package.json`, `Gruntfile.js`, `apps/`, `common/`, `configs/`, `build/`, and `test/`.

### `desktop-sdk`

Desktop integration SDK. It connects the native desktop shell with shared editor/core functionality and supplies desktop-specific integration code and packaging resources.

Modify it for:

- desktop-to-editor integration
- desktop SDK APIs
- platform integration shared by desktop applications
- desktop-specific resources and helper code

### `desktop-apps`

The Desktop Editors application shell and platform frontend. It supplies the Qt application, native windows, menus, startup behavior, desktop services, and Linux/Windows packaging integration.

- application startup and shutdown
- desktop windows and native menus
- file open/save integration
- desktop-only UI and platform behavior
- application branding and shell behavior

Important Linux build areas include `win-linux/`, `win-linux/src/`, and `win-linux/ASCDocumentEditor.pro`.

### `nudikacheri-plugins`

Editor plugins. The build copies the plugins listed as `sdkjs-plugin` in `build_tools/defaults` from `sdkjs-plugins/content/` into the application, and stops if a listed plugin is missing. The Plugin Manager in `store/` is included with `plugin-manager="1"`; users install other plugins from it, and it needs an internet connection.

Modify it for:

- plugin metadata and plugin resources
- bundled plugin behavior
- plugin UI assets

To add a plugin to the application, add its folder name to `sdkjs-plugin` in `build_tools/defaults` and build again.

### `dictionaries`

Spellchecking and hyphenation dictionaries. These are copied into the generated product and affect language support rather than editor code.

Modify it for:

- adding or updating language dictionaries
- spelling rules
- hyphenation data

### `core-fonts`

Fonts distributed with the product for rendering and document compatibility.

Modify it for:

- adding or updating bundled fonts
- font metadata and family coverage
- rendering compatibility where a bundled font is required

### `document-templates`

Default and sample documents copied into the product distribution.

Modify it for:

- new document templates
- default sample files
- starter content shown by the application

## 3. Kagapa repositories and optional upstream remotes

Use the Kagapa repository as `origin`. If you maintain a separate upstream remote, configure it explicitly:

```bash
origin    git@github.com:kagapa-blr/<repo>.git
upstream  https://github.com/<upstream-owner>/<repo>.git
```

Example:

```bash
cd $HOME/dev/core
git remote rename origin upstream
git remote add origin https://github.com/kagapa-blr/core.git
git fetch --all
```

Create a feature branch before changing source:

```bash
git checkout -b nudi-kacheri/<short-feature-name>
```

Keep upstream changes available:

```bash
git fetch upstream
git log --oneline --decorate --graph --all -20
```

Rebase or merge upstream only after reviewing conflicts and local changes. Do not use `git reset --hard` on a repository containing work you need.

## 4. Selecting `kagapa-blr` sources

This fork of `build_tools` detects the owner from its own remote. Because the remote is `kagapa-blr/build_tools`, a normal desktop command fetches sibling components from `kagapa-blr`:

```bash
cd $HOME/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

The log should contain entries such as:

```text
[git] update: core
[git] remote: https://github.com/kagapa-blr/core.git
```

The owner can also be explicit:

```bash
python3 ./automate.py desktop --git-owner=kagapa-blr --git-protocol=https
```

`--git-protocol=https` is convenient for testing. SSH is suitable once GitHub SSH authentication is configured.

Every component fork must use the repository name expected by build_tools, such as `core`, `sdkjs`, `web-apps`, and `desktop-apps`. `Nudi-Kacheri-Suite` is a superproject and must not replace an individual component directory.

## 5. Choosing the correct repository for a feature

Use this routing rule:

1. If the behavior is document conversion, rendering, file formats, or native libraries, start in `core`.
2. If it is editor logic, shared commands, document interaction, or JavaScript APIs, start in `sdkjs`.
3. If it is specifically form fields or form APIs, start in `sdkjs-forms`.
4. If it is editor UI, panels, menus, or web application workflow, start in `web-apps`.
5. If it is the desktop window, native menu, startup, file association, or operating-system integration, start in `desktop-apps` or `desktop-sdk`.
6. If it is a plugin, start in `nudikacheri-plugins`.
7. If it is language spelling, fonts, or templates, use `dictionaries`, `core-fonts`, or `document-templates` respectively.
8. If the change affects fetching, compiling, deployment, packaging, or release automation, modify `build_tools`.

Trace a feature from the UI action to the JavaScript API and then to native code when needed. A single feature may require changes in more than one repository.

## 6. Source change workflow

Before editing:

```bash
cd $HOME/dev/<repo>
git status
git branch --show-current
git log -5 --oneline
```

Find the owning code and nearby tests:

```bash
rg -n "feature-name|visible-label|api-method" .
find . -maxdepth 3 -iname '*test*' -o -iname '*spec*'
```

Make a small change, then inspect it:

```bash
git diff --check
git diff --stat
git diff
```

Commit the source change in its owning repository:

```bash
git add <changed-files>
git commit -m "Describe the feature change"
git push -u origin nudi-kacheri/<short-feature-name>
```

When the superproject must record the new component revision, update the submodule pointer in `Nudi-Kacheri-Suite` and commit that pointer separately. The build_tools sibling layout and the superproject submodule layout are different workflows.

## 7. Quick development and testing

Do not run `automate.py desktop` for every edit. It clears the generated
desktop output, builds and deploys the product, and packages it. Use the
smallest check that can prove your change works. For the Windows quick-build
commands and the frontend/native testing split, see the [Quick Build and
Testing guide](quick-build-testing.html).

### Quick build helper

`tools/linux/automate.py` has the same commands as the Windows one, and
`quick-build.sh` is its short form:

```bash
cd $HOME/dev/build_tools
./quick-build.sh check
./quick-build.sh js documenteditor
./quick-build.sh native
./quick-build.sh all
./quick-build.sh run documenteditor
./quick-build.sh build-run documenteditor
```

- `js` builds one editor into `web-apps/deploy/`.
- `native` builds the C++ code incrementally and stages it in
  `build_tools/out/linux_64/onlyoffice/desktopeditors/`.
- `all` builds third-party code, C++ and every editor, then stages the app.
- `run` rebuilds the editor engine and one editor's interface, puts them into the
  staged app and starts it. `build-run` does `native` first.

None of these commands updates repositories or creates packages.

### Fast loop

```bash
cd $HOME/dev/<repo>
git diff --check
git status --short
```

Edit one owning repository, run its local check, inspect the generated or
compiled output, and repeat. Run the full Desktop Editors integration build
only after the component change is ready.

### JavaScript changes in `web-apps`

The build files are under `web-apps/build`:

```bash
cd $HOME/dev/web-apps/build
npm install
npx grunt --help
```

Run the smallest matching task. Typical tasks are:

```bash
npx grunt deploy-documenteditor-component --desktop=true --no-color
npx grunt deploy-spreadsheeteditor-component --desktop=true --no-color
npx grunt deploy-presentationeditor-component --desktop=true --no-color
npx grunt deploy-documents-component --desktop=true --no-color
```

Confirm task names with `npx grunt --help`, then inspect `web-apps/deploy/`.

### JavaScript changes in `sdkjs`

```bash
cd $HOME/dev/sdkjs
make -n
make
```

Use `make -n` first to see the commands. Generated files are under
`sdkjs/deploy/` and are consumed by the web-apps build.

### Form changes in `sdkjs-forms`

For a changed JavaScript file:

```bash
cd $HOME/dev/sdkjs-forms
node --check path/to/changed-file.js
git diff --check
```

Then run the relevant consuming Grunt task from `web-apps/build`.

### Desktop shell changes in `desktop-apps`

After a first full build, rebuild only the desktop application and the libraries
that it uses:

```bash
cd $HOME/dev
ninja -C .build/native ASCDocumentEditor
```

The desktop application uses Qt 6 and the compiler of your system, not the sysroot.
When a `.pro` or `.pri` file changes, run `./quick-build.sh native` instead: it
runs qmake again and stages the result.

### Native changes in `core`

Every project of `build_tools/sln.json` is a target with the name of its `.pro`
file, for example:

```bash
ninja -C .build/native doctrenderer X2tConverter
```

Ninja builds the libraries that a target needs first. The compiler of the sysroot
needs legacy libraries such as `libisl.so.15`; the generated file
`.build/native/sysroot-env.sh` sets the paths for it.

### Static content changes

For dictionaries, fonts, templates, and plugins, check paths and filenames:

```bash
cd $HOME/dev/<repo>
git diff --check
git status --short
```

Run deployment or a small package build and confirm the files appear in the
generated Desktop Editors output.

### Run the existing binary

```bash
cd $HOME/dev/build_tools/out/linux_64/onlyoffice/desktopeditors
LD_LIBRARY_PATH=./ ./DesktopEditors
```

Run it as the logged-in graphical user. Test normal behavior, invalid input,
cancel/close behavior, restart behavior, shortcuts, and localization.

### When a full integration build is required

Use the full build when a change crosses repositories, changes native ABI/API,
affects deployment or generated files, changes build configuration, or must be
validated inside the final desktop package.

For the final check, preserve local source changes and skip repository updates:

```bash
cd $HOME/dev/build_tools
./tools/linux/python3/bin/python ./configure.py \
  --branch master \
  --module desktop \
  --sysroot 1 \
  --update 0 \
  --clean 0 \
  --qt-dir "$PWD/tools/linux/qt_build/6.12.1" \
  --qt-dir-sysroot "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

Use `--clean 1` only when generated configuration or stale artifacts make an
incremental result unreliable.

## 8. Build from source

### Prepare dependencies

The first Linux run can install or download Python, Qt, CMake, sysroot, and system dependencies:

```bash
cd $HOME/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

The core and the third-party libraries are built with the Ubuntu 16 compatibility sysroot (GCC 5.4) and the qmake of Qt 5.9.9 (`--qt-dir-sysroot`), with host libraries first so Ubuntu 26.04 tools such as `ninja` continue to run.

The projects that use Qt (`videoplayerlib`, `qtascdocumentscore` and `ASCDocumentEditor`) are built with the compiler of your system and Qt 6.12.1 (`--qt-dir`), the same version as on Windows, because Qt 6 needs a newer compiler than the sysroot has. The packages therefore need a system at least as new as the one they were built on.

As on Windows, all C++ projects are built in one Ninja graph. `scripts/build_native_linux.py` writes it to `.build/native/build.ninja` from the makefiles of qmake. Set `NUDI_NATIVE_MAKE=1` to build with make, project by project, instead.

On Ubuntu 26.04, qmake-generated Linux Makefiles also replace the legacy
sysroot `libGL.so` with `/usr/lib/x86_64-linux-gnu/libGL.so`. The old Ubuntu 16
Mesa linker object is rejected by the modern Ubuntu linker. This adjustment is
performed automatically by build_tools after qmake generation.

### Full Desktop Editors build

```bash
cd $HOME/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

For a light source update while developing:

```bash
python3 ./automate.py desktop --update=1 --update-light=1
```

The high-level sequence is:

```text
update repositories -> build dependencies -> configure -> native build -> JavaScript build -> deploy
```

Generated output is normally under:

```text
$HOME/dev/build_tools/out/linux_64/onlyoffice/desktopeditors/
```

### Run the built application

Run from the active graphical desktop user, not a root shell:

```bash
cd $HOME/dev/build_tools/out/linux_64/onlyoffice/desktopeditors
LD_LIBRARY_PATH=./ ./DesktopEditors
```

### Build without updating repositories

When all sibling sources are already checked out and you want to preserve local branches:

```bash
cd $HOME/dev/build_tools
./tools/linux/python3/bin/python ./configure.py \
  --branch master \
  --module desktop \
  --sysroot 1 \
  --update 0 \
  --qt-dir "$PWD/tools/linux/qt_build/6.12.1" \
  --qt-dir-sysroot "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

Use `--update 0` carefully: it prevents build_tools from synchronizing repositories, which is useful when developing local changes.

## 9. Focused tests and checks

Always run the narrowest relevant test first.

### General checks

```bash
cd $HOME/dev/<repo>
git diff --check
```

Check JavaScript syntax or repository-defined tests from the repository's `package.json`:

```bash
cd $HOME/dev/web-apps
npm test
```

If no `test` script exists, inspect available scripts:

```bash
npm run
```

Use the repository's documented Grunt tasks when a change affects generated JavaScript:

```bash
cd $HOME/dev/web-apps
npm install
npx grunt --help
```

For `sdkjs`, inspect its build scripts and run the smallest matching build/test task:

```bash
cd $HOME/dev/sdkjs
make help 2>/dev/null || true
cat Makefile
```

For native `core`, use the module's existing build or test instructions and avoid inventing a new build system. Build_tools is the integration test for the complete Desktop Editors product.

For static content repositories such as `dictionaries`, `core-fonts`, and `document-templates`, validate paths, file names, licenses, and that the files appear in the deployed output.

## 10. Clean and rebuild

Use a clean build when changing build configuration, generated files, compiler settings, or major cross-repository interfaces:

```bash
cd $HOME/dev/build_tools
python3 ./configure.py --clean=1 --module=desktop --update=0 --sysroot=1 \
  --qt-dir "$PWD/tools/linux/qt_build/6.12.1" \
  --qt-dir-sysroot "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

For normal source iteration, prefer `--clean=0` and `--update=0` where supported so existing artifacts are reused.

Do not delete all source directories as a first troubleshooting step. Record the first real compiler or linker error before cleaning.

## 11. Packaging and release

Windows package defaults live in `tools/win/package-config.json`. Set `version` to the complete four-part release version (for example, `1.0.0.1`; change it to `1.0.0.2` for the next release). From `build_tools/tools/win`, run `python automate.py desktop` to build the Windows desktop application and package it, or run `python automate.py package` to package existing build output only; the `package` command does not invoke a native or JavaScript build. The package-only command accepts `--version`, `--platform`, `--clean`, and `--no-clean`; these override the config defaults. The same config supplies defaults to the lower-level Windows package scripts and native Windows version metadata. Installer/archive names and installer display labels use the complete four-part version. Advanced Installer keeps the MSI `ProductVersion` field in its supported numeric format while showing the complete release version in Add/Remove Programs. After packaging succeeds, the complete release version is written to `build_tools/version`; failed packaging leaves that file unchanged. Native Windows builds split the configured version into the three-part product version and build number automatically.

Linux package defaults live in `tools/linux/package-config.json`: the four-part `version`, the platform, and under `branding` the application name, package name, publisher and support addresses. Both package config files are read by `scripts/package_config.py`, which reports missing or invalid values. The version on Linux is independent of the Windows one, so set both when releasing the same version. The installation folder stays `/opt/onlyoffice/desktopeditors`, because the application's own data path uses the same name.

After a successful build, create the Linux packages:

```bash
cd $HOME/dev/build_tools/tools/linux
python3 ./automate.py check
python3 ./automate.py package
```

This makes `deb` and `tar` packages, and `rpm` and `rpm-suse` packages when `rpmbuild` is installed. To use another version for one run:

```bash
python3 ./automate.py desktop --version=1.0.0.5
python3 ./automate.py package --version=1.0.0.5
```

Inspect artifacts under the desktop packaging directories, commonly:

```text
desktop-apps/package/tar/
desktop-apps/package/deb/
desktop-apps/package/rpm/build/RPMS/
desktop-apps/package/rpm-suse/build/RPMS/
```

Before distributing a release:

1. Build from clean, known commits in every component repository.
2. Record the `build_tools` commit and every component commit.
3. Confirm the application starts in a normal graphical session.
4. Test opening, editing, saving, exporting, and printing representative documents.
5. Test the customized feature in both its normal and failure paths.
6. Check package installation and removal on the target Ubuntu versions.
7. Check that bundled libraries, fonts, dictionaries, templates, and plugins are present.
8. Verify package version, desktop file, icons, product name, and branding.
9. Keep release artifacts and checksums outside the source tree.
10. Tag the component commits and release commit only after validation.

## 12. Reproducibility record

For every internal build, save:

```bash
cd $HOME/dev
for repo in build_tools core sdkjs sdkjs-forms nudikacheri-plugins web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
  printf '%-24s ' "$repo"
  git -C "$repo" rev-parse HEAD
  git -C "$repo" remote get-url origin
done
```

Also record:

- Ubuntu version and architecture
- compiler and Qt versions
- build command and options
- package version and build number
- test results
- any local patches or generated files

## 13. Practical feature checklist

```text
[ ] Identify the owning repository
[ ] Create a feature branch
[ ] Read nearby implementation and tests
[ ] Make the smallest source change
[ ] Add or update a focused test
[ ] Run repository-level checks
[ ] Run a build_tools integration build
[ ] Run DesktopEditors manually
[ ] Test the feature and regression paths
[ ] Review git diff and git diff --check
[ ] Commit and push the component change
[ ] Update the superproject submodule pointer if required
[ ] Build and inspect release packages
```

## Important distinction

`build_tools` fetches independent sibling repositories. `Nudi-Kacheri-Suite` records component commits as Git submodules. Use the sibling layout for build_tools development and use the superproject only when you need to publish a coordinated set of component revisions.
