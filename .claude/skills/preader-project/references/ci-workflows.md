# CI workflows reference

If this reference contradicts the workflow files, the files win - read `.github/workflows/`.

## tests.yml

Triggers: push to main, pull requests to main.

**rust-cargo-test** - runs on ubuntu, windows, macos:

- `make cargo-test`
- `make cargo-nextest` (ci profile)
- `make cargo-doc-test`
- `make examples-rust`

**python-pytest** - runs on ubuntu, windows, macos x Python 3.12, 3.13, 3.14, 3.15:

- `uv sync --locked`
- `make pytest`
- `make examples-python`

## linters.yml

Triggers: pull requests to main only.

| Job | What it runs |
|-----|-------------|
| python-mypy | `make mypy` |
| python-ruff | `make ruff-check` + `make ruff-format-check` |
| python-stubtest | `make stubtest` |
| rust-cargo-doc-rs | `make cargo-doc-rs` (nightly, `-Dwarnings`) |
| rust-clippy | `make cargo-clippy` (nightly) |
| rust-rustfmt | `make cargo-rustfmt-check` (nightly) |
| typos | `crate-ci/typos` action |

## coverage.yml

Triggers: push to main, pull requests to main.

One job: `cargo-llvm-cov`. Runs `make coverage-codecov`, uploads to Codecov (skips Dependabot PRs).

## docs.yml

Triggers: push to main.

Builds mdbook + Sphinx Python API docs, deploys to GitHub Pages.

## security.yml

Triggers: push to main, pull requests to main.

| Job | Tool |
|-----|------|
| gitleaks | Secret scanning |
| zizmor | GitHub Actions security analysis |

## package-build.yml

Triggers: pull requests to main.

Builds wheels with maturin on multiple platforms (Linux x86_64/aarch64, macOS x86_64/aarch64,
Windows x86_64) and an sdist. Tests the sdist on each platform.

## python-package-publish.yml

Triggers: tags matching `v*.*.*`.

Downloads wheels from the build workflow, publishes to PyPI.

## rust-crate-publish.yml

Triggers: tags matching `v*.*.*`.

Publishes the Rust crate to crates.io.
