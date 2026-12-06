---
name: preader-conventions
description: Use when writing or reviewing code, tests, docs, or examples in preader - covers Rust/Python idiom, test structure, naming, rustdoc/docstring shape, and lint rules
---

# preader conventions

Rules for writing code, tests and documentation in preader. `src/preader.rs` and
`tests/rust/preader_test.rs` are the reference files for doc and test style respectively - copy
their shape.

**If this skill contradicts the code, the code wins** - read the files and update this skill.

## Code conventions

### Error handling

The `ensure!` macro in `src/macros.rs` is the standard for early-return guards. It returns
`Err($error.into())` when a condition is false:

```rust
ensure!(self.start <= self.end, Error::InvalidRange);
```

`.map_err()` is used only to add context to an error - wrapping it with a state name or converting
its type. The crate provides closures for this: `Error::corrupt(name)`, `Error::not_found(name)`,
`Error::unsealed`. Do not use `.map_err()` to transform an error that already carries enough
information.

`.clone()` appears only where ownership transfer demands it. The core `src/` has a small number of
structural clones (Config, State, StateRegistry). Never add a `.clone()` to satisfy the borrow
checker when restructuring the code would avoid it.

### Types

`u64` measures file quantities (position, size, threshold). `usize` measures single-read quantities
(buffer capacity, chunk size). The boundary between them is in `State::advance()`, which takes `u64`.
Do not widen `usize` fields to `u64` or narrow `u64` to `usize` without understanding where the
cast happens.

### Module structure

`mod.rs` files hold only `mod` declarations - no `use`, no `pub use` re-exports, no logic. The one
exception is `utils/mod.rs`, which has doc comments on `pub mod` lines because those modules are
re-exported publicly under the `testing` feature.

Re-exports live exclusively in `src/lib.rs`. Import from the defining module everywhere else:
`crate::types::config::Config`, not a re-export alias.

### Crate-level attributes

`#![forbid(unsafe_code)]` - no unsafe anywhere in core or tests. `#[must_use]` on builder types.
`#[non_exhaustive]` on all error enums. Error enums use `thiserror::Error` derive;
`#[error(transparent)]` for wrapper variants like `Io` and `Serde`.

### Idiomatic preferences

