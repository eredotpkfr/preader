# Contributing

Thank you for considering contributing to `preader`!

## Prerequisites

You will need the following tools installed:

- [Rust](https://www.rust-lang.org/tools/install)
- [uv](https://docs.astral.sh/uv/)
- [pre-commit](https://pre-commit.com/)

## Setup

Clone the repository and install the development dependencies

```bash
git clone https://github.com/eredotpkfr/preader.git && cd preader
make install-pre-commit-hooks
make develop
```

`make develop` builds the Python extension module via maturin and installs it into the virtual environment

## Running Tests

```bash
make cargo-test      # Rust unit and integration tests
make cargo-nextest   # Rust tests with nextest runner
make cargo-doc-test  # Rust doctests
make pytest          # Python tests
```

## Linting and Formatting

```bash
make pre-commit      # Run all linters and formatters
```

This runs `clippy`, `rustfmt`, `ruff`, `mypy`, `stubtest`, `typos`, `markdownlint`, `gitleaks` and more

## Building Documentation

```bash
make docs-build      # Build both mdBook and Sphinx docs
```

## Pull Requests

1. Fork the repository and create your branch from `main`
2. Write tests for any new functionality
3. Make sure `make pre-commit` passes before pushing
4. Open a pull request with a clear description of what changed and why

## Acknowledgements

We deeply appreciate every contributor's effort and time
