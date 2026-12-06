# Lines

The line iterator reads a file as UTF-8 text, yielding one line at a time. In Rust it yields `Result<String>`; in Python it yields `str`

## Basic Usage

**Rust**

```rust,ignore
use preader::PReader;

let reader = PReader::default();
let lines = reader.lines("data.bin").build()?;

for line in lines {
    println!("{}", line?);
}
```

**Python**

```python
from preader import PReader

reader = PReader()

for line in reader.lines("data.bin"):
    print(line)
```

> Lines are split on `\n` only. A bare `\r` is not treated as a line separator. A `\r\n` sequence is treated as a single line ending

> Invalid UTF-8 bytes cause a `Utf8` error in Rust and a `ValueError` in Python. The iterator does not silently skip invalid data

## Options

| Option | Rust Builder Method | Python Keyword |
|:-------|:-------------------|:---------------|
| Keep line endings | `keepends(true)` | `keepends=True` |
| Skip empty lines | `skip_empty(true)` | `skip_empty=True` |
| Align start | `align(true)` | `align_start=True` |

## Keeping Line Endings

By default, line terminators are stripped from the yielded strings. Set `keepends` to preserve them

Given a file containing `"hello\nworld\n"`:

- Without `keepends`: yields `"hello"`, `"world"`
- With `keepends`: yields `"hello\n"`, `"world\n"`

**Rust**

```rust,ignore
let lines = reader.lines("data.bin").keepends(true).build()?;

for line in lines {
    let line = line?;
    // line includes the trailing \n or \r\n
    print!("{line}");
}
```

**Python**

```python
for line in reader.lines("data.bin", keepends=True):
    # line includes the trailing \n or \r\n
    print(line, end="")
```

## Skipping Empty Lines

When `skip_empty` is enabled, lines that are empty after stripping the terminator are not yielded

Given a file containing `"line-0\n\nline-2\n"`:

- Without `skip_empty`: yields `"line-0"`, `""`, `"line-2"`
- With `skip_empty`: yields `"line-0"`, `"line-2"`

**Rust**

```rust,ignore
let lines = reader.lines("data.bin")
    .skip_empty(true)
    .build()?
    .collect::<preader::Result<Vec<_>>>()?;

// ["line-0", "line-2"]
```

**Python**

```python
lines = list(reader.lines("data.bin", skip_empty=True))
# ["line-0", "line-2"]
```

> Empty lines still count toward the `skip` option but not toward `limit`. If you set `skip(1)` and `skip_empty(true)` on a file starting with a blank line, the blank line is counted as the skipped item even though it would not have been yielded

## Aligning the Start

When you set a `start` byte offset that lands in the middle of a line, `align` (Rust) / `align_start` (Python) skips the partial first line and begins reading at the next complete line

Given a file containing `"abcd\nefgh\n"` and `start` set to 2 (which lands on `c` inside `"abcd"`):

- Without `align`: yields `"cd"`, `"efgh"`
- With `align`: yields `"efgh"`

**Rust**

```rust,ignore
let lines = reader.lines("data.bin")
    .start(2)
    .align(true)
    .build()?;
```

**Python**

```python
from preader import IteratorOptions

options = IteratorOptions(start=2)
lines = reader.lines("data.bin", align_start=True, options=options)
```
