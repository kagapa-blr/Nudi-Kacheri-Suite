---
layout: default
title: Developer Documentation
permalink: /developer/index.html
lang: en
---

# Developer Documentation

This portal contains the English-only technical documentation for contributors and release maintainers of Nudi Kacheri Suite.

## Start here

- [Project setup](en/project-setup.html) — prepare the repository workspace and component remotes.
- [Developer guide](en/developer-guide.html) — understand the repository map, change routing, submodules, testing, and release responsibilities.
- [Development and packaging guide](en/development-guide.html) — configure builds, package the desktop application, and troubleshoot build output.
- [Release guide](en/release-guide.html) — build, test, upload and publish a release.
- [Writing user guides](en/writing-user-guides.html) — fill in the Kannada and English guide pages.
- [Quick build and testing](en/quick-build-testing.html) — select the smallest Windows validation command for a change.

## Release and automatic updates

Releases are made by hand for every operating system. Read the [Release guide](en/release-guide.html) before you upload any file to GitHub:

1. Set the version and build the packages on Windows and Ubuntu.
2. Test the packages and note their checksums.
3. Write the release notes.
4. Create a **draft** release, upload the files and check them.
5. Publish, wait for **Publish desktop update feed**, and test **About → Check for updates**.

The workflow makes only `appcast.json`, the file that announces the update. It runs when a release is published and on every push to `master`.

## Language policy

Developer documentation is maintained in English only. End-user documentation is available under the localized [user documentation portal](../user/index.html), including English and Kannada installation guides.

## Repository links

- [Nudi Kacheri Suite](https://github.com/kagapa-blr/Nudi-Kacheri-Suite)
- [License](../license.html)
- [Latest releases](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest)
