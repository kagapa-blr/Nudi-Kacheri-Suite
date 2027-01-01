---
layout: default
title: Release Guide
permalink: /developer/en/release-guide.html
lang: en
---

# Release Guide

Releases of Nudi Kacheri Suite are made by hand. A maintainer builds the packages on each operating system, tests them, writes the release notes and uploads the files to GitHub.

**Do not upload a file that has not been tested, and do not publish before everything is checked.** Publishing starts the update announcement: soon after it, installed copies can offer the new version to users.

| Done by hand | Done by GitHub |
| --- | --- |
| Version number, builds, tests, release notes, upload, publishing | `appcast.json`, the file that **About → Check for updates** reads |

The examples below use version `1.0.0.5`. Replace it with your version.

## 1. Files of a release

| System | File to upload | Made in | Needed? |
| --- | --- | --- | --- |
| Windows | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe` | `desktop-apps\package\inno` | **Yes.** Installer, also used for updates |
| Windows | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip` | `desktop-apps\package\zip` | **Yes.** Portable copy |
| Windows | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.7z` | `desktop-apps\package\zip` | Optional. Smaller portable copy |
| Windows | `Nudi-Kacheri-Suite-Standalone-1.0.0.5-win-x64.exe` | `desktop-apps\package\inno` | Optional. Installer with the offline help |
| Linux | `nudi-kacheri-suite_1.0.0-5_amd64.deb` | `desktop-apps/package/deb` | Needed to tell Linux users about the version |
| macOS | None yet | | The update announcement does not support macOS |

- **Do not rename the files.** GitHub finds them by name. In the `.deb` name, `1.0.0-5` means version 1.0.0.5.
- **Every release needs the Windows `.exe` and `.zip`**, also when only Linux changed. Without them `appcast.json` is not made, and **Check for updates** fails on Windows and Linux.
- Do not upload the `-help` and `-dbgsym` `.deb` packages.
- Do not upload `appcast.json` yourself.

## 2. Prepare the version

1. Choose a version higher than the [latest release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest). Never use a published version again for different files.
2. Set the same `version` in both files:
   - `build_tools/tools/win/package-config.json`
   - `build_tools/tools/linux/package-config.json`
3. Commit and push every changed submodule first, then the main repository.
4. Note the commit of the main repository. Build all packages from this commit:

   ```bash
   git pull
   git submodule update --init --recursive
   git status --short
   git rev-parse HEAD
   ```

   `git status --short` must show no source changes.

## 3. Build the packages

On Windows, from the repository folder:

```powershell
cd build_tools
python tools/win/automate.py desktop
```

On Ubuntu, from the repository folder:

```bash
cd build_tools/tools/linux
python3 ./automate.py desktop
```

`desktop` makes a clean build and then the packages. Use it for every release, not `build-run`. The build must end with `Done` and without an error.

## 4. Verify before uploading

Test the package files themselves, not the application from the build folder. Use a computer or virtual machine without the development tools where possible.

### Files

- [ ] Every file has the right name, version and today's date.
- [ ] No file is much smaller or larger than in the last release.
- [ ] An antivirus scan of the Windows files finds nothing.

### Windows installer (`.exe`)

- [ ] It installs on a computer without Nudi Kacheri Suite.
- [ ] It installs over the previous release, and settings and recent files are kept.
- [ ] **About** shows the new version.
- [ ] Uninstalling works.

### Windows portable copies (`.zip`, `.7z`)

- [ ] Each archive extracts without an error.
- [ ] `DesktopEditors.exe` starts from the extracted folder, and **About** shows the new version.

### Ubuntu package (`.deb`)

- [ ] It installs, also over the previous version:

  ```bash
  dpkg-deb --field nudi-kacheri-suite_1.0.0-5_amd64.deb Package Version Architecture
  sudo apt install ./nudi-kacheri-suite_1.0.0-5_amd64.deb
  ```

- [ ] The application starts from the applications menu, and **About** shows the new version.
- [ ] `sudo apt remove nudi-kacheri-suite` removes it.

### Application, on each system

- [ ] A document, a spreadsheet and a presentation can be created, saved, closed and opened again.
- [ ] A PDF opens, and a document can be saved as PDF.
- [ ] Existing `.docx`, `.xlsx` and `.pptx` files open correctly.
- [ ] Typing in Kannada works, with the Nudi keyboard.
- [ ] Printing works.
- [ ] The interface is correct in Kannada and English, and in light and dark mode.
- [ ] Plugins open, and the Plugin Manager shows **NUDIKACHERI PLUGINS**.
- [ ] Everything named in the release notes works.

If a test fails, fix the problem, build again and repeat the tests. Do not upload the old files.

### Checksums

Write down the SHA-256 of each tested file. It is compared after the upload.

Windows, from the repository folder:

```powershell
Get-FileHash desktop-apps\package\inno\*1.0.0.5*.exe, desktop-apps\package\zip\*1.0.0.5* -Algorithm SHA256 | Format-List Path, Hash
```

Ubuntu, from the repository folder:

```bash
sha256sum desktop-apps/package/deb/nudi-kacheri-suite_1.0.0-5_amd64.deb
```

## 5. Write the release notes

Write for users, in simple words. Name only changes that are in the uploaded files, and only systems whose package is uploaded.

```markdown
## Nudi Kacheri Suite v1.0.0.5

