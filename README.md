<p align="center">
  <img src="docs/assets/img/nudi.png" alt="Nudi Kacheri Suite logo" width="96" />
</p>

<h1 align="center">Nudi Kacheri Suite · ನುಡಿ ಕಚೇರಿ ಸೂಟ್</h1>

<p align="center">A free, open-source office suite made for working in Kannada.</p>

<p align="center">
  <a href="https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/kagapa-blr/Nudi-Kacheri-Suite?label=release&color=d71920" /></a>
  <img alt="Platforms: Windows and Linux" src="https://img.shields.io/badge/platforms-Windows%20%7C%20Linux-ffcd00" />
  <a href="LICENSE"><img alt="License: AGPL v3.0" src="https://img.shields.io/badge/license-AGPL%20v3.0-blue" /></a>
</p>

<p align="center">
  <a href="https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest"><b>Download</b></a> ·
  <a href="https://kagapa-blr.github.io/Nudi-Kacheri-Suite/index.en.html">Documentation</a> ·
  <a href="https://kagapa-blr.github.io/Nudi-Kacheri-Suite/index.kn.html">ಕನ್ನಡ ದಾಖಲೆಗಳು</a> ·
  <a href="https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues">Report a problem</a>
</p>

Nudi Kacheri Suite combines text, spreadsheet, presentation and PDF editors with the Nudi Kannada keyboard, Nudi fonts and Kannada text conversion. You can create, view and edit files on your own computer without an internet connection. It works with the Office Open XML formats: `.docx`, `.xlsx` and `.pptx`.

It is developed and maintained by **KANNADA GANAKA PRATISTHANA** (ಕನ್ನಡ ಗಣಕ ಪ್ರತಿಷ್ಠಾನ) and is based on the open-source ONLYOFFICE project.

