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
- [Writing user guides](en/writing-user-guides.html) — fill in the Kannada and English guide pages.
- [Quick build and testing](en/quick-build-testing.html) — select the smallest Windows validation command for a change.

## Release and automatic updates

The [Developer guide](en/developer-guide.html#windows-release-and-automatic-updates) documents the complete Windows release sequence:

1. Update the version and build the application.
2. Package the installer and ZIP archive.
3. Upload the assets to the matching GitHub Release.
4. Publish the release and wait for **Publish desktop update feed**.
5. Verify `appcast.json` before testing **About → Check for updates**.

The update feed workflow runs automatically for published releases and for pushes to `master`. It calculates package hashes, uploads `appcast.json`, and verifies the published feed.

## Language policy

Developer documentation is maintained in English only. End-user documentation is available under the localized [user documentation portal](../user/index.html), including English and Kannada installation guides.

## Repository links

- [Nudi Kacheri Suite](https://github.com/kagapa-blr/Nudi-Kacheri-Suite)
- [License](../license.html)
- [Latest releases](https://github.com/kagapa-blr/Nudi-Kacheri-Suite/releases/latest)
