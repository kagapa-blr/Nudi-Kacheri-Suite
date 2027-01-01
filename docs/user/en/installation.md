---
layout: guide
title: Installation Guide
permalink: /user/en/installation.html
lang: en
---

# Installation Guide

[← Back to the User Guide](index.html)

Download official installers from the [latest Nudi Kacheri Suite GitHub release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest). Choose the package that matches your operating system. Do not download the GitHub source-code archives to install the application.

## Choose the correct package

- **Windows x64 installer (`Nudi-Kacheri-Suite-<version>-win-x64.exe`)**: recommended. Adds shortcuts and supports updates from inside the application. Requires 64-bit Windows 10 or 11.
- **Windows x64 ZIP (`.zip`) or 7z (`.7z`)**: portable copy. Extract it to a folder you can write to before starting the application.
- **Ubuntu/Debian (`.deb`)**: not every release includes this package. If it is missing from **Assets**, no Linux package was published for that version.

## Ubuntu Linux (`.deb` package)

1. Open the latest release and download the Ubuntu/Debian `.deb` asset.
2. Open a terminal in the folder where the package was downloaded (usually `~/Downloads`) and install it:

   ```bash
   cd ~/Downloads
   sudo apt update
   sudo apt install ./nudi-kacheri-suite_*.deb
   ```

3. Launch Nudi Kacheri Suite from the applications menu.
4. The Nudi Kannada keyboard starts with the application. To switch between Kannada and English, add **Nudi Kannada** in **Settings → Keyboard → Input Sources** and press Super+Space.

## Windows (recommended installer)

1. Open the [latest release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) and download the Windows x64 setup `.exe` from **Assets**.
2. Run the downloaded installer and follow its prompts. Approve the Windows permission prompt if shown. The installer is not digitally signed yet, so Windows may show a warning. Check that you downloaded it from the official release page, then choose **More info → Run anyway**.
3. Launch **Nudi Kacheri Suite** from the Start menu or desktop shortcut.
4. The Nudi Kannada keyboard starts with the application. You do not need to add a Windows input language.

The release may also include a portable `.zip` or `.7z` archive. Extract the archive to a folder you can access and run `DesktopEditors.exe`; portable archives do not install Start menu shortcuts.

## Updates

Use **About → Check for updates** inside the application. When an update is available, the application shows the version and asks before it downloads or installs it. Save your work first.

- **From version 1.0.0.3 or older**: download and run the new installer once. Later versions can then update from inside the application.
- **Ubuntu Linux**: **Download update** opens the download of the new `.deb` package in your browser. Install it as described above.
- **Portable copy**: download the new ZIP and extract it to a new folder.

If update information cannot be loaded, verify your internet connection and download the matching Windows or Ubuntu package from the [GitHub Releases page](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest).

## Troubleshooting

- If the application does not start after installation, restart Windows and try again.
- If Kannada input is missing on Windows, close Nudi Kacheri Suite completely and start it again. If you use security software, check that it has not blocked `Kannada.exe`.
- If Kannada input is missing on Linux, sign out and back in, then start Nudi Kacheri Suite again. If it is still missing, check that the `ibus` and `ibus-gtk3` packages are installed.
- If a package is rejected, confirm that it matches your operating system and architecture and download it again from the official release.
- Report reproducible problems through [GitHub Issues](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues), including your OS and application version.
