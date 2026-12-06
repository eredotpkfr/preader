---
name: preader-project
description: Use when navigating preader's architecture, running builds, understanding state behavior, or working with CI - covers module map, make targets, state resolution, and workflows
---

# preader project

Architecture, build system, state model and CI for preader. Read this before making structural
changes, debugging state behavior, or adding new make targets.

**If this skill contradicts the code, the code wins** - read the files and update this skill.

## Architecture

### Two layers

Rust core (`src/`) implements the logic. Python bindings (`src/python/`) wrap it via PyO3. The
binding layer adds no logic beyond conversion; a bug in behavior is in the core.

### Module map

```text
src/
  bases/         builder (shared builder), iterator (shared iterator)
  builders/      base, chunk, line, segment (per-iterator builder config)
  constants.rs   DEFAULT_* values, file extensions, name separator
  enums/
    autosave.rs  AutoSave (Never / EveryBytes)
    error/       core (Error), mismatch (Mismatch), name (NameError)
    skip.rs      SkipPlan (how skip/align translate to byte offsets)
    source.rs    StateSource (Auto / Named / Existing) + resolve()
  interfaces/    iterator (IteratorRead trait), segmented, skip
  iterators/     byte, chunk, line, segment, state (StateIterator)
  macros.rs      ensure! macro
  preader.rs     PReader (entry point)
  registry.rs    StateRegistry (state CRUD)
  serializers/   time (seconds/microseconds serde modules)
  types/
    config.rs    Config
    core.rs      type aliases (ByteIterator, LineBuilder, Result, etc.)
    file.rs      FileMetadata
    options.rs   IteratorOptions
    progress.rs  Progress (internal)
    state.rs     State
    time.rs      Timestamps
    window.rs    Window (testing-only)
  utils/         file, hash, path, time (re-exported under testing)
  validators.rs  validate_name (testing-only)

src/python/
  bases/         iterator (Python iterator base)
  enums/         error/core, source
  exceptions.rs  StateError hierarchy
  iterators/     byte, chunk, line, segment, state
  macros/        exception, iterator, repr
  module.rs      #[pymodule] definition and exports
  preader.rs     PReader pymethods
  registry.rs    StateRegistry pymethods
  types/         config, file, options, state, time
```

### Data flow

`PReader` -> `PReaderIteratorBuilder` (via `.bytes()`, `.chunks()`, `.lines()`, `.segments()`)
-> `.build()` resolves state, opens file -> `PReaderIterator` yields items -> `.save()` writes
`State` through `StateRegistry`

### Error hierarchy

**Rust `Error`**: `Io`, `Serde`, `Regex`, `Utf8`, `Name` (wraps `NameError`),
`Mismatch { name, kind }`, `Corrupt { name, error }`, `Alias { name }`, `NotFound(name)`,
`InvalidRange`, `InvalidMtime`

**`Mismatch`**: `Checksum`, `Unsealed`, `Stale`, `Path`, `Size`, `Mtime`, `Missing`,
`Identity`, `Name { saved }`

**`NameError`**: `Empty`, `Escapes`, `Invalid`

**Python exceptions:** `StateError` (base, also raised for `Alias`) -> `StateMismatchError`
(`Identity`, `Unsealed`) -> `StateOutdatedError` (`Path`, `Size`, `Mtime`, `Missing`);
`StateError` -> `StateCorruptError` (`Corrupt`, `Checksum`, `Name`);
`StateError` -> `StateConflictError` (`Stale`).
`Io` -> `OSError`, `NotFound` -> `KeyError`, `Name`/`InvalidRange`/`Utf8` -> `ValueError`

### Feature gates

| Feature | What it enables |
|---------|----------------|
| `testing` | Test-only public items (see `lib.rs` `#[cfg(feature = "testing")]` block) |
| `python` | PyO3 bindings (`src/python/`) |
| `extension-module` | Python extension module (implies `python`) |
| `experimental-inspect` | PyO3 type stubs generation (implies `python`) |

`default` is empty. `testing` is not part of `default` - tests enable it explicitly.
`[package.metadata.docs.rs]` in `Cargo.toml` configures the docs.rs build and must stay.

### Public API

`lib.rs` re-exports everything public. Read the `pub use` block there for the full list. The API
surface covers: entry point (`PReader`), configuration and state types, four iterator
type/builder pairs (byte, chunk, line, segment), error types, the `IteratorRead` trait, and
`DEFAULT_*` constants.

## Build and CI

### Core targets

| What | Command |
|------|---------|
| Rust tests | `make cargo-nextest` |
| Python tests | `make pytest` (builds extension first) |
| Rust lint | `make cargo-clippy` |
| Python lint | `make ruff-check` |
| Type check | `make mypy` |
| Doctests | `make cargo-doc-test` |
| Format | `make cargo-rustfmt` (nightly) |
| Build extension | `make develop` |
| All checks | `make pre-commit` |
| Coverage | `make coverage` (HTML), `make coverage-codecov` |
| Examples | `make examples-python` / `make examples-rust` |

Run a single example with `make examples-rust EXAMPLE=quickstart`.

For the full target list, see `references/makefile-targets.md`.

### After-change workflow

- **Rust change:** `make cargo-clippy cargo-nextest`
- **Python change:** `make pytest`
- **Doc change:** `make cargo-doc-test`
- **Both languages:** `make develop` first (builds the extension pytest needs)
- **Book change:** `make docs-mdbook-test`

### CI pipelines

Workflows in `.github/workflows/`:

