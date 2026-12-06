# Defaults

## Config Defaults

| Field | Default |
|:------|:--------|
| `buffer_capacity` | 65536 (64 KiB) |
| `state_dir` | Platform cache directory (see below) |
| `auto_save_state` | `false` |
| `auto_save_state_bytes` | 104857600 (100 MiB) |
| `auto_load_state` | `false` |
| `verify_state` | `true` |

## Platform State Directories

The default `state_dir` is `<cache_dir>/preader`, where `<cache_dir>` is:

| Platform | Path |
|:---------|:-----|
| Linux | `$XDG_CACHE_HOME/preader` or `~/.cache/preader` |
| macOS | `~/Library/Caches/preader` |
| Windows | `{FOLDERID_LocalAppData}/preader` |

## Iterator Options Defaults

| Field | Default |
|:------|:--------|
| `start` | `0` |
| `end` | `18446744073709551615` (`u64::MAX`) |
| `skip` | `0` |
| `limit` | `18446744073709551615` (`u64::MAX`) |

## Iterator Specific Defaults

| Option | Default |
|:-------|:--------|
| Chunk Size | 1024 bytes |
| Segment Delimiter | `b','` (comma, `0x2C`) |
| `keepends` | `false` |
| `skip_empty` | `false` |
| `align` / `align_start` | `false` |
| `drop_partial` | `false` |
| `keep` / `keep_delimiter` | `false` |

## Constants

| Constant | Value | Description | Rust | Python |
|:---------|:------|:------------|:----:|:------:|
| `DEFAULT_BUFFER_CAPACITY` | 65536 | Read buffer size in bytes | ✓ | ✗ |
| `DEFAULT_AUTO_SAVE_STATE_BYTES` | 104857600 | Autosave byte threshold | ✓ | ✗ |
| `DEFAULT_VERIFY_STATE` | `true` | Verify file metadata on resume | ✓ | ✗ |
| `DEFAULT_CHUNK_SIZE` | 1024 | Default chunk size | ✓ | ✓ |
| `DEFAULT_DELIMITER` | `b','` | Default segment delimiter | ✓ | ✓ |
| `FINGERPRINT_SAMPLE_BYTES` | 4096 | Bytes read for fingerprint | ✓ | ✓ |
| `STATE_DIR_NAME` | `"preader"` | Subdirectory under cache dir | ✓ | ✗ |
| `STATE_FILE_EXTENSION` | `"state.json"` | Extension for state files | ✓ | ✗ |
| `TMP_FILE_EXTENSION` | `"tmp"` | Temp file extension for atomic writes | ✓ | ✗ |

Python also exposes `DEFAULT_CONFIG` and `DEFAULT_OPTIONS` as pre-built instances with all defaults applied
