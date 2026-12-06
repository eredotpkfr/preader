# State Registry

The state registry is the interface for managing saved states on disk. You access it through `reader.states()` in Rust or `reader.states` in Python

The registry operates on the `state_dir` configured in `Config`. Every method that accepts a name validates it against the [state name rules](../errors/names.md) before touching the file system

The pages below cover the registry API from basic lookups to bulk operations

- 📖 [Basics](basics.md): Load, find, check existence, list, and count saved states
- 🔍 [Search](search.md): Filter states by regex pattern, auto-generated names, and file paths
- 📁 [Management](management.md): Delete, clear, and resync states
