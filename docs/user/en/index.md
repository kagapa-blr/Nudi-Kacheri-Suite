---
layout: guide
title: User Guide
permalink: /user/en/index.html
lang: en
---

# Nudi Kacheri Suite User Guide

[← Back to Home](../../index.en.html)

Nudi Kacheri Suite is a free, open-source office suite made for working in Kannada. It combines document, spreadsheet, presentation and PDF editors with the Nudi Kannada keyboard. It is developed and maintained by KANNADA GANAKA PRATISTHANA and is based on the open-source ONLYOFFICE project.

## What you can do

- Create and edit text documents, spreadsheets, presentations, and PDF files.
- Type Kannada using the Nudi keyboard layout and Unicode output.
- Convert Nudi ASCII text to Unicode, and Unicode back to ASCII, from **File → Kannada Conversion** in the document editor.
- Check spelling in Kannada and English.
- Open, save, import, and export common office document formats.
- Work offline after the application is installed. The Help pages need an internet connection unless help files are installed.

## Supported platforms

- **Windows 10 or 11, 64-bit** — use the `.exe` installer for a normal installation, or the `.zip` archive for a portable copy.
- **Ubuntu/Debian Linux** — use the `.deb` package when the release includes one.

## Typing in Kannada

- **Windows** — the Nudi Kannada keyboard starts with the application and closes when you exit it.
- **Linux** — the Nudi Kannada keyboard also starts with the application, and your previous keyboard returns when you exit it. To switch between Kannada and English, add **Nudi Kannada** to the desktop's input sources and press Super+Space.

## Guides by application

<div class="card-grid">
  {% for item in site.data.user_guides[1].pages %}
  <div class="card">
    <h3>{{ item.en }}</h3>
    <p>{{ item.description.en }}</p>
    <a href="{{ item.path }}">Open the guide →</a>
  </div>
  {% endfor %}
</div>

## Install and download

<div class="card-grid">
  <div class="card">
    <h3>Installation Guide</h3>
    <p>Install Nudi Kacheri Suite on Ubuntu/Debian or Windows and enable Kannada Nudi input.</p>
    <a href="installation.html">Read Installation Guide →</a>
  </div>

  <div class="card">
    <h3>Download Releases</h3>
    <p>Download the latest official packages and review the release notes.</p>
    <a href="https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest">Open GitHub Releases →</a>
  </div>
</div>

## Updating the application

Use **About → Check for updates** in the desktop application. If an update is available, the application asks before it downloads or installs it. Save your documents first.

Two cases need a manual download:

- **Version 1.0.0.3 or older** — download and run the new installer once. Later versions can then update from inside the application.
- **Portable ZIP copy** — download the new ZIP and extract it to a new folder.

If update information cannot be loaded, check your internet connection and use the [GitHub Releases page](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest) to download the correct package manually.

## Getting help

Before reporting a problem, note your operating system, application version, editor in use, and the steps that reproduce the issue. Report reproducible problems through [GitHub Issues](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/issues).

Use the same page for questions, suggestions and contact with the developers. You can also write to [kagapa@gmail.com](mailto:kagapa@gmail.com) or [techkagapa@gmail.com](mailto:techkagapa@gmail.com).

## Related resources

- [Installation instructions](installation.html)
- [License](../../license.html)
- [Developer documentation](../../developer/index.html)
- [Latest release and downloads](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest)
