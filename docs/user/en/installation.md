---
layout: default
title: Installation Guide
permalink: /user/en/installation.html
---

# Installation Guide

[← Back to the User Guide](index.html)

Download official installers from the [latest Nudi Kacheri Suite GitHub release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest). Choose the package that matches your operating system. Do not download the GitHub source-code archives to install the application.

## Choose the correct package

- **Windows x64 installer (`.exe`)**: recommended for normal installation, Start menu shortcuts, and automatic updates.
- **Windows x64 ZIP (`.zip`)**: portable/archive installation. Extract it to a writable folder before starting the application.
- **Windows 7z (`.7z`)**: optional manual-download archive. The built-in updater uses ZIP rather than 7z.
- **Ubuntu/Debian (`.deb`)**: package for supported Ubuntu/Debian systems.

## Ubuntu Linux (`.deb` package)

1. Open the latest release and download the Ubuntu/Debian `.deb` asset.
2. Open a terminal in the folder where the package was downloaded (usually `~/Downloads`) and install it:

   ```bash
   cd ~/Downloads
   sudo apt update
   sudo apt install ./Nudi-Kacheri-Suite*.deb
   ```

3. Launch Nudi Kacheri Suite from the applications menu.
4. Open the desktop input-source menu and select the Nudi Kannada input source. If it does not appear immediately, sign out and back in.

## Windows (recommended installer)

1. Open the [latest release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) and download the Windows x64 setup `.exe` from **Assets**.
2. Run the downloaded installer and follow its prompts. Approve the Windows permission prompt if shown.
3. Launch **Nudi Kacheri Suite** from the Start menu or desktop shortcut.
4. Select the Nudi input source from the Windows input-language menu when you want to type Kannada.

The release may also include a portable `.zip` or `.7z` archive. Extract the archive to a folder you can access and run `DesktopEditors.exe`; portable archives do not install Start menu shortcuts.

## Updates

Use **About → Check for updates** inside the application. When an update is available, review the displayed version and follow the download and restart instructions. Close open documents and save your work before restarting.

If update information cannot be loaded, verify your internet connection and download the matching Windows or Ubuntu package from the [GitHub Releases page](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest).

## Troubleshooting

- If the application does not start after installation, restart Windows and try again.
- If Kannada input is missing, sign out and back in, then select Nudi from the system input-source menu.
- If a package is rejected, confirm that it matches your operating system and architecture and download it again from the official release.
- Report reproducible problems through [GitHub Issues](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues), including your OS and application version.
