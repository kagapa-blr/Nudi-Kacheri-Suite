---
layout: default
title: ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ
permalink: /user/kn/installation.html
---

# ಸ್ಥಾಪನೆ ಮಾರ್ಗದರ್ಶಿ

[← ಬಳಕೆದಾರ ಮಾರ್ಗದರ್ಶಿಗೆ ಹಿಂತಿರುಗಿ](index.html)

ಅಧಿಕೃತ ಇನ್‌ಸ್ಟಾಲರ್‌ಗಳನ್ನು [Nudi Kacheri Suite‌ನ ಇತ್ತೀಚಿನ GitHub ಬಿಡುಗಡೆಯಿಂದ](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ. ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗೆ ಹೊಂದುವ ಪ್ಯಾಕೇಜ್ ಆಯ್ಕೆಮಾಡಿ. ಅಪ್ಲಿಕೇಶನ್ ಸ್ಥಾಪಿಸಲು GitHub‌ನ source-code archive ಅನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಬೇಡಿ.

## Ubuntu Linux (`.deb` ಪ್ಯಾಕೇಜ್)

1. ಇತ್ತೀಚಿನ ಬಿಡುಗಡೆಯ **Assets** ವಿಭಾಗದಿಂದ Ubuntu/Debian `.deb` ಪ್ಯಾಕೇಜ್ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.
2. ಪ್ಯಾಕೇಜ್ ಡೌನ್‌ಲೋಡ್ ಆದ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ (ಸಾಮಾನ್ಯವಾಗಿ `~/Downloads`) ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ಸ್ಥಾಪಿಸಿ:

   ```bash
   cd ~/Downloads
   sudo apt update
   sudo apt install ./Nudi-Kacheri-Suite*.deb
   ```

3. ಅಪ್ಲಿಕೇಶನ್‌ಗಳ ಮೆನುವಿನಿಂದ Nudi Kacheri Suite ತೆರೆಯಿರಿ. ಕನ್ನಡ ನುಡಿ ಇನ್‌ಪುಟ್ ಮೂಲ ತಕ್ಷಣ ಕಾಣಿಸದಿದ್ದರೆ, ಸೈನ್ ಔಟ್ ಮಾಡಿ ಮತ್ತೆ ಸೈನ್ ಇನ್ ಮಾಡಿ; ನಂತರ ಡೆಸ್ಕ್‌ಟಾಪ್‌ನ ಇನ್‌ಪುಟ್ ಮೂಲಗಳ ಮೆನುವಿನಿಂದ Nudi ಆಯ್ಕೆಮಾಡಿ.

## Windows (ಶಿಫಾರಸು ಮಾಡಿದ ಇನ್‌ಸ್ಟಾಲರ್)

1. [ಇತ್ತೀಚಿನ GitHub ಬಿಡುಗಡೆ](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ತೆರೆಯಿರಿ ಮತ್ತು **Assets** ವಿಭಾಗದಿಂದ Windows x64 setup `.exe` ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ.
2. ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಇನ್‌ಸ್ಟಾಲರ್ ಚಲಾಯಿಸಿ ಮತ್ತು ಸೂಚನೆಗಳನ್ನು ಅನುಸರಿಸಿ. Windows ಅನುಮತಿ ಸಂದೇಶ ಕೇಳಿದರೆ ಅನುಮತಿಸಿ.
3. Start ಮೆನು ಅಥವಾ Desktop shortcut‌ನಿಂದ **Nudi Kacheri Suite** ತೆರೆಯಿರಿ.

ಬಿಡುಗಡೆಯಲ್ಲಿ portable `.7z` archive ಕೂಡ ಇರಬಹುದು. ಅದನ್ನು ಬಳಸಲು, ನಿಮಗೆ ಪ್ರವೇಶವಿರುವ ಫೋಲ್ಡರ್‌ಗೆ extract ಮಾಡಿ ಆ ಫೋಲ್ಡರ್‌ನಲ್ಲಿರುವ `DesktopEditors.exe` ಚಲಾಯಿಸಿ. Portable archive Start ಮೆನು shortcut‌ಗಳನ್ನು ಸ್ಥಾಪಿಸುವುದಿಲ್ಲ.

## ನವೀಕರಣಗಳು

ಹೊಸ Ubuntu ಮತ್ತು Windows ಪ್ಯಾಕೇಜ್‌ಗಳಿಗಾಗಿ [GitHub Releases](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) ಪರಿಶೀಲಿಸಿ. ನಿಮ್ಮ ಆಪರೇಟಿಂಗ್ ಸಿಸ್ಟಮ್‌ಗೆ ಹೊಂದುವ ಪ್ಯಾಕೇಜ್ ಅನ್ನು ಮೇಲಿನ ಹಂತಗಳಂತೆ ಸ್ಥಾಪಿಸಿ.
