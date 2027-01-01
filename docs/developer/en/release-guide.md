---
layout: default
title: Release Guide
permalink: /developer/en/release-guide.html
lang: en
---

# Release Guide

One command makes all the release files of a system, with the right names. You then test them and upload them to GitHub by hand.

1. [Set the version](#1-set-the-version) in `package-config.json`.
2. [Run `automate.py desktop`](#2-build-the-release-files) on Windows and on Ubuntu.
3. [Find the files](#3-find-the-files) in `desktop-apps/package`.
4. [Test them](#4-test-the-files).
5. [Create a draft release](#5-create-the-draft-release) with the tag `v<version>` and upload them.
6. [Publish](#6-publish-and-check) and check the update.

Installed applications then find the new version by themselves: see [How users get the new version](#how-users-get-the-new-version).

The examples use version `1.0.0.5`. Replace it with your version.

## 1. Set the version

Set the same `version` in both files. It must have four numbers and be higher than the [latest release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest).

| System | File |
| --- | --- |
| Windows | `build_tools/tools/win/package-config.json` |
| Ubuntu | `build_tools/tools/linux/package-config.json` |

```json
"version": "1.0.0.5"
```

This number goes into the application and into every file name, and the release tag must match it. Commit and push `build_tools` and the other changed submodules, then the main repository. On each build computer, get the same commit:

```bash
git pull
git submodule update --init --recursive
```

## 2. Build the release files

Windows:

```powershell
cd build_tools\tools\win
python .\automate.py desktop
```

Ubuntu:

```bash
cd build_tools/tools/linux
python3 ./automate.py desktop
```

`desktop` removes the old build, builds everything and makes the packages. It must end with `Done` and no error. It does not upload anything.

| Command | Builds the application | Makes the packages | Use for a release |
| --- | --- | --- | --- |
| `desktop` | Yes, everything from the start | Yes | **Yes** |
| `package` | No | Yes, from the last build | Only to repeat the packaging, when nothing changed since `desktop` |

> **Do not change the version and run only `package`.** The files get the new version in their names, but the application inside is still the old one. After any change to the version or the source, run `desktop` again.

## 3. Find the files

The names are made automatically from the version. **Do not rename the files**, because GitHub and the application's update find them by name.

| System | Folder | File | Upload |
| --- | --- | --- | --- |
| Windows | `desktop-apps\package\inno` | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe` | **Required.** Installer |
| Windows | `desktop-apps\package\zip` | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip` | **Required.** Portable copy |
| Windows | `desktop-apps\package\zip` | `Nudi-Kacheri-Suite-1.0.0.5-win-x64.7z` | Optional. Smaller portable copy |
| Windows | `desktop-apps\package\inno` | `Nudi-Kacheri-Suite-Standalone-1.0.0.5-win-x64.exe` | Optional. Installer with the offline help |
| Ubuntu | `desktop-apps/package/deb` | `nudi-kacheri-suite_1.0.0-5_amd64.deb` | Required to tell Linux users about the version |

- In the `.deb` name the last number comes after a hyphen: `1.0.0-5` is version 1.0.0.5.
- Upload only the files in this table. Leave out everything else in these folders, such as the `-help` and `-dbgsym` `.deb` packages.
- The Windows `.exe` and `.zip` are required in every release, also when only Linux changed. Without them **Check for updates** fails on both systems.
- There is no macOS package yet, and the update check does not support macOS.

## 4. Test the files

Test the files from step 3, not the application in the build folder.

- [ ] Every file name has the new version.
- [ ] The `.exe` installs on a clean computer, and over the previous release.
- [ ] The `.zip` and `.7z` extract, and `DesktopEditors.exe` starts.
- [ ] The `.deb` installs on Ubuntu with `sudo apt install ./nudi-kacheri-suite_1.0.0-5_amd64.deb`.
- [ ] **About** shows the new version in each of them.
- [ ] A document, a spreadsheet and a presentation can be created, saved and opened again, and a PDF opens.
- [ ] Typing in Kannada, printing and plugins work.
- [ ] The changes named in the release notes work.

If a test fails, fix the problem and start again from step 2.

## 5. Create the draft release

A draft is visible only to maintainers, and users are not told about it.

1. On GitHub, open **Releases → Draft a new release**.
2. Create the tag. **The tag is mandatory and must be `v` followed by the version in `package-config.json`:**

   | Version | Tag | |
   | --- | --- | --- |
   | `1.0.0.5` | `v1.0.0.5` | Correct |
   | `1.0.0.5` | `v1.0.5`, `v1.0.0-5`, `v1.0.0.5-beta`, `release-1.0.0.5` | Wrong |

   With a wrong tag the update is not announced. As **Target**, choose the commit that you built.
3. Use the tag as the title, for example `v1.0.0.5`.
4. Write the release notes with the template below.
5. Upload the files from step 3 and wait until all uploads are complete. Do not upload `appcast.json`; GitHub makes it.
6. Leave **Set as a pre-release** off, and click **Save draft**.

Check the draft before you go on:

- [ ] The tag, the title, the release notes and every file name have the same version.
- [ ] All required files are there, each one only once, and none from an older version.
- [ ] The sizes are the same as on your computer.

### Release notes template

Write for users, in simple words. Name only systems whose file is uploaded.

```markdown
## Nudi Kacheri Suite v1.0.0.5

One or two sentences about this release.

### New
* ...

### Improved
* ...

### Fixed
* ...

### Downloads
* Windows 10 and 11 (64-bit), recommended: `Nudi-Kacheri-Suite-1.0.0.5-win-x64.exe`
* Windows, portable: `Nudi-Kacheri-Suite-1.0.0.5-win-x64.zip`
* Ubuntu (64-bit): `nudi-kacheri-suite_1.0.0-5_amd64.deb`
```

## 6. Publish and check

Publish only when the files of every system in the release are tested and uploaded. Users can be offered the new version within minutes.

1. Open the draft, select **Set as the latest release** and click **Publish release**.
2. Open **Actions** and wait until **Publish desktop update feed** has succeeded. It makes `appcast.json`, which tells the application about the new version.
3. Open [`appcast.json`](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest/download/appcast.json). It must show the new version, `win_64`, and `linux_64` when a `.deb` was uploaded.
4. In the previous version, open **About → Check for updates**. It must offer the new version. Versions 1.0.0.3 and older cannot install the update, so their users run the new installer once.

## How users get the new version

You do not send anything to the users. Publishing the release is enough, because the installed application asks GitHub by itself:

```text
You publish the release v1.0.0.5
        |
GitHub Action makes appcast.json (version, file links, checksums)
        |
The installed application reads appcast.json when it starts
        |
1.0.0.5 is higher than the installed version: "Update is available"
        |
Windows: downloads the .exe, then installs it
Ubuntu:  opens the download of the .deb in the browser
```

### When the user is notified

The application checks once, a few seconds after every start, and whenever the user clicks **About → Check for updates**. It needs the internet. An application that stays open finds the new version only after its next start or a manual check.

The notification shows the current and the new version, with three choices:

| Choice | What happens |
| --- | --- |
| **Download** | The update is downloaded |
| **Later** | The user is asked again after the next start |
| **Skip** | The user is not notified about this version again. The next version is offered as usual, and **Check for updates** still offers this one |

Users choose in **Settings → Updates** how this works:

| Setting | Windows | Ubuntu |
| --- | --- | --- |
| **Notify** (default) | Asks before the download and before the installation | Asks before it opens the download |
| **Auto** | Downloads without asking, then asks to restart | Not available |
| **Manual** | No automatic check, only **Check for updates** | The same |

### What happens during the update

| Installed from | Update |
| --- | --- |
| Windows `.exe` | After **Download**, the application downloads the new installer and compares its checksum with `appcast.json`. It then shows **Update is ready to install**. **Restart** closes the application and opens the installer, and the user follows its steps |
| Ubuntu `.deb` | **Download** opens the download of the new `.deb` in the browser. The user installs it with `sudo apt install ./nudi-kacheri-suite_*.deb` |
| Windows `.zip` or `.7z` | A portable copy cannot update itself. The user downloads the new archive and extracts it to a new folder |

### Why the release steps matter

| If the release has | The user sees |
| --- | --- |
| A tag with a version that is not higher than the installed one | No notification |
| No `appcast.json`, because the action has not finished or has failed | No notification, and an error in **Check for updates** |
| No `.deb` | No notification on Ubuntu |
| A Windows file replaced without running the action again | A failed update, because the checksum is different |
| Only a draft or a pre-release | No notification |

## When something goes wrong

To run the action again, open **Actions → Publish desktop update feed → Run workflow** and enter the tag.

| Problem | What to do |
| --- | --- |
| The action does not find the installer or the archive | Compare the version in the tag with the file names. Upload the missing file and run the action again |
| The tag is wrong | Edit the release, choose or create the right tag, then run the action again |
| The action warns about `0 Linux .deb packages` | Expected without a `.deb`. Otherwise upload it and run the action again |
| The action says that the release is not the latest | Turn off **Set as a pre-release** and select **Set as the latest release**, then run the action again |
| A file was replaced after publishing | Run the action again at once, because `appcast.json` has the checksum of the old file |
| The published version has a serious fault | Release a higher version. Users who already have this version are not offered it again |

The [Developer guide](developer-guide.html#windows-release-and-automatic-updates) describes how the application uses `appcast.json`.
