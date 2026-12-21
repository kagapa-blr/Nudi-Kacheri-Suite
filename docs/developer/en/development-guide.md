---
layout: default
title: Development and Packaging Guide
permalink: /developer/en/development-guide.html
lang: en
---

# Nudi Kacheri Suite Development Guide

This guide explains how the `kagapa-blr` component repositories work together to build and package Nudi Kacheri Suite, maintained by KAGAPA (Kannada Kanaka Prathisthana).

The project is not one source repository. It is a coordinated set of repositories plus `build_tools`, which downloads, configures, compiles, deploys, and packages them.

## 1. Workspace layout

Keep repositories as siblings under `/home/ravikumar/Desktop/dev`:

```text
/home/ravikumar/Desktop/dev/
  build_tools/
  core/
  sdkjs/
  sdkjs-forms/
  onlyoffice.github.io/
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
https://github.com/kagapa-blr/onlyoffice.github.io.git
https://github.com/kagapa-blr/web-apps.git
https://github.com/kagapa-blr/dictionaries.git
https://github.com/kagapa-blr/core-fonts.git
https://github.com/kagapa-blr/desktop-sdk.git
https://github.com/kagapa-blr/desktop-apps.git
https://github.com/kagapa-blr/document-templates.git
```

Check them all:

```bash
cd /home/ravikumar/Desktop/dev
for repo in build_tools core sdkjs sdkjs-forms onlyoffice.github.io web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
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

Important Linux build areas include `win-linux/`, `win-linux/src/`, `win-linux/ASCDocumentEditor.pro`, and `win-linux/Makefile.linux_64`.

### `onlyoffice.github.io`

Plugin Marketplace and plugin resources. Desktop Editors copies selected plugin content from this repository during deployment.

Modify it for:

- marketplace content
- plugin metadata and plugin resources
- bundled plugin behavior
- plugin UI assets

Relevant areas include `store/` and `sdkjs-plugins/`.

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
cd /home/ravikumar/Desktop/dev/core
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
cd /home/ravikumar/Desktop/dev/build_tools/tools/linux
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
6. If it is a plugin or marketplace item, start in `onlyoffice.github.io`.
7. If it is language spelling, fonts, or templates, use `dictionaries`, `core-fonts`, or `document-templates` respectively.
8. If the change affects fetching, compiling, deployment, packaging, or release automation, modify `build_tools`.

Trace a feature from the UI action to the JavaScript API and then to native code when needed. A single feature may require changes in more than one repository.

## 6. Source change workflow

Before editing:

```bash
cd /home/ravikumar/Desktop/dev/<repo>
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

The repository includes `quick-build.sh` for common development commands:

```bash
cd /home/ravikumar/Desktop/dev/build_tools
./quick-build.sh check
./quick-build.sh js documenteditor
./quick-build.sh native
./quick-build.sh build-run documenteditor
./quick-build.sh run
```

Available commands are `js`, `native`, `all`, `build-run`, `run`, and `check`. Use
`./quick-build.sh all documenteditor` to build JavaScript and then the native
desktop application. The helper does not fetch repositories or run the full
deployment pipeline.

Use `./quick-build.sh build-run documenteditor` for the complete quick loop:
build the selected JavaScript component, rebuild the native desktop executable,
copy that executable into the deployed runtime, and launch DesktopEditors.

`js` writes generated files into `web-apps/deploy/`; `native` writes the
incremental executable under `desktop-apps/win-linux/build/linux_64/`. The
`run` command launches the previously deployed binary under
`build_tools/out/linux_64/onlyoffice/desktopeditors/`, so use a full integration
build when the new JavaScript must be copied into that final output.

### Fast loop

```bash
cd /home/ravikumar/Desktop/dev/<repo>
git diff --check
git status --short
```

Edit one owning repository, run its local check, inspect the generated or
compiled output, and repeat. Run the full Desktop Editors integration build
only after the component change is ready.

### JavaScript changes in `web-apps`

The build files are under `web-apps/build`:

```bash
cd /home/ravikumar/Desktop/dev/web-apps/build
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
cd /home/ravikumar/Desktop/dev/sdkjs
make -n
make
```

Use `make -n` first to see the commands. Generated files are under
`sdkjs/deploy/` and are consumed by the web-apps build.

### Form changes in `sdkjs-forms`

For a changed JavaScript file:

```bash
cd /home/ravikumar/Desktop/dev/sdkjs-forms
node --check path/to/changed-file.js
git diff --check
```

Then run the relevant consuming Grunt task from `web-apps/build`.

### Desktop shell changes in `desktop-apps`

After a successful build has generated the qmake Makefile, rebuild only the
desktop application:

```bash
cd /home/ravikumar/Desktop/dev/desktop-apps/win-linux
LD_LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:/home/ravikumar/Desktop/dev/build_tools/tools/linux/sysroot/ubuntu16-amd64-sysroot/usr/lib/x86_64-linux-gnu" \
  make -f Makefile.linux_64 -j"$(nproc)"
```

The library path is required because the sysroot GCC frontend uses legacy
libraries such as `libisl.so.15`. Keep host libraries first so host tools and
newer runtime libraries do not load the sysroot's old `libstdc++.so.6`.

Regenerate the Makefile through build_tools when the `.pro` file, include
paths, compiler flags, resources, or linked libraries change.

### Native changes in `core`

Build the affected module when its generated Makefile exists:

```bash
cd /home/ravikumar/Desktop/dev/core/Common
LD_LIBRARY_PATH="/usr/lib/x86_64-linux-gnu:/home/ravikumar/Desktop/dev/build_tools/tools/linux/sysroot/ubuntu16-amd64-sysroot/usr/lib/x86_64-linux-gnu" \
  make -f Makefile.linux_64 -j"$(nproc)"
```

Use the matching module directory for changes in `PdfFile`, `DocxRenderer`,
`UnicodeConverter`, or another core component. Rebuild dependencies before
their consumers.

### Static content changes

For dictionaries, fonts, templates, and plugins, check paths and filenames:

```bash
cd /home/ravikumar/Desktop/dev/<repo>
git diff --check
git status --short
```

Run deployment or a small package build and confirm the files appear in the
generated Desktop Editors output.

### Run the existing binary

```bash
cd /home/ravikumar/Desktop/dev/build_tools/out/linux_64/onlyoffice/desktopeditors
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
cd /home/ravikumar/Desktop/dev/build_tools
./tools/linux/python3/bin/python ./configure.py \
  --branch master \
  --module desktop \
  --sysroot 1 \
  --update 0 \
  --clean 0 \
  --qt-dir "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

Use `--clean 1` only when generated configuration or stale artifacts make an
incremental result unreliable.

## 8. Build from source

### Prepare dependencies

The first Linux run can install or download Python, Qt, CMake, sysroot, and system dependencies:

```bash
cd /home/ravikumar/Desktop/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

The current setup uses the Ubuntu 16 compatibility sysroot for target compilation and host libraries first so Ubuntu 26.04 tools such as `ninja` continue to run.

On Ubuntu 26.04, qmake-generated Linux Makefiles also replace the legacy
sysroot `libGL.so` with `/usr/lib/x86_64-linux-gnu/libGL.so`. The old Ubuntu 16
Mesa linker object is rejected by the modern Ubuntu linker. This adjustment is
performed automatically by build_tools after qmake generation.

### Full Desktop Editors build

```bash
cd /home/ravikumar/Desktop/dev/build_tools/tools/linux
python3 ./automate.py desktop
```

For a light source update while developing:

```bash
python3 ./automate.py desktop --update-light=1
```

The high-level sequence is:

```text
update repositories -> build dependencies -> configure -> native build -> JavaScript build -> deploy
```

Generated output is normally under:

```text
/home/ravikumar/Desktop/dev/build_tools/out/linux_64/onlyoffice/desktopeditors/
```

### Run the built application

Run from the active graphical desktop user, not a root shell:

```bash
cd /home/ravikumar/Desktop/dev/build_tools/out/linux_64/onlyoffice/desktopeditors
LD_LIBRARY_PATH=./ ./DesktopEditors
```

