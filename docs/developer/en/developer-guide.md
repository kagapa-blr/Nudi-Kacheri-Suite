---
layout: default
title: Developer Guide
permalink: /developer/en/developer-guide.html
lang: en
---

# Nudi Kacheri Suite Developer Guide

Nudi Kacheri Suite is maintained by KANNADA GANAKA PRATISTHANA. Its source workspace is assembled from Git submodules. Make source changes inside the submodule that owns the behavior, then record the updated submodule commit in the parent repository.

## Repository map

| Submodule | Owns | Make changes here when you need to change |
| --- | --- | --- |
| `desktop-apps` | Native Desktop Editors frontend and platform shell | Window behavior, application startup, tabs, menus outside the editor, file opening, printing integration, native dialogs, updates, themes at the shell level, Linux/Windows/macOS packaging and branding |
| `desktop-sdk` | Shared desktop SDK and embedded Chromium/editor integration | Desktop SDK interfaces, browser/editor embedding, communication between the native shell and editor pages, shared desktop services |
| `web-apps` | Main editor user interface | Toolbar, panels, menus, dialogs, editor layout, document/spreadsheet/presentation/PDF UI, UI strings and web-side interaction behavior |
| `sdkjs` | JavaScript editor SDK and document model/runtime | Client-side editor APIs, document model behavior, commands, collaboration-facing client logic, shared Word/Cell/Slide/PDF runtime behavior |
| `core` | Native document engines and converters (`x2t` and related components) | File parsing, conversion, rendering, import/export, OOXML/ODF/RTF/PDF and other document-format behavior |
| `core-fonts` | Bundled fonts | Adding or updating fonts shipped with the editors |
| `dictionaries` | Spell-checking and hyphenation data | Adding or correcting a language dictionary, affix data, thesaurus/hyphenation data, or language package content |
| `nudikacheri-plugins` | Editor plugins | Changing a plugin shown on the Plugins tab. The plugins that go into the application are listed in `build_tools/defaults` |
| `build_tools` | Build orchestration, dependency setup, and product build scripts | Building Desktop Editors, preparing dependencies, configuring output, and generating distributable packages |

The `kagapa-blr/*` component repositories are the source of truth for this product unless the team explicitly changes that policy.

## How to route a change

Start with the user-visible symptom and follow this order:

1. **Native application or operating-system behavior**: inspect `desktop-apps` first.
2. **Editor page or toolbar behavior**: inspect `web-apps` first, then `sdkjs` if the UI calls an SDK command or API.
3. **Document content, layout, import, export, or conversion**: inspect `core` first; check `sdkjs` only when the issue is client-side document logic.
4. **Desktop-to-editor bridge or embedded browser behavior**: inspect `desktop-sdk`, then the calling code in `desktop-apps` or `web-apps`.
5. **Spelling or hyphenation**: inspect `dictionaries`; do not change editor logic for a data-only correction.
6. **Packaging, product name, icons, installer, or platform resources**: inspect `desktop-apps/package`, `desktop-apps/common`, and the relevant platform directory.

When the same feature crosses layers, keep each change in its owning repository. For example, a new toolbar command normally needs a `web-apps` UI change, an `sdkjs` command/API change, and possibly a `core` change if it changes file representation. Record and test each submodule commit together in the parent repository.

## Important directories

### `desktop-apps`

- `win-linux/`: Qt/native application implementation and Linux/Windows build entry points.
- `win-linux/src/`: application startup, windows, tabs, editor tools, themes, events, printing, updates, and native integration.
- `macos/`: macOS application implementation.
- `common/`: shared desktop resources, branding, licenses, icons, help, and packaging inputs.
- `package/`: Linux and Windows package generation and product metadata.

### `desktop-sdk`

- `ChromiumBasedEditors/`: Chromium-based editor hosting and desktop integration.
- `HtmlFile/`: HTML/editor-related SDK support.

### `web-apps`

- `apps/documenteditor/`: document editor UI.
- `apps/spreadsheeteditor/`: spreadsheet editor UI.
- `apps/presentationeditor/`: presentation editor UI.
- `apps/pdfeditor/`: PDF editor UI.
- `apps/common/`: shared web UI and common editor functionality.
- `build/`: web-app build and bundling configuration.
- `translation/`: web-app localization resources.
- `test/`: web-app tests.

### `sdkjs`

- `word/`: document editor runtime and model.
- `cell/`: spreadsheet editor runtime and model.
- `slide/`: presentation editor runtime and model.
- `pdf/`: PDF runtime and UI support.
- `common/`: shared SDK/runtime code.
- `build/`: SDK build scripts and bundle configuration.
- `configs/`, `tools/`, `vendor/`: configuration, developer tooling, and third-party code.

### `core`

- `DesktopEditor/`: desktop-facing core integration.
- `OOXML/`, `MsBinaryFile/`, `OdfFile/`, `RtfFile/`: document format handling.
- `PdfFile/`, `HtmlFile/`, `XpsFile/`, `DjVuFile/`, `EpubFile/`: format-specific readers, writers, and converters.
- `DocxRenderer/`, `X2tConverter/`: rendering and conversion paths.
- `Common/`, `OfficeUtils/`: shared native utilities and format infrastructure.