| Workflow | Trigger | What |
|----------|---------|------|
| tests | push + PR | Rust tests (3 OS), Python tests (3 OS x 4 Python versions), examples |
| linters | PR only | mypy, ruff, stubtest, cargo-doc-rs, clippy, rustfmt, typos |
| coverage | push + PR | codecov upload |
| docs | push to main | mdbook + Sphinx -> GitHub Pages |
| security | push + PR | gitleaks, zizmor |
| package-build | PR only | maturin multi-platform wheel build |
| python-package-publish | tag `v*.*.*` | PyPI publish |
| rust-crate-publish | tag `v*.*.*` | crates.io publish |

For detailed workflow descriptions, see `references/ci-workflows.md`.

### Pre-commit

Over 20 hooks covering formatting, linting, security, testing and documentation. Key hooks:
commitlint (conventional commits required), typos + codespell (spelling), markdownlint, gitleaks
(secrets), cargo-deny (licenses), all test suites, stubtest, mdbook-test, sphinx-build.

For the full hook list, see `references/pre-commit-hooks.md`.

## State model

### Resolving `state=`

`StateSource::resolve()` in `src/enums/source.rs`. Every check goes through `State::verify()`
(which calls `resync_metadata` - checksum, open, identity - then size and mtime), and it runs only
when `verify_state` is on.

| Input | Loads a saved state | Checks |
|-------|--------------------|---------
| A `State` object | uses the object itself | path (`tracking`) -> `verify()` |
| A name (`str`) | always | parse + name -> path -> `verify()` |
| Omitted (auto) | only with `auto_load_state` | same as a name |

- A missing state file starts fresh at position 0
- Anything else wrong with a readable state file raises; it never falls back to fresh
- A `State` object never touches the disk: a newer saved state with the same name is ignored
- With no `state=` and `auto_load_state` off (default), the saved auto state is not read at all

An object's checksum must be current: a copy taken after `next()` without `save()` fails with
`Mismatch::Unsealed` when `verify_state` is on. Pass the state `save()` returns.

### Saving

`State` is plain data, the exact shape of the JSON file. The iterator owns a `StateRegistry` clone,
so `save()` writes into the reader's `state_dir`.

`save()` refreshes `updated_at` and the checksum; `next()` moves `position` but never touches
timestamps. In Python `it.state` is a copy; in Rust `it.state()` returns `&State`.

**Stale guard (`Mismatch::Stale`):** Once an iterator holds the saved state (loaded it or saved it),
`save()` re-reads the saved file and refuses to write if its checksum changed - someone else saved
in between. A fresh state or a deliberately passed older `State` is not synced, so it overwrites.

**Autosave skip:** When synced and the state is still sealed (no progress), autosave returns without
writing. This prevents a bare close from bumping `updated_at`.

A manual save does not move the autosave baseline. A failed manual save does not stop the iterator;
a failed autosave does.

### `percent()` counts finished items

`position * 100.0 / max(file.size, 1)`. An item counts once the next one is requested. Inside the
loop the last item shows below 100; the value reaches 100.0 when iteration ends. Same as tqdm.
This is deliberate: `percent()` always equals what a save right now would resume from.

### Auto-derived names

With no `state=`, the name is a SHA-256 hash of the canonicalized file path. Two symlinks to one
target share one state; hardlinks get distinct states; moving the file starts fresh with no error.

### Verification and resync

`State::verify()` checks in order: checksum -> exists (`Mismatch::Missing`) -> identity -> size ->
mtime. A file that grew, changed or moved is accepted with `StateRegistry::resync(name, path)`.
With `verify_state` on, resync requires the state file's own checksum to be valid and the new file's
fingerprint to match (identity check). Resync re-derives `FileMetadata`, keeps name and
`created_at`, clamps position to the new size, refreshes `updated_at` and the checksum, saves it and
returns it.

The fingerprint is the SHA-256 of the first `FINGERPRINT_SAMPLE_BYTES` bytes. A change past that
prefix is noticed only through size or mtime.

### FileMetadata is frozen after construction

`FileMetadata` is computed only in `State::new()` and `resync()`. Saving never re-reads the file.
The iterator's end is clamped to the recorded size, so data appended after construction is invisible
until a resync. `verify_state=False` suppresses the size-mismatch error without touching the clamp.

Lines and segments that reach the recorded size without their boundary are held back when the file
grew past it - the writer may still be writing that line. `position` never exceeds the recorded size.

### Resume mechanics

Two families:

- **byte and chunk** resolve the start with a numeric clamp - the resumed position wins over
  `start`/`skip` whenever it is larger
- **line and segment** use a three-way branch - `skip` and `align_start` are silently ignored on
  resume when the position is past `start`

### Autosave thresholds

Autosave is off unless `auto_save_state=True`, then `EveryBytes(auto_save_state_bytes)` (default
`DEFAULT_AUTO_SAVE_STATE_BYTES`). Finalize-time save (at EOF or on drop) always runs when any
progress is unsaved, whatever the threshold.

When resuming with a threshold active, the last-saved position is initialized by rounding down to a
multiple of the threshold.

### Path containment

Name containment (`scoped_join`) runs in `StateRegistry::path()`. A traversal-style name fails at
construction. The derived name also goes through `path()` (which runs the alias check), so a
symlink at the auto-named state file fails at construction even with `auto_load_state` off. A
`State` object skips that check - an unsafe name it carries only fails when `save()` runs.

### Error and registry quirks

- `all()` is all-or-nothing - one unparsable state file makes the whole call raise
- `clear()` never parses file contents, so it removes unparsable files without complaint
- `find()` returns `None` for any load error, not just a missing name
- A state's name is its only identity - reusing a name for a different file raises `Mismatch::Path`

## Verify

For build commands, see `references/makefile-targets.md`. For CI details, see
`references/ci-workflows.md`. For pre-commit hooks, see `references/pre-commit-hooks.md`. For
build decisions, see `references/decisions.md`.
