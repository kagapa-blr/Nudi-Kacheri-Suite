---
layout: default
title: Quick Build and Testing
permalink: /developer/en/quick-build-testing.html
---

# Quick Build and Testing on Windows

Use the smallest build that exercises the code you changed. `python .\automate.py desktop` is the release build-and-package command: it removes prior desktop outputs, forces a clean rebuild of configured native projects, rebuilds all editor frontends, then creates a clean package. Use it for release candidates, not for each edit. The Windows build commands use checked-out local sources and keep repository updates disabled (`--update=0`).

## Start from a prepared workspace

These commands assume the sibling repositories and Windows tools are already installed and configured: Visual Studio C++ tools, Qt, Python, Node.js/npm, and the repository dependencies. Run them from `build_tools\tools\win` in a PowerShell or Developer PowerShell:

```powershell
$repoRoot = "C:\path\to\Nudi-Kacheri-Suite"
cd "$repoRoot\build_tools\tools\win"
python .\automate.py check
```

The first frontend build may install npm dependencies if `node_modules` is missing; that initial install can take time and use the network. Subsequent runs reuse installed dependencies. `desktop` cleans generated desktop/application outputs and native project targets; it deliberately retains downloaded and built third-party dependency caches, and it does not update repositories. The three SDKJS plugin runtime files are cached under `build_tools\cache\sdkjs-plugins\v1`. Before a clean deployment removes the staged application, the build copies any existing runtime files into that cache; later deployments reuse them without downloading. If both the cache and staged copies are missing, the first successful download is still required. A failed download does not replace a valid cached file. Delete that specific cache folder only when you intentionally want to refresh those upstream files. Keep local edits safe: do not use `clean`, `desktop`, or package-clean options as routine rebuild commands.

## Choose the narrowest test

| Change | Build and test | What it does |
| --- | --- | --- |
| Shared/editor UI in `web-apps` | `python .\automate.py run --editor=documenteditor` | Builds the shared UI plus the selected editor, stages it into the local runtime, then launches the existing native app. |
| One editor UI | Replace `documenteditor` with `spreadsheeteditor`, `presentationeditor`, or `pdfeditor` in the command above. | Avoids rebuilding the other editors. |
| Start page/login UI | `python .\automate.py run --editor=documents` | Builds the shared frontend and start page, stages them, and launches the existing native app. |
| Native desktop shell in `desktop-apps` | `python .\automate.py native` | Configures and incrementally builds the native desktop target, stages the native/runtime outputs, and prunes unused languages. Launch the staged app afterward to test. |
| Native shell plus one editor UI | `python .\automate.py build-run --editor=documenteditor` | Builds the native target and selected frontend, stages both, and launches the app. |
| Several/all editor UIs plus native shell | `python .\automate.py all` | Builds shared UI and the document, spreadsheet, presentation, and PDF editors, then builds/stages native outputs. It does not launch the app. |
| Existing build output only | `python .\automate.py package` | Packages the current output without compiling native or frontend code. |

Supported editor selectors are `documenteditor`, `spreadsheeteditor`, `presentationeditor`, `pdfeditor`, and `documents`. `documents` means the shared/common UI and start page; it is not a fifth editor. `run` now accepts `--editor` so the requested UI is the one staged and launched.

The `native` command is still a broad integration build: it configures the shell, checks native third-party prerequisites, and walks all configured native projects. It no longer deletes Boost's build cache on each run, so existing dependency outputs can be reused. For a change isolated to one core library, use the targeted core workflow below instead of `native`.

## Test JavaScript SDK changes

A change in `sdkjs` is not rebuilt by the `web-apps` quick command. Rebuild the desktop SDK bundle first, then build and launch the consuming editor:

```powershell
cd ..\..\..\sdkjs\build
python .\build.py --desktop
cd ..\..\web-apps\build
python ..\..\build_tools\tools\win\automate.py run --editor=documenteditor
```

Replace the editor selector with the application that exercises the changed SDK behavior. The SDK build writes to `sdkjs\deploy`; the frontend quick build then consumes the current checked-out SDK output. For SDK changes that affect multiple editors, run the focused test in each affected editor, or use `all` for a broad integration check.

For a changed JavaScript file, run a syntax check where applicable before building:

```powershell
node --check path\to\changed-file.js
```

## Test native document-engine changes

`python .\automate.py native` is not a one-library build: it runs the native dependency checks and iterates all configured core, SDK, and desktop projects. Use it for cross-project integration checks, not for each isolated core edit. For a change limited to one core target with an existing generated Makefile, build just that target directly:

```powershell
$repoRoot = "C:\path\to\Nudi-Kacheri-Suite"
$targetDir = Join-Path $repoRoot "core\PdfFile"
$desktopOutput = Join-Path $repoRoot "build_tools\out\win_64\nudi\DesktopEditors"
$converterOutput = Join-Path $desktopOutput "converter"

# Run from a Visual Studio x64 developer environment matching the configured toolchain.
Set-Location $targetDir
nmake /f Makefile.win_64
if ($LASTEXITCODE -ne 0) { throw "PdfFile build failed" }

# Close Desktop Editors first, then stage the updated library in both runtime locations.
$dll = Join-Path $repoRoot "core\build\lib\win_64\PdfFile.dll"
Copy-Item -LiteralPath $dll -Destination $desktopOutput -Force
Copy-Item -LiteralPath $dll -Destination $converterOutput -Force
```

Replace `PdfFile` in the paths and output filename with the affected DLL-producing project (for example, `DocxRenderer`). This example assumes the desktop runtime has already been built and staged, so both destination folders exist. The target's generated `Makefile.win_64` must already exist and match the current configuration; regenerate configuration with `python .\automate.py configure` if it is missing or the Qt/compiler/project configuration changed. This direct build does not rebuild other core dependencies or downstream projects, so use `native` for shared dependency changes, changes spanning multiple projects, or final integration validation. If the project produces an executable rather than a DLL, stage that executable to its corresponding runtime location instead of using the DLL copy commands.

Validate the specific format path with representative files: open/import, edit if applicable, save/export, and reopen/round-trip the result. A UI-only smoke test does not verify a document-engine change.

## Quick checks before launching

Run repository-local checks first, then inspect generated output and the Git changes:

```powershell
cd C:\path\to\Nudi-Kacheri-Suite\component-repo
git diff --check
git status --short
```

After the app launches, test the affected editor and behavior, not just startup. For a change that crosses repositories or generated interfaces, finish with `python .\automate.py all` and the relevant end-to-end file workflow. For a fresh release build and package, run `python .\automate.py desktop` from `build_tools\tools\win`; optionally pass `--version 1.2.3.4` to set the four-part package version. This command cleans generated application outputs, clean-builds native project targets, builds all editor frontends, and packages the result. It reuses dependency caches and does not update repositories.
