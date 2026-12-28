# HashingContext (Godot 4.8)

Inherits: `RefCounted`

Provides functionality for computing cryptographic hashes chunk by chunk.

## Methods

- `finish() -> PackedByteArray`: Closes the current context, and return the computed hash.
- `start(type: int) -> int`: Starts a new hash computation of the given `type` (e.g. `HASH_SHA256` to start computation of an SHA-256).
- `update(chunk: PackedByteArray) -> int`: Updates the computation with the given `chunk` of data.

## Constants

- `HASH_MD5 = 0 [HashType]`: Hashing algorithm: MD5.
- `HASH_SHA1 = 1 [HashType]`: Hashing algorithm: SHA-1.
- `HASH_SHA256 = 2 [HashType]`: Hashing algorithm: SHA-256.
