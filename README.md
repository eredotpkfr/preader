# preader

<p>
  <a href="https://github.com/eredotpkfr/preader/actions/workflows/tests.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/tests.yml?branch=main&label=test&logo=Github&labelColor=059669&color=e6e6e6"><img alt="Test" src="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/tests.yml?branch=main&label=test&logo=Github&labelColor=42445a&color=e6e6e6"></picture></a>
  <a href="https://app.codecov.io/gh/eredotpkfr/preader"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/codecov/c/gh/eredotpkfr/preader?branch=main&labelColor=059669&color=e6e6e6&logo=codecov&logoColor=white"><img alt="Coverage" src="https://img.shields.io/codecov/c/gh/eredotpkfr/preader?branch=main&labelColor=42445a&color=e6e6e6&logo=codecov&logoColor=white"></picture></a>
  <a href="https://crates.io/crates/preader"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/crates/v/preader?logoColor=white&color=e6e6e6&labelColor=059669"><img alt="Crates.io" src="https://img.shields.io/crates/v/preader?labelColor=42445a&color=e6e6e6"></picture></a>
  <a href="https://docs.rs/preader/latest/preader/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/docsrs/preader?logoColor=white&color=e6e6e6&labelColor=059669&logo=Rust"><img alt="Docs.rs" src="https://img.shields.io/docsrs/preader?labelColor=42445a&color=e6e6e6&logo=Rust"></picture></a>
  <a href="https://pypi.org/project/preader/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/pypi/v/preader?logoColor=white&color=e6e6e6&labelColor=059669&logo=pypi"><img alt="PyPI" src="https://img.shields.io/pypi/v/preader?labelColor=42445a&color=e6e6e6&logo=pypi"></picture></a>
  <a href="https://github.com/eredotpkfr/preader/actions/workflows/docs.yml"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/docs.yml?branch=main&label=book&logo=Rust&labelColor=059669&color=e6e6e6"><img alt="Book" src="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/docs.yml?branch=main&label=book&logo=Rust&labelColor=42445a&color=e6e6e6"></picture></a>
  <a href="https://pre-commit.com/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white&color=e6e6e6&labelColor=059669"><img alt="Pre-commit" src="https://img.shields.io/badge/pre--commit-enabled-brightgreen?logo=pre-commit&logoColor=white&color=e6e6e6&labelColor=42445a"></picture></a>
  <a href="https://gitleaks.io/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/protected%20by-gitleaks-blue?color=e6e6e6&labelColor=059669"><img alt="Gitleaks" src="https://img.shields.io/badge/protected%20by-gitleaks-blue?color=e6e6e6&labelColor=42445a"></picture></a>
  <a href="https://github.com/rust-secure-code/safety-dance/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/badge/unsafe-forbidden-success.svg?color=e6e6e6&labelColor=059669"><img alt="Unsafe Forbidden" src="https://img.shields.io/badge/unsafe-forbidden-success.svg?color=e6e6e6&labelColor=42445a"></picture></a>
  <a href="https://github.com/eredotpkfr/preader/blob/main/LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="https://img.shields.io/github/license/eredotpkfr/preader?labelColor=059669&color=e6e6e6"><img alt="License" src="https://img.shields.io/github/license/eredotpkfr/preader?labelColor=42445a&color=e6e6e6"></picture></a>
</p>

`preader` is a file reader that tracks read progress and manages read state. You can read a file in `chunks`, `lines`, `bytes`, or delimited `segments`, save your position at any point, and resume later from exactly where you left off, even after a restart

