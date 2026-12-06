# Measured and rejected decisions (project)

If this reference contradicts the code, the code wins.

## `uv run` needs `--no-sync --no-cache`

`uv run` without flags syncs the lockfile and caches the result before running. With maturin in the
build chain, this re-runs the Rust build on every `uv run` invocation even when nothing changed.
`--no-sync` skips the sync and `--no-cache` avoids stale extension artifacts. The combination makes
`uv run` a lightweight wrapper that just activates the venv.

## `cargo-test` and `cargo-nextest` both exist

`cargo test` runs unit tests, integration tests and doctests in one pass. `cargo nextest` runs unit
and integration tests with per-test process isolation and better output, but cannot run doctests.
Both targets exist because the CI runs `cargo-nextest` for the per-test isolation and
`cargo-doc-test` for doctests separately. `cargo-test` exists for local use when you want everything
in one command.

## `__init__.py` stubs

Python package metadata lives in `python/preader/__init__.pyi` (the type stub). There is no
`python/preader/__init__.py` - the package is a native extension module built by maturin. Creating an
`__init__.py` was measured: it shadows the native module and breaks imports when the extension is not
built. The `python-source = "python"` setting in `[tool.maturin]` tells maturin where to find the
stub.

## Module name is `preader`, not `_preader`

The native module is named `preader` directly (not `_preader` with a re-export). This was a
deliberate choice: `_preader` with a Python wrapper would add a layer that serves no purpose since
the PyO3 bindings already present a Pythonic API. The `#[pymodule] mod preader` in
`src/python/module.rs` defines the module name.

## `experimental-inspect` feature

The `experimental-inspect` feature enables PyO3's `experimental-inspect` for generating type
information used by `maturin generate-stubs`. It is not part of the default or testing features - it
is only needed when regenerating stubs. The `cargo-build` make target enables it because maturin
develop needs it for the build.

## `testing` feature gates test-only public items

Items like `Window`, `SkipPlan`, `AutoSave`, `validate_name` and `utils::{file, hash, path, time}`
are public only under the `testing` feature. This keeps them out of the public API documentation on
docs.rs while making them available to the integration tests which are compiled as a separate crate.
The `testing` feature is not `default` - it must be explicitly enabled.

## Coverage uses Codecov format

CI coverage generates Codecov JSON format. LCOV was considered but `ensure!`/`?` error paths show as
covered in LCOV (the branch was measured, even if only the success path ran), making the coverage
number misleadingly high. Codecov's region-based format accurately reflects which code paths were
exercised.
