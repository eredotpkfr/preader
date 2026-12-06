# preader

Rust core + PyO3 Python bindings. Reads files as bytes, chunks, UTF-8 lines or
delimiter-separated segments, saves progress as state, resumes where it stopped.

## Commands

- `make cargo-nextest` - Rust tests
- `make pytest` - Python tests (builds extension first)
- `make cargo-clippy` - Rust lint
- `make ruff-check` - Python lint
- `make cargo-doc-test` - Doctests
- `make develop` - Build Python extension
- `make examples-python` / `make examples-rust` - Run examples
- `make pre-commit` - All checks

Run Python with `uv run --no-sync --no-cache`.

## Skills

| Need                                     | Skill                 |
|------------------------------------------|-----------------------|
| Writing or reviewing code, tests, docs   | `preader-conventions` |
| Architecture, builds, state behavior, CI | `preader-project`     |