`dunce::canonicalize` over `std::fs::canonicalize` (strips Windows `\\?\` prefix).
`File::create_new` over `File::create` for tmp files in atomic writes. `is_ok_and()`/`is_none_or()`
over match for boolean checks. `let ... else` for early returns.

### Method ordering

Methods within an `impl` block follow a single semantic standard: constructor/factory, then
accessors, then public API, then `pub(crate)`, then private. Clippy's alphabetic ordering lint is
not enabled and must not be enabled - it conflicts with the semantic order.

### PyO3 binding layer

Three macros drive `src/python/`: `pyiterator!` (shared iterator class with state/percent/save),
`pyexception!` (exception subclass with message+name constructor), `pyrepr!` (repr via getattr).
Core structs are dual-decorated with `#[cfg_attr(feature = "python", pyo3::pyclass(...))]` inline -
no separate Python wrapper types. Rust uses chained builder (`.state().build()`), Python uses
keyword args.

### Python specifics

`Config()` defaults in Python come from the PyO3 `#[pyo3(signature)]` attribute, not from Rust's
`Default` impl. When designing mutations or tests, derive the correct default from the Python
constructor signature.

Every `read_text()` and `write_text()` call in Python passes `encoding="utf-8"`. Without it, Python
uses the platform default (`cp1252` on Windows), while preader writes state files as UTF-8.

### Pre-commit quirks

The `typos` pre-commit hook rewrites `café` escape sequences to `calf`. Write literal `café`
instead of escape sequences when the word appears in code or test data.

### File naming in examples and doctests

UTF-8 text operations (`lines()`) use `data.txt`. Binary operations (`bytes()`, `chunks()`,
`segments()`) use `data.bin`. Delimiter examples with CSV-like data use `data.csv`. Tests use a
shared `data.bin` constant across all iterator types - that stays as-is.

## Test conventions

### Core rules

1. Check for an existing test covering the same case before writing a new one
2. Test file location mirrors `src/` structure
3. Explicit fixture composition, not implicit heuristics
4. No leftover artifacts after test - tempdir fixtures handle cleanup
5. Idiomatic, clean code in both languages
6. Consistent patterns with existing tests in the same file
7. Short, clear, descriptive test names
8. parametrize/rstest for homogeneous data points; separate tests for distinct claims
9. Each test must prove what it tests - mutation verification
10. Lint clean: `make cargo-clippy` and `make ruff-check` pass

### Test structure

**Python** (`tests/python/`):

- Mirrors `src/` with `conftest.py` fixtures (`config`, `reader`, `registry`)
- `common/` holds constants and matrix test infrastructure
- `cases/` holds shared case tables - Python's counterpart to Rust's `templates/`

**Rust** (`tests/rust/`):

- Mirrors `src/` with `common/` holding shared infrastructure
- `common/` split by kind: fixtures, constants, macros, matrix infrastructure, templates, etc
- One fixture: `sandbox: Sandbox` (owns the TempDir). Add methods there rather than repeating
  multi-step setup. See `references/sandbox-api.md` for the full method inventory.

### Naming

**Python:** `test_` prefix on every test function. `raises_when_` for functions that test exceptions.

**Rust:** No `test_` prefix - the module path supplies the subject. `fails_when_` for functions that
test `Err` returns. Prefix with a method name only when one file covers several entry points.

Case names are noun phrases (`inside_the_file`, `maximum_skip`), not verb phrases. Sibling cases
within one test frame themselves the same way - all by input or all by outcome, not a mix. One value
gets one id everywhere.

### Body format

Arrange-act-assert. Asserts are grouped by macro in a fixed order, one blank line between groups and
none inside:

`assert!` - `assert_eq!` - `assert_ne!` - `assert_matches!` - `assert_err_eq!` - `assert_err_is!`

The order gives way when it would change behavior: if an assert reads from the iterator or an action
sits between two asserts, they stay in execution order.

`assert_eq!` is `pretty_assertions` (via `#[macro_use] extern crate` in `main.rs`).
`roundtrip_test.rs` shadows it with `use std::assert_eq;` because its operands are whole seeded
files. Write `assert_matches!` (`use std::assert_matches;`), never `assert!(matches!(..))` - except
`prop_assert!(matches!(..))` inside a proptest body.

### Parametrizing

**Python:** Use `@pytest.mark.parametrize` when cases are homogeneous data points through one
assertion. Keep tests separate when each states a distinct claim about the API.

**Rust:** Use `#[case::descriptive_name(..)]` - never a bare `#[case(..)]`. Use `#[rstest]`
uniformly, even for tests that inject nothing. Parametrize homogeneous data points; keep distinct
claims as separate tests.

Inside a `#[template]`, name items by full path:
`crate::common::constants::TEST_LINE.repeat(crate::common::constants::TEST_TRACKED_COPIES)`.
rstest_reuse expands `#[case]` rows in the applying file, so a `use` in the template file is
reported as unused.

### Fixtures

**Python:** `conftest.py` fixtures are `config`, `reader`, `registry`. File helpers use
`tmp_path` directly.

**Rust:** `sandbox: Sandbox` is the single fixture (plus `seed` for seeded roundtrip and matrix
tests). Its methods build everything else. File-local fixtures stay in their file; move one to
`common/` only when a second file needs it. Reach for the default reader first - before switching to
`lenient()` or `reader_with`, check whether the test actually depends on the non-default value.

### Iterator shared behaviors

The Rust counterpart of `bases/test_iterator.py` is `bases/iterator_test.rs`. A shared behavior is
one test with an iterator axis, never four copies or a loop:

```rust
#[rstest]
fn threshold_saves_during_iteration(
    sandbox: Sandbox,
    #[values(Bytes, Chunks, Lines, Segments)] iterator: IteratorKind,
) { .. }
```

`common/iterators.rs` holds the axis: `IteratorKind` with `open()`, `read()`, `AnyIterator`, `Plan`.
Content is `shared_content()`. When a value encodes the item width (positions, threshold rounding),
it is a literal per iterator in a `match`, placed just before the asserts. If one iterator diverges
from the other three, treat it as a finding first.

### Probing and lookup tests

A lookup that must answer "no" needs a state that would answer "yes". Plant a parseable payload under
the probed name and probe through a reader with verification off. An alias test rewrites the file
behind the alias the same way.

### Drop tests

A `drop(iterator)` only matters with autosave on. With the default reader, `lenient()` or
`resuming()`, a `drop` changes nothing; write it only when the test is about what the drop saves.

### Property test infrastructure

Property tests use `#[timeout(TEST_TIMEOUT)]`. Rust seeds via `PREADER_TEST_SEED` env var through
`common::property::check(seed, strategy, closure)`. Python seeds via `randomly_seed` + hypothesis
profile "preader" (registered in `conftest.py`).

### Platform

`#[cfg(unix)]` only on truly unix-only cases. Do not gate an entire test when only some cases are
unix-only - split into a portable test and a `#[cfg(unix)]` one. Session-scoped `requires_*`
fixtures (`requires_symlinks`, `requires_enforced_permissions`, etc.) skip tests on platforms that
lack the capability. `Blocked` guard wraps Rust unix permission tests with `Drop`-based restore.
Cross-compile check:

```bash
CARGO_TARGET_DIR=<scratch>/wintarget cargo clippy --tests --features testing \
    --target x86_64-pc-windows-msvc -- -D warnings
```

### Test order

The fixed head: `attributes`, `defaults`, `fields`, `compares_by_value`, `repr`, `debug`, `display`.
Then by body size (AST nodes in Python, token count in Rust). Shared names in the four
`iterators/*_test.rs` files rank by their largest size, so the shared tests sit in the same relative
order in all four files.

### Python test specifics

- `Path` equality: use `.as_os_str()` when proving canonicalization, because `Path::eq` ignores
  interior `.` components
- `match=` values: `match="os error"` for OS errors, raw strings for regex metacharacters
- `parametrize` values are lists: `[0, 2]`, never `(0, 2)`
- State names are literal strings, never built from `Path`

### Rust test specifics

- `#[rstest]` everywhere, never `#[test]` - even for tests that inject nothing
- `assert_eq!` is `pretty_assertions`
- `assert_err_eq!` instead of `assert_eq!(x.unwrap_err().to_string(), ..)`
- `TempDir::new()` appears exactly once, in `Sandbox`

## Doc conventions

`src/preader.rs` is the reference file for doc style. Copy its shape.

### Wording

The summary is one sentence in the third person present ("Returns ...", "Creates ...", "Loads ...")
and fits on one line. Never "This function ..." and never a link to the item itself. After a blank
line, at most one to three short sentences of context.

The last sentence of every paragraph has no trailing period; earlier sentences in the same paragraph
keep theirs. This covers summaries, context, `# Errors` paragraphs, field and variant one-liners,
and the `src/python/` docstrings.

No list bullets (`-` or `*`), no em dashes and no en dashes - use hyphens. No hardcoded counts in
book or doc text - use "several", "the following" etc. No `##` headings in index pages
(`README.md` files) - Introduction is the only exception. Every identifier is in backticks. Every
mention of a crate item is an intra-doc link.

Fields, enum variants, constants and type aliases get one line and no example. `//!` appears only in
`src/lib.rs` (the crate doc). Module files carry no `//!`.

### Sections

Order: summary, context, `# Errors`, `# Panics`, `# Examples` (always plural, always last).

`# Errors` on every function that returns `Result`, one sentence per cause, each variant linked.
`# Panics` only where a public path can really panic.

### Doctests

An example, not a test: real usage and one small `assert_eq!` or `assert!`. Visible `use` lines,
`?` for errors, and one hidden line at the end: `# Ok::<(), preader::Error>(())`. No `unwrap`, no
explicit `fn main`.

Anything that saves, lists, deletes or resyncs points the state directory at a temp dir:

```rust
let dir = tempfile::tempdir()?;
let config = Config {
    state_dir: dir.path().join("states"),
    ..Config::default()
};
let reader = PReader::from(config);
```

`Config` is always bound to `let config` first, never written inline. The `let config` + `let reader`
pair and every file write have a blank line before and after them.

Collect into a variable before asserting. Keep lines short: nightly rustfmt silently skips a block
with a line it cannot fit. Run every example instead of reasoning about offsets.

No `no_run`, `ignore` or `should_panic` without a written reason.

### Links and features

Docs of public items never link to `testing`-only items or private ones. Docs of internal items may
link anywhere. No links to other crates' items - `--no-deps` renders them broken.

### PyO3 shared docs

`PReader`, `StateRegistry`, `StateIterator`, `Config`, `State`, `FileMetadata`, `IteratorOptions`
and `Timestamps` are also Python classes: their struct docs become Python `__doc__` verbatim. Keep
those struct docs short prose with links and no code blocks; put examples on their Rust methods.
`src/python/` docstrings are plain prose with no intra-doc links and no Rust code.

### Doc checks

```bash
cargo test --doc --features testing
RUSTDOCFLAGS=-Dwarnings cargo doc --no-deps
RUSTDOCFLAGS=-Dwarnings cargo doc --no-deps --features testing
RUSTDOCFLAGS=-Dwarnings cargo doc --no-deps --document-private-items
cargo +nightly fmt --all -- --check
```

### Examples

`examples/python` and `examples/rust` must mirror in structure, data and output. A change in one
side must be applied to the other. Run `make examples-python` and `make examples-rust` to verify.

## Verify

Run `make pytest` for the Python suite, `make cargo-nextest` for the Rust one, and `make
cargo-doc-test` for doctests. `make pytest` rebuilds the extension first. For detailed lint rules,
see `references/lint-rules.md`. For the Sandbox method inventory, see `references/sandbox-api.md`.
For decisions behind these conventions, see `references/decisions.md`.