One or two sentences about this release.

### New
* ...

### Improved
* ...

### Fixed
* ...

### Known problems
* ...

### Downloads
* Windows 10 and 11 (64-bit), recommended: `Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe`
* Windows, portable: `Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip` or `.7z`
* Ubuntu (64-bit): `nudi-kacheri-suite_1.0.0-5_amd64.deb`

Installation: https://github.com/kagapa-blr/Nudi-Kacheri-Suite/blob/master/docs/user/en/installation.md
```

Check that the user guides in Kannada and English (`docs/user`) still match the new version.

## 6. Create a draft and upload

A draft is visible only to maintainers, and users are not told about it.

1. On GitHub, open **Releases → Draft a new release**.
2. Create the tag `v1.0.0.5`: the letter `v` and the full version. As **Target**, choose the commit from step 2.
3. Use `v1.0.0.5` as the title and paste the release notes.
4. Upload the tested files and wait until every upload is complete.
5. Leave **Set as a pre-release** off. The update announcement does not work for a pre-release.
6. Click **Save draft**, not **Publish release**.

Then check the draft:

- [ ] The tag, title, file names and release notes have the same version.
- [ ] There is one installer, one `.zip` and at most one `.7z` and one `.deb`, without copies under older names. The Standalone installer is separate.
- [ ] The SHA-256 that GitHub shows next to each file is the one from step 4. If it is different, delete the file and upload it again.
- [ ] A second person has read the release notes, where possible.

## 7. Publish

Publish only when every system in the release is verified and all its files are uploaded.

1. Open the draft, select **Set as the latest release** and click **Publish release**.
2. Open **Actions** and wait until **Publish desktop update feed** has succeeded. Until then, **Check for updates** can show an error.
3. Open [`appcast.json`](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest/download/appcast.json) and check that it has the new version, `win_64` and, when a `.deb` was uploaded, `linux_64`.

The action also runs on every push to `master`, always for the latest published release. This is another reason to keep an unfinished release as a draft.

## 8. Check after publishing

- [ ] Download each file from the release page, and install it once on Windows and once on Ubuntu.
- [ ] In the previous version, **About → Check for updates** offers the new version. On Windows it installs it, on Ubuntu it opens the download of the `.deb`. Versions 1.0.0.3 and older cannot install the update, so their users run the new installer once.
- [ ] In the new version, **Check for updates** says that it is the latest version.

## When something goes wrong

| Problem | What to do |
| --- | --- |
| The action reports a missing installer or archive | Check the file names, upload the missing file, then run the action again |
| The action warns about `0 Linux .deb packages` | Expected without a `.deb`. Otherwise upload it with the right name and run the action again |
| The action says that the release is not the latest | Turn off **Set as a pre-release** and select **Set as the latest release** |
| A file was added or replaced after publishing | Run the action again at once. `appcast.json` holds the checksum of the old file, so the update fails until then |
| The published version has a serious fault | Make a new release with a higher version. Do not replace the files: users who already have the version are not offered it again |

To run the action again: **Actions → Publish desktop update feed → Run workflow**, and enter the tag, for example `v1.0.0.5`.

How the application uses `appcast.json` is described in the [Developer guide](developer-guide.html#windows-release-and-automatic-updates).