### `dictionaries`

Each language is a separate locale directory such as `en_US` or `en_GB`. Use the locale directory already present for the language you are changing, and keep its dictionary data and accompanying README/license information together.

### `build_tools`

- `tools/linux/`: Linux automation scripts, including the Desktop Editors build entry point.
- `scripts/`: shared build and dependency scripts.
- `tools/`: platform and product-specific build tooling.
- `out/`: generated build output; do not commit it.

## Runtime relationship

```text
Desktop application shell
  desktop-apps
        |
        v
Desktop SDK / embedded Chromium bridge
  desktop-sdk
        |
        +--------------------+
        v                    v
Editor interface        Editor JavaScript runtime
  web-apps                 sdkjs
        |                    |
        +---------+----------+
                  v
        Native document/conversion core
                  core

Spell-check and hyphenation data: dictionaries
Build orchestration and generated output: build_tools
```

The build pipeline is orchestrated by the `build_tools` component. The parent repository itself is not the place to compile individual editor components.

## Working with submodules

Clone or initialize the complete tree:

```bash
git clone --recurse-submodules https://github.com/kagapa-blr/Nudi-Kacheri-Suite.git
cd Nudi-Kacheri-Suite
git submodule update --init --recursive
```

Before changing code, inspect both levels:

```bash
git status --short --branch
git submodule status --recursive
for dir in build_tools core core-fonts desktop-apps desktop-sdk dictionaries nudikacheri-plugins sdkjs web-apps; do
  git -C "$dir" status --short --branch
done
```

A normal change has two commits:

1. Commit the source change in the affected submodule repository.
2. Commit the updated submodule pointer in this parent repository.

Example:

```bash
cd web-apps
git switch -c customize-toolbar
git add <changed-files>
git commit -m "Customize editor toolbar"
cd ..
git add web-apps
git commit -m "Update web-apps for toolbar customization"
```

Do not edit files inside a submodule and expect the parent commit alone to preserve them. The parent stores only the submodule commit ID. Push the submodule branch/commit to the configured custom remote before sharing the parent commit.

## Build and test

