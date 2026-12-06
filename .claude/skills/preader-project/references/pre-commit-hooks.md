# Pre-commit hooks reference

If this reference contradicts `.pre-commit-config.yaml`, the config wins.

## Third-party hooks

| Hook | What it checks |
|------|---------------|
| trailing-whitespace | Trailing whitespace |
| end-of-file-fixer | Files end with a newline |
| check-added-large-files | Large files not committed |
| check-shebang-scripts-are-executable | Shebang scripts are executable |
| check-case-conflict | Case-insensitive filename conflicts |
| check-executables-have-shebangs | Executables have shebangs |
| check-merge-conflict | Merge conflict markers |
| check-symlinks | Broken symlinks |
| check-toml | Valid TOML |
| check-xml | Valid XML |
| check-yaml | Valid YAML |
| check-json | Valid JSON |
| pretty-format-json | JSON formatted with 4-space indent |
| destroyed-symlinks | Symlinks replaced by files |
| detect-private-key | Private keys not committed |
| validate_manifest | Valid pre-commit manifest |
| cargo-deny | License and advisory check |
| commitlint | Conventional commit messages (commit-msg stage) |
| typos | Spelling check |
| codespell | Spelling check (excludes Cargo.lock) |
| markdownlint | Markdown lint (excludes CHANGELOG.md) |
| gitleaks | Secret detection |
| zizmor | GitHub Actions security |

## Local hooks

| Hook | Runs | Triggered by |
|------|------|-------------|
| cargo-rustfmt-check | `make cargo-rustfmt-check` | `.rs`, `.toml`, `Cargo.lock` |
| cargo-check | `make cargo-check` | `.rs`, `.toml`, `Cargo.lock` |
| cargo-clippy | `make cargo-clippy` | `.rs`, `.toml`, `Cargo.lock` |
| cargo-udeps | `make cargo-udeps` | `.rs`, `.toml`, `Cargo.lock` |
| ruff-check | `make ruff-check` | `.py`, `.pyi` |
| ruff-format-check | `make ruff-format-check` | `.py`, `.pyi` |
| mypy | `make mypy` | `.py`, `.pyi` |
| uv-audit | `make uv-audit` | `pyproject.toml`, `uv.lock` |
| cargo-test | `make cargo-test` | `.rs`, `.toml`, `Cargo.lock` |
| cargo-nextest | `make cargo-nextest` | `.rs`, `.toml`, `Cargo.lock` |
| stubtest | `make stubtest` | `.lock`, `.py`, `.pyi`, `.rs`, `.toml`, `stubtest-allowlist.txt` |
| docs-mdbook-test | `make docs-mdbook-test` | `book/` |
| docs-sphinx-build | `make docs-sphinx-build` | `docs/`, `src/python/`, `python/preader/preader.pyi` |
| pytest | `make pytest` | `.lock`, `.py`, `.rs`, `.toml` |
