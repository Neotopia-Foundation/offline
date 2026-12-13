# Changelog

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-13

### Added

- The agent offers optional instructions for backing up photos, documents, contacts, email and calendars when building or updating a library.
- The guide covers Google, Apple, Microsoft and Dropbox. It includes a separate offline check for each type of data.
- A local regression test checks that both downloaders leave files outside the library alone.

### Changed

- The agent leaves room for a private copy before choosing the library size. It still keeps 10% of the drive free.
- The owner exports and checks private data after closing the agent. Library checksums, reports and shared copies exclude the private backup.
- The interview offers general care guides and blank forms without requesting medical details.

## [0.1.1] - 2026-11-24

### Added

- The new `no-agent/` folder provides a ready manifest for Poland (51 files, about 15 GB), the downloader from section 12.1 and instructions in English and Polish. The guide itself is unchanged since 0.1.0.
- The Ubuntu test on 2026-11-24 downloaded 47 of 51 files with aria2c, including one over BitTorrent. All downloaded files passed their checksum checks. The four largest files received HTTP HEAD checks only.

## [0.1.0] - 2026-11-22

### Added

- The first public test release of `neotopia-offline.md` covers the EU-27, EEA and EFTA, the United Kingdom, the Western Balkans, Ukraine, Moldova, Turkey and the South Caucasus.
- The November 2026 reference build covers Poland and Bulgaria. Findings from reviews by Codex and Gemini were checked and applied on 2026-11-21.

[Unreleased]: https://github.com/Neotopia-Foundation/offline/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/Neotopia-Foundation/offline/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/Neotopia-Foundation/offline/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Neotopia-Foundation/offline/releases/tag/v0.1.0
