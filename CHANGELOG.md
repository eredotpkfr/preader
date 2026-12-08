# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.3] - 2026-12-08

### Changed

- Reorganized README features into grouped categories with descriptive sub-items
- Added progress bar integration section to README with tqdm and indicatif examples
- Moved badges above the heading in README and crate documentation
- Synced book introduction features with README
- Added final progress update calls to book progress bar examples

## [1.0.2] - 2026-12-06

### Changed

- Reordered badges in README and crate documentation: test, coverage, crates, pypi, docs, book, license
- Removed pre-commit, gitleaks, and unsafe-forbidden badges from README
- Added book badge to crate documentation

## [1.0.1] - 2026-12-06

### Fixed

- docs.rs build failure caused by `all-features = true` enabling the `python` feature, which requires PyO3 headers unavailable in the docs.rs environment. Replaced with `features = ["testing"]`

## [1.0.0] - 2026-12-06

Initial stable release

### Added

- Four iterator types: `bytes()`, `chunks()`, `lines()`, and `segments()` for reading files in different modes
- Resumable reads with `save()` and automatic state restoration
- Progress tracking with `percent()` method
- Autosave support with configurable byte thresholds
- State management through `StateRegistry` with `names()`, `load()`, `search()`, `delete()`, `resync()`, and more
- State verification using file size, path, modification time, and SHA-256 fingerprint
- Windowing support with `start`, `end`, `skip`, and `limit` parameters
- Cross-platform support for Linux, macOS, and Windows with portable state naming rules
- Python bindings via PyO3 with identical API semantics
- Comprehensive documentation with mdBook user guide and Sphinx Python API reference
- Property-based testing with proptest (Rust) and hypothesis (Python)
