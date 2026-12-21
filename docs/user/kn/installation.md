---
layout: default
title: ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ
permalink: /user/kn/installation.html
---

# ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ

[← ಬಳಕೆದಾರ ಮಾರ್ಗದರ್ಶಿಗೆ ಹಿಂತಿರುಗಿ](index.html)

ಅಧಿಕೃತ ಇನ್‌ಸ್ಟಾಲರ್‌ಗಳನ್ನು [ನುಡಿ ಕಚೇರಿ ಸೂಟ್‌ನ ಇತ್ತೀಚಿನ GitHub ಬಿಡುಗಡೆಯಿಂದ](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ. ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗೆ ಹೊಂದುವ ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆಮಾಡಿ. ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಾಪಿಸಲು GitHub‌ನ source-code archive ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಡಿ.

## ಸರಿಯಾದ ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆಮಾಡಿ

- **Windows x64 ಇನ್‌ಸ್ಟಾಲರ್ (`.exe`)**: ಸಾಮಾನ್ಯ ಸ್ಥಾಪನೆ, Start ಮೆನು shortcut ಮತ್ತು ಸ್ವಯಂ ನವೀಕರಣಗಳಿಗೆ ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ.
- **Windows x64 ZIP (`.zip`)**: portable/archive ಬಳಕೆಗಾಗಿ. ಅಪ್ಲಿಕೇಶನ್ ತೆರೆಯುವ ಮೊದಲು ಬರೆಯಬಹುದಾದ ಫೋಲ್ಡರ್‌ಗೆ extract ಮಾಡಿ.
- **Windows 7z (`.7z`)**: ಕೈಯಾರೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು ಐಚ್ಛಿಕ archive. ಅಪ್ಲಿಕೇಶನ್‌ನ built-in updater ZIP ಬಳಸುತ್ತದೆ, 7z ಅಲ್ಲ.
- **Ubuntu/Debian (`.deb`)**: ಬೆಂಬಲಿತ Ubuntu/Debian ವ್ಯವಸ್ಥೆಗಳಿಗಾಗಿ ಪ್ಯಾಕೇಜ್.

## Ubuntu Linux (`.deb` ಪ್ಯಾಕೇಜ್)

1. ಇತ್ತೀಚಿನ ಬಿಡುಗಡೆಯ **Assets** ವಿಭಾಗದಿಂದ Ubuntu/Debian `.deb` ಪ್ಯಾಕೇಜ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.
2. ಪ್ಯಾಕೇಜ್ ಡೌನ್‌ಲೋಡ್ ಆದ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ (ಸಾಮಾನ್ಯವಾಗಿ `~/Downloads`) ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ಸ್ಥಾಪಿಸಿ:

   ```bash
   cd ~/Downloads
   sudo apt update
   sudo apt install ./Nudi-Kacheri-Suite*.deb
   ```

3. ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಮೆನುವಿನಿಂದ ನುಡಿ ಕಚೇರಿ ಸೂಟ್ ತೆರೆಯಿರಿ.
4. Desktop input-source ಮೆನುವಿನಿಂದ Nudi ಕನ್ನಡ input source ಆಯ್ಕೆಮಾಡಿ. ಅದು ತಕ್ಷಣ ಕಾಣಿಸದಿದ್ದರೆ sign out ಮಾಡಿ ಮತ್ತೆ sign in ಮಾಡಿ.

## Windows (ಶಿಫಾರಸು ಮಾಡಿದ ಇನ್‌ಸ್ಟಾಲರ್)

1. [ಇತ್ತೀಚಿನ GitHub ಬಿಡುಗಡೆ](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ತೆರೆಯಿರಿ ಮತ್ತು **Assets** ವಿಭಾಗದಿಂದ Windows x64 setup `.exe` ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.
2. ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಇನ್‌ಸ್ಟಾಲರ್ ಚಲಾಯಿಸಿ ಮತ್ತು ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. Windows ಅನುಮತಿ ಸಂದೇಶ ಕೇಳಿದರೆ ಅನುಮತಿಸಿ.
3. Start ಮೆನು ಅಥವಾ Desktop shortcut‌ನಿಂದ **ನುಡಿ ಕಚೇರಿ ಸೂಟ್** ತೆರೆಯಿರಿ.
4. ಕನ್ನಡದಲ್ಲಿ ಟೈಪ್ ಮಾಡಲು Windows input-language ಮೆನುವಿನಿಂದ Nudi input source ಆಯ್ಕೆಮಾಡಿ.

ಬಿಡುಗಡೆಯಲ್ಲಿ portable `.zip` ಅಥವಾ `.7z` archive ಕೂಡ ಇರಬಹುದು. ಅದನ್ನು ನಿಮಗೆ ಪ್ರವೇಶವಿರುವ ಫೋಲ್ಡರ್‌ಗೆ extract ಮಾಡಿ ಆ ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವ `DesktopEditors.exe` ಚಲಾಯಿಸಿ. Portable archive Start ಮೆನು shortcut‌ಗಳನ್ನು ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ.

## ನವೀಕರಣಗಳು

ಅಪ್ಲಿಕೇಶನ್‌ನೊಳಗೆ **About → Check for updates** ಆಯ್ಕೆಮಾಡಿ. ನವೀಕರಣ ಲಭ್ಯವಿದ್ದರೆ ತೋರಿಸಲಾದ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಡೌನ್‌ಲೋಡ್ ಹಾಗೂ restart ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. Restart ಮಾಡುವ ಮೊದಲು ತೆರೆದಿರುವ ದಸ್ತಾವೇಜುಗಳನ್ನು ಉಳಿಸಿ.

ನವೀಕರಣ ಮಾಹಿತಿ ಲೋಡ್ ಆಗದಿದ್ದರೆ, ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು [GitHub Releases ಪುಟದಿಂದ](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ನಿಮ್ಮ Windows ಅಥವಾ Ubuntu ವ್ಯವಸ್ಥೆಗೆ ಹೊಂದುವ ಪ್ಯಾಕೇಜ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.

## ಸಮಸ್ಯೆ ಪರಿಹಾರ

- ಸ್ಥಾಪನೆಯ ನಂತರ ಅಪ್ಲಿಕೇಶನ್ ತೆರೆಯದಿದ್ದರೆ Windows ಅನ್ನು restart ಮಾಡಿ ಮತ್ತು ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ.
- ಕನ್ನಡ input ಕಾಣಿಸದಿದ್ದರೆ sign out ಮಾಡಿ ಮತ್ತೆ sign in ಮಾಡಿ; ನಂತರ system input-source ಮೆನುವಿನಿಂದ Nudi ಆಯ್ಕೆಮಾಡಿ.
- ಪ್ಯಾಕೇಜ್ ತಿರಸ್ಕರಿಸಲ್ಪಟ್ಟರೆ ಅದು ನಿಮ್ಮ operating system ಮತ್ತು architecture‌ಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತದೆಯೇ ಪರಿಶೀಲಿಸಿ; ಅಧಿಕೃತ release‌ನಿಂದ ಮತ್ತೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.
- ಮರುಉತ್ಪಾದಿಸಬಹುದಾದ ಸಮಸ್ಯೆಗಳನ್ನು ನಿಮ್ಮ OS ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್ ಆವೃತ್ತಿಯೊಂದಿಗೆ [GitHub Issues](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues) ಮೂಲಕ ವರದಿ ಮಾಡಿ.
