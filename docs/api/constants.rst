Constants
=========

.. py:data:: preader.DEFAULT_CHUNK_SIZE
   :type: int
   :value: 1024

   Default chunk size in bytes for :class:`~preader.ChunkIterator`.

.. py:data:: preader.DEFAULT_DELIMITER
   :type: bytes
   :value: b','

   Default segment delimiter for :class:`~preader.SegmentIterator`.

.. py:data:: preader.DEFAULT_CONFIG
   :type: Config

   A :class:`~preader.Config` instance with all defaults applied.

.. py:data:: preader.DEFAULT_OPTIONS
   :type: IteratorOptions

   An :class:`~preader.IteratorOptions` instance with all defaults applied.

.. py:data:: preader.FINGERPRINT_SAMPLE_BYTES
   :type: int
   :value: 4096

   Number of bytes read from the start of a file to compute its fingerprint.
