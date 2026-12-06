# Management

The registry can delete individual states, clear all states, and resync a state after a file change

## Deleting a State

`delete` removes a single state file from disk

**Rust**

```rust,ignore
reader.states().delete("job-1")?;
```

**Python**

```python
reader.states.delete("job-1")
# or:
del reader.states["job-1"]
```

> `delete` raises `Error::NotFound` in Rust and `KeyError` in Python when the state does not exist

## Clearing All States

`clear` removes every state file in the `state_dir`

**Rust**

```rust,ignore
reader.states().clear()?;
```

**Python**

```python
reader.states.clear()
```

> `clear()` removes every state file in the `state_dir`. Use it with caution, there is no undo

## Resyncing a State

`resync` updates a saved state's file metadata to match the current file on disk. Use it after a file moves, grows, or is otherwise modified. The read position is clamped to the new file size so it never points past the end

**Rust**

```rust,ignore
reader.states().resync("job-1", &new_path)?;
```

**Python**

```python
reader.states.resync("job-1", new_path)
```

See [Resync](../state/resync.md) for the full catch-resync-retry pattern