The source build is driven by the local [`build_tools`](https://github.com/kagapa-blr/build_tools) submodule. Follow the [build_tools README](https://github.com/kagapa-blr/build_tools#readme), [project setup guide](project-setup.html), and [development guide](development-guide.html) for supported operating-system packages, compiler versions, Qt/Chromium dependencies, and output paths. On Linux, the Desktop Editors build entry point is `build_tools/tools/linux/automate.py`:

```bash
cd build_tools/tools/linux
python3 ./automate.py desktop
```

On Windows, use `build_tools\tools\win\automate.py`; see [Quick build and testing](quick-build-testing.html).

The local `desktop-apps/package/Makefile` expects generated build output under a `build_tools/out/<platform>/<company>/` tree, so package creation is not a standalone operation.

Use the narrowest validation for the change:

- Native or packaging change: build the affected platform target and launch the resulting application.
- `web-apps` change: run its documented build and test commands, then exercise the affected editor in the desktop application.
- `sdkjs` change: run its documented build/test checks and exercise the affected command or document type.
- `core` change: run the relevant converter or format tests, then open, save, and round-trip representative files.
- `dictionaries` change: test spelling and hyphenation for the affected locale in the built application.

Always test the complete user path after a cross-repository change: launch the desktop shell, open a representative file, perform the customized action, save/export it, close it, and reopen the result.

## Windows release and automatic updates

Windows release artifacts are generated below the `desktop-apps\package` directory on the build machine:

| Location | Artifact | Purpose |
| --- | --- | --- |
| `desktop-apps\package\inno` | `Nudi-Kacheri-Suite-<version>-win-x64.exe` | Primary installer for normal installed Windows applications. The older `...-x64.exe` name is also accepted by the feed workflow. |
| `desktop-apps\package\inno` | `Nudi-Kacheri-Suite-Standalone-<version>-win-x64.exe` | Optional installer that includes the offline help files. The feed workflow ignores it. |
| `desktop-apps\package\zip` | `Nudi-Kacheri-Suite-<version>-win-x64.zip` | ZIP archive for portable copies. The update feed also needs it. |
| `desktop-apps\package\zip` | `Nudi-Kacheri-Suite-<version>-win-x64.7z` | Optional smaller/manual-download archive. The feed workflow converts it to ZIP only when no ZIP was uploaded. |

The safest release should contain the installer, ZIP, and 7z assets. The installer updates installed copies. Portable copies cannot update themselves yet, so their users download the new ZIP. The packages are not digitally signed yet: the updater accepts an unsigned installer only from this project's GitHub releases, after checking its hash.

### Release checklist and pipeline order

Keep these stages in order. Do not test automatic updates before the feed has been generated and verified.

1. Set `version` in `build_tools\tools\win\package-config.json` and use the matching release tag, for example `v1.0.0.5`.
2. Push the source and documentation changes to `master`. The update-feed workflow validates the latest published release on every `master` push; it does not replace the package build or release upload.
3. Build the Windows packages. Confirm that the expected files exist in:
   - `<repository>\desktop-apps\package\inno`
   - `<repository>\desktop-apps\package\zip`
4. Confirm the version and architecture in every filename. Prefer the `-win-x64` naming convention:
   - `Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe`
   - `Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip`
   - `Nudi-Kacheri-Suite-1.0.0.5-win-x64.7z`
5. Create or open the GitHub release for the exact tag. Upload the Windows `.exe` from `package\inno` directly to the release Assets section.
6. Upload the `.zip` and optional `.7z` files from `package\zip` to the same release. Keep one installer and one ZIP for the target version; one additional 7z asset is optional. Duplicate old and new names can make the feed workflow reject the release.
   To tell Linux users about the version too, upload the package `nudi-kacheri-suite_<version>_amd64.deb` (without the `-help` and `-dbgsym` packages) before you publish. A package name such as `nudi-kacheri-suite_1.0.0-5_amd64.deb` is recognized as version 1.0.0.5. If no `.deb` is in the release, Linux users are not notified.
7. Publish the release. Publishing automatically triggers the update-feed workflow; it only processes the latest published release and refuses to generate a feed for an older release.
8. Wait for **Publish desktop update feed** to finish successfully. It downloads the release assets, records file sizes, calculates MD5 hashes, uploads `appcast.json`, and verifies that the uploaded asset is non-empty. If the release workflow was skipped or failed, use **Actions → Publish desktop update feed → Run workflow** with the exact tag.
9. Verify that this URL is available before testing the application:
   `https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest/download/appcast.json`
10. Install or launch the released application and use **About → Check for updates**. Test both the same-version result and an upgrade from the previous version. Versions 1.0.0.3 and older cannot install an unsigned update, so their users must run the new installer once.

If the workflow reports that an archive is missing, upload the ZIP from `package\zip` and rerun it. If only a 7z archive is available, the workflow can convert it to ZIP, but uploading the generated ZIP directly is preferred and avoids an extra conversion step.

### How the update feed works

The Windows update service fetches the public feed from:

`https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest/download/appcast.json`

The Linux application reads the same feed directly with `curl` (`win-linux/src/platform_linux/cupdatemanager.cpp`). It compares the versions, and **Download update** opens the link of the `.deb` package in the browser. The user installs the package.

The feed contains the release version and package entries similar to:

```json
{
  "package": {
    "version": "1.0.0.5",
    "win_64": {
      "iss": {
        "url": "https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/download/v1.0.0.5/Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe",
        "md5": "...",
        "size": "...",
        "maxVersion": "1.0.0.5"
      },
      "archive": {
        "url": "https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/download/v1.0.0.5/Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip",
        "md5": "...",
        "size": "..."
      }
    },
    "linux_64": {
      "deb": {
        "url": "https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/download/v1.0.0.5/nudi-kacheri-suite_1.0.0-5_amd64.deb",
        "size": "..."
      }
    }
  }
}
```

On Windows, the application sends its current version, package type, architecture, and any previously downloaded package information to the update service. The service compares versions and selects the package as follows:

- Installed Windows builds use the `iss` installer entry when it is valid for the current version.
- The `archive` entry describes the ZIP package. Portable copies are updated by hand for now.
- The package hash is checked before a cached download is reused or installed.
- The downloaded package is verified, installed or extracted, and the application is restarted when required.
- If the feed is unavailable, malformed, missing a URL, or the download fails, the About window keeps the error status and provides the Releases link instead of showing a false success.
- When no newer version exists, the About window shows the green latest-version status with the current version number.

The source of this process is the `desktop-apps` update manager and update daemon. The release automation is defined in `.github\workflows\publish-update-feed.yml`; keep that workflow and the package naming conventions synchronized when changing the release format.

## Customization rules

- Keep product-specific behavior and branding in the custom fork or a clearly named customization area; avoid modifying third-party vendor code unless required.
- Prefer existing APIs and extension points in `web-apps` and `sdkjs` before changing `core`.
- Treat generated bundles and build output as artifacts. Change source/configuration and regenerate them using the repository build process.
- Keep localization changes in the owning localization area: editor UI translations in `web-apps/translation` and language data in `dictionaries`.
- Preserve upstream compatibility where practical. For every customization, record the affected submodule, upstream version/base commit, reason, and validation performed.
- Keep the ONLYOFFICE attribution, the licence files and the notices in the About window. Record notable changes in `MODIFICATIONS.txt`, and check the AGPL and third-party licence files before redistributing a build. See the [License page](../../license.html).

## Project repositories

- [Nudi Kacheri Suite](https://github.com/kagapa-blr/Nudi-Kacheri-Suite)
- [Build tools](https://github.com/kagapa-blr/build_tools)
- [Desktop application](https://github.com/kagapa-blr/desktop-apps)
- [Editor interface](https://github.com/kagapa-blr/web-apps)
- [Document engine](https://github.com/kagapa-blr/core)