> **ಕನ್ನಡದಲ್ಲಿ:** ನುಡಿ ಕಚೇರಿ ಸೂಟ್ ಕನ್ನಡ ಕೆಲಸಗಳಿಗಾಗಿ ರೂಪಿಸಲಾದ ಉಚಿತ, ಮುಕ್ತ ಮೂಲ ಕಚೇರಿ ಸೂಟ್. ಸ್ಥಾಪಿಸಲು [ಕನ್ನಡ ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ](https://kagapa-blr.github.io/Nudi-Kacheri-Suite/user/kn/installation.html) ನೋಡಿ.

## Features

**Editors**

- Document editor
- Spreadsheet editor
- Presentation editor
- PDF editor and forms
- Diagram viewer

**Made for Kannada**

- The Nudi Kannada keyboard starts with the application on Windows. On Linux, a Nudi input engine for IBus is included.
- Convert Nudi ASCII text to Unicode, and Unicode back to ASCII, from **File → Kannada Conversion** in the document editor.
- Nudi and Noto Sans Kannada fonts are included.
- The interface is available in Kannada and English.
- Spell checking is included for Kannada and English.

**Everyday work**

- Open and save common formats, including DOCX, XLSX, PPTX, ODT, ODS, ODP, RTF, TXT, CSV and PDF
- Password protection for files
- Light and dark themes
- Plugins
- Optional connection to cloud services such as Nextcloud, ownCloud and Seafile

## Install

Download the package for your computer from the [latest release](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest).

| System | Package | Notes |
| --- | --- | --- |
| Windows 10 or 11, 64-bit | `Nudi-Kacheri-Suite-<version>-win-x64.exe` | Recommended. Adds shortcuts and supports updates from inside the application. |
| Windows 10 or 11, 64-bit | `Nudi-Kacheri-Suite-<version>-win-x64.zip` | Portable copy. Extract it and run `DesktopEditors.exe`. |
| Ubuntu or Debian | `.deb` | Use it when the release includes one. Otherwise, build it from source. |

The Windows packages are not digitally signed yet, so Windows may show a warning before the installer starts. Download them only from this repository's releases page.

Step-by-step guides: [English](https://kagapa-blr.github.io/Nudi-Kacheri-Suite/user/en/installation.html) · [ಕನ್ನಡ](https://kagapa-blr.github.io/Nudi-Kacheri-Suite/user/kn/installation.html)

### Updates

Open **About → Check for updates**. The application asks before it downloads or installs anything. If you have version 1.0.0.3 or older, download and run the new installer once; later versions can then update from inside the application.

## Components

This repository ties the components together as Git submodules and records the exact commit of each one.

| Component | Purpose |
| --- | --- |
| [desktop-apps](https://github.com/kagapa-blr/desktop-apps) | Desktop application, start page and installers |
| [desktop-sdk](https://github.com/kagapa-blr/desktop-sdk) | Connects the desktop application to the editors |
| [web-apps](https://github.com/kagapa-blr/web-apps) | Editor interface: toolbars, menus, panels and dialogs |
| [sdkjs](https://github.com/kagapa-blr/sdkjs) | Editor engine for documents, spreadsheets, presentations and PDF |
| [core](https://github.com/kagapa-blr/core) | Reading, writing, rendering and converting file formats |
| [core-fonts](https://github.com/kagapa-blr/core-fonts) | Fonts used by the editors |
| [dictionaries](https://github.com/kagapa-blr/dictionaries) | Spelling and hyphenation data |
| [nudikacheri-plugins](https://github.com/kagapa-blr/nudikacheri-plugins) | Editor plugins |
| [build_tools](https://github.com/kagapa-blr/build_tools) | Build and packaging scripts |

The Kannada conversion library and the [Nudi keyboard engine](https://github.com/kagapa-blr/kannada-nudi-keyboard) are submodules of `desktop-apps`.

## Build from source

Get the source code with all its components:

```sh
git clone --recurse-submodules https://github.com/kagapa-blr/Nudi-Kacheri-Suite.git
cd Nudi-Kacheri-Suite
```

**Windows** (Visual Studio C++ tools, Qt 6 and Ninja):

```powershell
cd build_tools\tools\win
python .\automate.py check      # lists missing tools
python .\automate.py build-run  # builds and starts the application
python .\automate.py desktop    # clean release build and installers
```

**Linux:**

```sh
cd build_tools/tools/linux
python3 ./automate.py desktop
```

More detail:

- [Project setup](docs/developer/en/project-setup.md)
- [Quick build and testing on Windows](docs/developer/en/quick-build-testing.md)
- [Development and packaging](docs/developer/en/development-guide.md)
- [Developer guide](docs/developer/en/developer-guide.md): which component to change, and how to publish a release

## Get involved

- **Found a problem, have a suggestion or want to contact the developers?** Open an [issue](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues). Include your operating system, the application version and the steps that show the problem.
- **Prefer email?** Write to [kagapa@gmail.com](mailto:kagapa@gmail.com) or [techkagapa@gmail.com](mailto:techkagapa@gmail.com).
- **Want to contribute code?** Make the change in the component that owns it, then open a pull request. The [developer guide](docs/developer/en/developer-guide.md) explains where each kind of change belongs.
- **Want to improve the Kannada text?** Corrections to the interface and the guides are welcome.

Contributions must be compatible with the project's AGPL v3.0 licence.

## License

Nudi Kacheri Suite is a modified version based on the original ONLYOFFICE software developed by Ascensio System SIA ([ONLYOFFICE/DesktopEditors](https://github.com/ONLYOFFICE/DesktopEditors)). KANNADA GANAKA PRATISTHANA is not affiliated with, endorsed by or sponsored by Ascensio System SIA. ONLYOFFICE is a trademark of Ascensio System SIA.

Nudi Kacheri Suite is licensed under the GNU Affero General Public License v3.0 (AGPL-3.0-only) with the additional terms under its Section 7 in [LICENSE](LICENSE): retention of notices and attribution, modification notices, legal notices in user interfaces, no trademark licence, and CC BY-SA 4.0 for non-code content. The modifications are summarised in [MODIFICATIONS.txt](MODIFICATIONS.txt). Third-party parts keep their own licences, which are listed in the component repositories.

To ask for the complete source code of a released version, open an [issue](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues).