The library is available as a [Rust crate](https://crates.io/crates/preader) and as a [Python package](https://pypi.org/project/preader/) (via [PyO3](https://pyo3.rs/) bindings). Both APIs expose the same features with the same semantics

## Features

- 🛠️ **Multiple Iterators:** Read files using `lines()`, `bytes()`, `chunks()`, or `segments()` depending on your use case
- ▶️ **Resumable Reads:** Persist your read position to disk using `save()`, then resume from the same state whenever you want
- 🏁 **Read Percentage:** Track how far you have read through the file with the `percent()` method
- 💾 **Autosave:** Automatically saves your state at a configurable byte interval so you don't lose progress if the program crashes
- 📁 **State Management:** Manage saved states through the registry with `names()`, `load()`, `search()`, `delete()`, `resync()` and more
- 🔒 **State Verification:** Checks file size, path, modification time, and fingerprint before resuming to detect changes
- 🎛️ **Windowing:** Control the read range with `start`, `end`, `skip`, and `limit` parameters
- 💻 **Cross Platform:** Works on Linux, macOS, and Windows with portable state naming rules

## Quickstart

### Install

#### Rust

🦀 Add `preader` to your project with Cargo

```bash
cargo add preader
```

Or add it manually to your `Cargo.toml`

```toml
[dependencies]
preader = "0.1"
```

#### Python

🐍 Install with pip

```bash
pip install preader
```

⚡ Or with [uv](https://docs.astral.sh/uv/)

```bash
uv add preader
```

### Usage

#### Rust

```rust
use preader::{Config, PReader};

fn main() -> preader::Result<()> {
    let config = Config {
        state_dir: "/tmp/states".into(),
        ..Config::default()
    };

    let reader = PReader::from(config);
    let mut lines = reader.lines("data.txt").state("job-1").build()?;

    // Read lines and track progress
    while let Some(line) = lines.next() {
        let line = line?;

        println!("{line}, {:.1}% done", lines.percent());
    }

    Ok(())
}
```

#### Python

```python
from preader import Config, PReader

config = Config(state_dir="/tmp/states")
reader = PReader(config=config)

# Read lines and track progress
for line in (lines := reader.lines("data.txt", state="job-1")):
    print(f"{line}, {lines.percent():.1f}% done")
```

### Resuming

Call `save()` at any point to persist the read position. The next iterator with the same state name picks up from there

#### Rust

```rust
// Save after processing two lines
let mut lines = reader.lines("data.txt").state("job-1").build()?;

lines.next().transpose()?;
lines.next().transpose()?;

lines.save()?;

// Resumes from where "job-1" left off
let mut lines = reader.lines("data.txt").state("job-1").build()?;

while let Some(line) = lines.next() {
    let line = line?;

    println!("resumed: {line}");
}
```

#### Python

```python
# Save after processing two lines
lines = reader.lines("data.txt", state="job-1")

next(lines)
next(lines)

lines.save()

# Resumes from where "job-1" left off
for line in reader.lines("data.txt", state="job-1"):
    print(f"resumed: {line}")
```

> [!NOTE]
> The item being processed when you call `save()` is not included in the saved position and will be delivered again on resume. See [Saving and Resuming](https://www.erdoganyoksul.com/preader/state/saving.html) for details

### Managing States

Every `PReader` has a state registry for listing, loading, and deleting saved states

#### Rust

```rust
let registry = reader.states();

// List all saved states
for name in registry.names()? {
    let name = name?;
    let state = registry.load(&name)?;

    println!("{name}: byte {}", state.position);
}

// Clean up when done
registry.delete("job-1")?;
```

#### Python

```python
registry = reader.states

# List all saved states
for name in registry.names():
    state = registry.load(name)

    print(f"{name}: byte {state.position}")

# Clean up when done
registry.delete("job-1")
```

## Documentation

📚 The [Book](https://www.erdoganyoksul.com/preader/) covers every feature with examples in both languages

🦀 Rust API reference is on [docs.rs](https://docs.rs/preader)

🐍 Python API reference is available [here](https://www.erdoganyoksul.com/preader/api/python/)

## Contributing

📢 All contributors are welcome! Whether you're fixing bugs, adding new features, improving documentation, or sharing ideas, your contributions are highly valued and appreciated

To get started, please check out the [CONTRIBUTING.md](https://github.com/eredotpkfr/preader/blob/main/.github/CONTRIBUTING.md) file

## Donate

<a href="https://www.buymeacoffee.com/eredotpkfr" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 50px" ></a>

## Contact

Blog - [erdoganyoksul.com](https://www.erdoganyoksul.com)<br>
Mail - <erdoganyoksul3@gmail.com>
