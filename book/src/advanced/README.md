# Advanced Topics

This chapter covers behaviors and features that go beyond basic reading and state management. You will find information about tracking read progress with a progress bar, understanding how iterators handle files that grow while being read, and using zero-copy reads in Rust for performance-critical code

- 📈 [Progress Tracking](progress.md): How `percent()` works and how to build a progress bar
- 📂 [Growing Files](growing-files.md): What happens when a file is appended to while you are reading it
- ⚡ [Zero-Copy Reads](zero-copy.md): The `IteratorRead` trait for allocation-free reads in Rust
