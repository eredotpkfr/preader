/// A file reader that tracks read percentage and manages read state
#[pyo3::pymodule]
mod preader {
    use pyo3::prelude::*;

    #[pymodule_export]
    use crate::{
        Config, FileMetadata, IteratorOptions, PReader, State, StateIterator, StateRegistry,
        Timestamps,
        python::{
            bases::iterator::IteratorBase,
            exceptions::{
                StateConflictError, StateCorruptError, StateError, StateMismatchError,
                StateOutdatedError,
            },
            iterators::{
                byte::ByteIterator, chunk::ChunkIterator, line::LineIterator,
                segment::SegmentIterator,
            },
        },
    };

    #[pymodule_init]
    fn init(m: &Bound<'_, PyModule>) -> PyResult<()> {
        m.add("DEFAULT_CHUNK_SIZE", crate::DEFAULT_CHUNK_SIZE)?;
        m.add("DEFAULT_DELIMITER", [crate::DEFAULT_DELIMITER])?;
        m.add("DEFAULT_CONFIG", crate::Config::default())?;
        m.add("DEFAULT_OPTIONS", crate::IteratorOptions::default())?;
        m.add("FINGERPRINT_SAMPLE_BYTES", crate::FINGERPRINT_SAMPLE_BYTES)?;
        Ok(())
    }
}
