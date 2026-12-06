# Sandbox and conftest API reference

If this reference contradicts the code, the code wins - read `tests/rust/common/sandbox.rs`
and `tests/python/conftest.py`.

## Rust: `sandbox: Sandbox`

One fixture, owns the `TempDir`. Its methods build everything else.

### Readers

| Method | Config override |
|--------|----------------|
| `reader()` | default |
| `lenient()` | `verify_state: false` |
| `resuming()` | `auto_load_state: true` |
| `autosaving(threshold)` | `auto_save_state: true`, threshold bytes |
| `capped(capacity)` | `buffer_capacity` |
| `reader_with(Config { .. })` | custom config |
| `reader_in(name, Config { .. })` | custom config in a named subdirectory |

### Paths and config

| Method | Returns |
|--------|---------|
| `path()` | temp dir root |
| `state_dir()` | state directory path |
| `config()` | cloned Config |

### Files

| Method | Description |
|--------|-------------|
| `file(content)` | write content as the default test file |
| `line_file()` | default test file with `TEST_LINE` |
| `empty_file()` | empty file at `empty.bin` |
| `large_file()` | `TEST_LINE` repeated `TEST_LARGE_COPIES` times |
| `write(name, content)` | write content at a named path, creates parents |
| `dir_at(name)` | create a directory |
| `append(path, content)` | append to existing file |
| `overwrite(path, offset, content)` | write at a byte offset |
| `truncate(path, size)` | truncate file to size |

### States

| Method | Description |
|--------|-------------|
| `states()` | `StateRegistry` for the sandbox |
| `state(path)` | state under `TEST_STATE_NAME` |
| `named_state(path, name)` | state under a custom name |
| `save(name)` | save default file under name, creates file if needed |
| `saved(path, name)` | save and return the state file path |
| `checkpoint(path, name, items)` | read N items, save, return State |
| `recorded(content, read)` | write content, checkpoint read items |
| `persist(state)` | write a sealed State to disk manually |
| `payload(state)` | read and deserialize the saved state file as JSON Value |
| `write_state(name, payload)` | write raw bytes at a state's path |
| `tamper(name)` | set position to 999 in saved state |
| `patch(name, \|payload\| ..)` | edit saved state JSON through a closure |
| `block_states()` | write "not a directory" at the state dir path |

## Python: conftest.py

### Fixtures

| Fixture | Type | Description |
|---------|------|-------------|
| `config` | `Config` | default config with `state_dir` in `tmp_path` |
| `reader` | `PReader` | reader from `config` |
| `registry` | `StateRegistry` | `reader.states` |

### File helpers (in test files, not conftest)

Python tests create files directly with `Path.write_text(encoding="utf-8")` or
`Path.write_bytes()` using `tmp_path`. The `tmp_file` and `tmp_large_file` patterns
correspond to Sandbox's `line_file()` and `large_file()`
