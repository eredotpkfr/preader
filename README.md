<p>
  <a href="https://github.com/eredotpkfr/preader/actions/workflows/tests.yml"><img alt="Test" src="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/tests.yml?branch=main&label=test&logo=Github&labelColor=059669&color=e6e6e6"></a>
  <a href="https://app.codecov.io/gh/eredotpkfr/preader"><img alt="Coverage" src="https://img.shields.io/codecov/c/gh/eredotpkfr/preader?branch=main&labelColor=059669&color=e6e6e6&logo=codecov&logoColor=white"></a>
  <a href="https://crates.io/crates/preader"><img alt="Crates.io" src="https://img.shields.io/crates/v/preader?labelColor=059669&color=e6e6e6&logoColor=white"></a>
  <a href="https://pypi.org/project/preader/"><img alt="PyPI" src="https://img.shields.io/pypi/v/preader?labelColor=059669&color=e6e6e6&logo=pypi&logoColor=white"></a>
  <a href="https://docs.rs/preader/latest/preader/"><img alt="Docs.rs" src="https://img.shields.io/docsrs/preader?labelColor=059669&color=e6e6e6&logo=Rust&logoColor=white"></a>
  <a href="https://erdoganyoksul.com/preader/"><img alt="Book" src="https://img.shields.io/github/actions/workflow/status/eredotpkfr/preader/docs.yml?branch=main&label=book&logo=Rust&labelColor=059669&color=e6e6e6&logoColor=white"></a>
  <a href="https://github.com/eredotpkfr/preader/blob/main/LICENSE"><img alt="License" src="https://img.shields.io/github/license/eredotpkfr/preader?labelColor=059669&color=e6e6e6"></a>
</p>

# preader

`preader` is a file reader that tracks read progress and manages read state. You can read a file in `chunks`, `lines`, `bytes`, or delimited `segments`, save your position at any point, and resume later from exactly where you left off, even after a restart

The library is available as a [Rust crate](https://crates.io/crates/preader) and as a [Python package](https://pypi.org/project/preader/) (via [PyO3](https://pyo3.rs/) bindings). Both APIs expose the same features with the same semantics

## Features

- 🛠️ **Flexible Reading**
  - Read files using `lines()`, `bytes()`, `chunks()`, or `segments()` depending on your use case 🚀
  - Control the read range with windowing parameters like `start`, `end`, `skip`, and `limit` 🎛️
- 💾 **State and Resume**
  - Persist your read position to disk using `save()`, then resume from the same state whenever you want
  - Automatically saves your state at a configurable byte interval so you don't lose progress on crashes ⚡
  - Manage saved states through the registry with `names()`, `load()`, `search()`, `delete()`, `resync()` and more
  - State verification using file size, path, modification time, and SHA-256 fingerprint to detect changes 🔒
- 🏁 **Progress Tracking**
  - Track how far you have read through the file with the `percent()` method
  - Integrates with [tqdm](https://github.com/tqdm/tqdm) 🐍 and [indicatif](https://github.com/console-rs/indicatif) 🦀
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
preader = "1"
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
> The item being processed when you call `save()` is not included in the saved position and will be delivered again on resume. See [Saving and Resuming](https://erdoganyoksul.com/preader/state/saving.html) for details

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

### Progress Bar Integration

#### Rust

```rust
use indicatif::{ProgressBar, ProgressStyle};
use preader::PReader;

let reader = PReader::default();
let mut lines = reader.lines("data.txt").build()?;
let bar = ProgressBar::new(100);

bar.set_style(
    ProgressStyle::with_template("{percent:>3}%|{bar:20}| {msg}")
        .unwrap()
        .progress_chars("█▉▊▋▌▍▎▏ "),
);

while let Some(line) = lines.next() {
    let _line = line?;
    let pct = lines.percent();

    bar.set_position(pct.round() as u64);
    bar.set_message(format!("{pct:.1}%"));
}

bar.set_position(lines.percent().round() as u64);
bar.abandon();
```

#### Python

```python
from tqdm import tqdm
from preader import PReader

reader = PReader()
lines = reader.lines("data.txt")

bar = tqdm(total=100, bar_format="{l_bar}{bar}| {n:.1f}%")

for line in lines:
    bar.update(lines.percent() - bar.n)

bar.update(lines.percent() - bar.n)
bar.close()
```

## Documentation

📚 The [Book](https://erdoganyoksul.com/preader/) covers every feature with examples in both languages

🦀 Rust API reference is on [docs.rs](https://docs.rs/preader)

🐍 Python API reference is available [here](https://erdoganyoksul.com/preader/api/python/)

## Contributing

📢 All contributors are welcome! Whether you're fixing bugs, adding new features, improving documentation, or sharing ideas, your contributions are highly valued and appreciated

To get started, please check out the [CONTRIBUTING.md](https://github.com/eredotpkfr/preader/blob/main/.github/CONTRIBUTING.md) file

## Donate

<a href="https://www.buymeacoffee.com/eredotpkfr" target="_blank"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" alt="Buy Me A Coffee" style="height: 50px" ></a>

## Contact

Blog - [erdoganyoksul.com](https://erdoganyoksul.com)<br>
Mail - <erdoganyoksul3@gmail.com>
