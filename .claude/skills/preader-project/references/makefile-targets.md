# Makefile targets reference

If this reference contradicts the Makefile, the Makefile wins.

## Build

| Target | Description |
|--------|-------------|
| `cargo-build` | Build with `python` and `experimental-inspect` features |
| `cargo-check` | Check all features and all targets |
| `develop` | Build the Python extension with maturin (clears stale purelib first) |

## Test

| Target | Description |
|--------|-------------|
| `cargo-test` | Run Rust tests with `--features testing` |
| `cargo-nextest` | Run Rust tests with nextest and `--features testing` |
| `cargo-doc-test` | Run doctests with `--features testing` |
| `pytest` | Build extension, then run Python tests |
| `examples-python` | Run all Python examples (or one with `EXAMPLE=name`) |
| `examples-rust` | Run all Rust examples (or one with `EXAMPLE=name`) |

## Lint

| Target | Description |
|--------|-------------|
| `cargo-clippy` | Clippy with all targets, all features, `-D warnings` |
| `cargo-rustfmt` | Fix then format with nightly rustfmt |
| `cargo-rustfmt-check` | Check nightly rustfmt compliance |
| `cargo-fix` | Auto-fix Rust with all features |
| `cargo-deny` | License and advisory check |
| `cargo-machete` | Detect unused dependencies |
| `cargo-udeps` | Detect unused dependencies (nightly) |
| `ruff-check` | Python lint check |
| `ruff-check-fix` | Python lint check with auto-fix |
| `ruff-format` | Format Python |
| `ruff-format-check` | Check Python formatting |
| `mypy` | Python type check (strict) |
| `pre-commit` | Run all pre-commit hooks |

## Docs

| Target | Description |
|--------|-------------|
| `cargo-doc` | Build Rust docs with all features |
| `cargo-doc-rs` | Build as docs.rs would (nightly) |
| `docs-build` | Build both mdbook and Sphinx |
| `docs-clean` | Remove `docs/site` |
| `docs-mdbook-build` | Build the mdbook |
| `docs-mdbook-serve` | Serve mdbook with live reload |
| `docs-mdbook-test` | Test mdbook code blocks |
| `docs-sphinx-build` | Build Sphinx Python API docs |
| `docs-sphinx-linkcheck` | Check links in Sphinx docs |
| `docs-sphinx-serve` | Serve Sphinx docs with live reload |
| `docs-serve` | Build all docs and serve at port 8000 |
| `docs-install` | Install docs dependencies |

## Coverage

| Target | Description |
|--------|-------------|
| `coverage` | Generate HTML coverage report and open it |
| `coverage-codecov` | Generate Codecov JSON report |
| `coverage-lcov` | Generate LCOV report |

Coverage runs `cargo-test`, `cargo-doc-test` and `pytest` under `cargo llvm-cov` instrumentation,
then cleans and rebuilds the extension with `develop`.

## Stubs

| Target | Description |
|--------|-------------|
| `stubs` | Generate Python type stubs with maturin |
| `stubtest` | Verify stubs match the extension |
| `stubtest-allowlist` | Regenerate the stubtest allowlist |

## Package

| Target | Description |
|--------|-------------|
| `maturin-generate-ci` | Regenerate the GitHub Actions CI for maturin |
| `cargo-update` | Update Cargo dependencies |
| `uv-audit` | Audit Python dependencies |
| `uv-upgrade` | Upgrade Python lock file |

## Install

| Target | Description |
|--------|-------------|
| `install-cargo-tools` | Install all Cargo tools at once |
| `install-cargo-clippy` | Install clippy component |
| `install-cargo-deny` | Install cargo-deny |
| `install-cargo-doc-rs` | Install cargo-docs-rs |
| `install-cargo-llvm-cov` | Install cargo-llvm-cov |
| `install-cargo-machete` | Install cargo-machete |
| `install-cargo-mdbook` | Install mdbook |
| `install-cargo-nextest` | Install cargo-nextest |
| `install-cargo-udeps` | Install cargo-udeps |
| `install-nightly-toolchain` | Install Rust nightly |
| `install-pre-commit` | Install pre-commit via uv |
| `install-pre-commit-hooks` | Install pre-commit hooks and commit-msg hook |
| `install-uv-linux` | Install uv on Linux |
| `install-uv-mac` | Install uv on macOS |

## Other

| Target | Description |
|--------|-------------|
| `shell` | Build extension and open a Python shell |
| `rustup` | Update rustup and toolchains |
| `pre-commit-update-hooks` | Auto-update pre-commit hook versions |
