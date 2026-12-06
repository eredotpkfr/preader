# Segments

`SegmentIterator` splits a file on a single-byte delimiter. It works with raw bytes and does not require the file to be valid UTF-8

In Rust, each item is a `Result<Vec<u8>>`. In Python, each item is a `bytes` object. The default delimiter is `b','`

## Basic Usage

**Rust**

```rust,ignore
use preader::PReader;

let reader = PReader::default();
let segments: Vec<Vec<u8>> = reader.segments("data.bin")
    .delimiter(b',')
    .build()?
    .collect::<preader::Result<_>>()?;
```

**Python**

```python
from preader import PReader

reader = PReader()
segments = list(reader.segments("data.bin", delimiter=b","))
```

For the input `seg-0,,seg-2,` the iterator yields three segments: `seg-0`, `""`, and `seg-2`. A trailing delimiter does not produce an extra empty segment

> The delimiter must be a single byte. In Python, pass a one-byte `bytes` value such as `b","`. Multi-byte delimiters are not supported

## Options

| Option | Rust Builder Method | Python Keyword |
|:-------|:-------------------|:---------------|
| Delimiter | `delimiter(b',')` | `delimiter=b","` |
| Keep delimiter | `keep(true)` | `keep_delimiter=True` |
| Skip empty | `skip_empty(true)` | `skip_empty=True` |
| Align start | `align(true)` | `align_start=True` |

## Skipping Empty Segments

When `skip_empty` is enabled, zero-length segments are not yielded. For the same input `seg-0,,seg-2,`, the iterator yields only `seg-0` and `seg-2`

**Rust**

```rust,ignore
use preader::PReader;

let reader = PReader::default();
let segments: Vec<Vec<u8>> = reader.segments("data.bin")
    .delimiter(b',')
    .skip_empty(true)
    .build()?
    .collect::<preader::Result<_>>()?;
// ["seg-0", "seg-2"]
```

**Python**

```python
from preader import PReader

reader = PReader()
segments = list(reader.segments("data.bin", delimiter=b",", skip_empty=True))
# [b"seg-0", b"seg-2"]
```

## Keeping the Delimiter

When `keep` (Rust) or `keep_delimiter` (Python) is enabled, the delimiter byte is appended to each yielded segment. For the input `seg-0,,seg-2,`, the iterator yields `seg-0,`, `,`, and `seg-2,`

**Rust**

```rust,ignore
let segments: Vec<Vec<u8>> = reader.segments("data.bin")
    .delimiter(b',')
    .keep(true)
    .build()?
    .collect::<preader::Result<_>>()?;
// ["seg-0,", ",", "seg-2,"]
```

**Python**

```python
segments = list(reader.segments("data.bin", delimiter=b",", keep_delimiter=True))
# [b"seg-0,", b",", b"seg-2,"]
```

## Alignment

When `align` (Rust) or `align_start` (Python) is enabled and `start` falls in the middle of a segment, the partial first segment is skipped and reading begins at the next complete segment. See [Alignment](../windowing/alignment.md) for details