### Build without updating repositories

When all sibling sources are already checked out and you want to preserve local branches:

```bash
cd /home/ravikumar/Desktop/dev/build_tools
./tools/linux/python3/bin/python ./configure.py \
  --branch master \
  --module desktop \
  --sysroot 1 \
  --update 0 \
  --qt-dir "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

Use `--update 0` carefully: it prevents build_tools from synchronizing repositories, which is useful when developing local changes.

## 9. Focused tests and checks

Always run the narrowest relevant test first.

### General checks

```bash
cd /home/ravikumar/Desktop/dev/<repo>
git diff --check
```

Check JavaScript syntax or repository-defined tests from the repository's `package.json`:

```bash
cd /home/ravikumar/Desktop/dev/web-apps
npm test
```

If no `test` script exists, inspect available scripts:

```bash
npm run
```

Use the repository's documented Grunt tasks when a change affects generated JavaScript:

```bash
cd /home/ravikumar/Desktop/dev/web-apps
npm install
npx grunt --help
```

For `sdkjs`, inspect its build scripts and run the smallest matching build/test task:

```bash
cd /home/ravikumar/Desktop/dev/sdkjs
make help 2>/dev/null || true
cat Makefile
```

For native `core`, use the module's existing build or test instructions and avoid inventing a new build system. Build_tools is the integration test for the complete Desktop Editors product.

For static content repositories such as `dictionaries`, `core-fonts`, and `document-templates`, validate paths, file names, licenses, and that the files appear in the deployed output.

## 10. Clean and rebuild

Use a clean build when changing build configuration, generated files, compiler settings, or major cross-repository interfaces:

```bash
cd /home/ravikumar/Desktop/dev/build_tools
python3 ./configure.py --clean=1 --module=desktop --update=0 --sysroot=1 \
  --qt-dir "$PWD/tools/linux/qt_build/Qt-5.9.9"
./tools/linux/python3/bin/python ./make.py
```

For normal source iteration, prefer `--clean=0` and `--update=0` where supported so existing artifacts are reused.

Do not delete all source directories as a first troubleshooting step. Record the first real compiler or linker error before cleaning.

## 11. Packaging and release

Windows package defaults live in `tools/win/package-config.json`. Set `version` to the complete four-part release version (for example, `1.0.0.1`; change it to `1.0.0.2` for the next release). From `build_tools/tools/win`, run `python automate.py desktop` to build the Windows desktop application and package it, or run `python automate.py package` to package existing build output only; the `package` command does not invoke a native or JavaScript build. The package-only command accepts `--version`, `--platform`, `--clean`, and `--no-clean`; these override the config defaults. The same config supplies defaults to the lower-level Windows package scripts and native Windows version metadata. Installer/archive names and installer display labels use the complete four-part version. Advanced Installer keeps the MSI `ProductVersion` field in its supported numeric format while showing the complete release version in Add/Remove Programs. After packaging succeeds, the complete release version is written to `build_tools/version`; failed packaging leaves that file unchanged. Native Windows builds split the configured version into the three-part product version and build number automatically.

After a successful build, create Linux packages from the build_tools root:

```bash
cd /home/ravikumar/Desktop/dev/build_tools
python3 ./make_package.py \
  --platform linux_x86_64 \
  --targets desktop
```

Available package targets are defined by the packaging scripts and commonly include:

```text
tar
deb
rpm
rpm-suse
```

Build selected formats:

```bash
python3 ./make_package.py --platform linux_x86_64 --targets desktop tar deb
python3 ./make_package.py --platform linux_x86_64 --targets desktop rpm rpm-suse
```

Supply release metadata when needed:

```bash
python3 ./make_package.py \
  --platform linux_x86_64 \
  --targets desktop \
  --version 9.9.9 \
  --build 1 \
  --branch master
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
cd /home/ravikumar/Desktop/dev
for repo in build_tools core sdkjs sdkjs-forms onlyoffice.github.io web-apps dictionaries core-fonts desktop-sdk desktop-apps document-templates; do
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
