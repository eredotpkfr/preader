# Lint rules and their resolutions

If this reference contradicts the code or configuration, the code wins.

## Python (ruff)

### D203 and D213 are ignored, not replaced by a convention

Setting `[tool.ruff.lint.pydocstyle] convention = "pep257"` removes the need for the `D203` and
`D213` ignores and leaves `ruff check` warning-free. It was rejected because it silently drops the
active rule count: the convention disables `D212`, `D214`, `D215`, `D404`, `D405`-`D411`, `D413`,
`D415` and `D417`. `D415` keeps docstrings ending in punctuation and `D417` demands documented
arguments, so trading rules for two ignore lines works against the whole point of `select = ["ALL"]`

### COM812 is a real conflict - do not re-enable it

`COM812` (missing-trailing-comma) is in the global `ignore`, and ruff prints an explicit warning if
it is not. The conflict is the magic trailing comma: a trailing comma instructs the formatter to keep
the construct expanded, one element per line, forever. Enabling `COM812` exploded signatures from
compact continuation form into one parameter per line. `[tool.ruff.format]` sets
`skip-magic-trailing-comma = true`, so ruff ignores hand-written trailing commas and decides layout
from line length alone, and `[tool.ruff.lint.isort]` sets `split-on-trailing-comma = false` to match.
Do not add trailing commas by hand - `ruff format` removes them from anything that fits and adds them
to anything it explodes

### PT011 - bare `pytest.raises(OSError)` needs `match=`

Use `match="os error"`. An OS error reaches Python through PyO3's `io::Error` conversion, which picks
the subclass from the `ErrorKind` and keeps Rust's message. Rust renders `(os error N)` on every
platform, so `"os error"` is the portable assertion that the failure came from the OS, not from a
preader check. The tempting fix of a narrower subclass fails because std does not normalise every kind
on Windows - `fingerprint_fails_when_the_path_is_a_directory` accepts `IsADirectory |
PermissionDenied` for the same reason

### PTH118 - no `os.path.join`

A nested state name is a logical `/`-separated string written literally (`"sub-1/sub-2/job-1"`).
Never build it from a `Path`: `state=` accepts `None`, a `State` or a `str`, a `Path` raises
`TypeError`, and `str(Path(...))` would use `\` on Windows, which the name rules reject

### Every `read_text` / `write_text` passes `encoding="utf-8"`

Without it Python uses the platform default, which is `cp1252` on Windows, while preader writes state
files as UTF-8 - so non-ASCII state names decoded as mojibake or failed outright on Windows CI only.
Reproduce locally with `LC_ALL=C LANG=C PYTHONUTF8=0 PYTHONCOERCECLOCALE=0`

### PT007 - `parametrize` values are lists

`[0, 2]`, never `(0, 2)`

### RUF043 - a `match=` holding regex metacharacters must be a raw string

This matches the `match=r"file path changed .*resync"` style used across the suite. A `match=`
without metacharacters stays a plain string (`match="os error"`)

### E501 never fires

The files are formatted at `line-length = 88` and no line exceeds it. Raising the limit would only
make `ruff format` rejoin lines

## Python (mypy)

### Tests are fully annotated, and that is deliberate

Every test parameter and return type is annotated. `mypy --strict` and ruff's `ANN` both run over
`tests/`. An unannotated test taking a fixture produces zero errors even with `check_untyped_defs`,
because an unannotated parameter is `Any` and pytest's injection is invisible to mypy. Annotated, the
same body reports both the missing attribute and the invalid keyword. Almost every test here operates
on a fixture-injected object, so without annotations the type checking would cover almost nothing.
`conftest.py` carries the fixture contracts, so annotate it first - the parameter types in the test
files are copied from it

## Rust (clippy)

### Method ordering lint stays off

Clippy's method ordering lint is alphabetic, which conflicts with the project's semantic ordering
standard. The lint is not enabled

### `#[cfg(unix)]` items and their imports need the same gate

The suite must compile on every platform. `#[cfg(unix)]` items and the imports only they use need the
same gate, or Windows fails with unused-import errors. Check with:

```bash
CARGO_TARGET_DIR=<scratch>/wintarget cargo clippy --tests --features testing \
    --target x86_64-pc-windows-msvc -- -D warnings
```
