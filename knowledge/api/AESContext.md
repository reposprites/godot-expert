# AESContext (Godot 4.8)

Inherits: `RefCounted`

Provides access to AES encryption/decryption of raw data.

## Methods

- `finish() -> void`: Close this AES context so it can be started again. See `start`.
- `get_iv_state() -> PackedByteArray` **deprecated** Extracting the IV state is no longer supported: Returns an empty `PackedByteArray`.
- `start(mode: int, key: PackedByteArray, iv: PackedByteArray = PackedByteArray()) -> int`: Start the AES context in the given `mode`. A `key` of either 16 or 32 bytes must always be provided, while an `iv` (initialization vector) of exactly 16 bytes, is only needed when `mode` is either `MODE_CBC_ENCRYPT` or `MODE_CBC_DECRYPT`.
- `update(src: PackedByteArray) -> PackedByteArray`: Run the desired operation for this AES context. Will return a `PackedByteArray` containing the result of encrypting (or decrypting) the given `src`. See `start` for mode of operation.

## Constants

- `MODE_ECB_ENCRYPT = 0 [Mode]`: AES electronic codebook encryption mode.
- `MODE_ECB_DECRYPT = 1 [Mode]`: AES electronic codebook decryption mode.
- `MODE_CBC_ENCRYPT = 2 [Mode]`: AES cipher block chaining encryption mode.
- `MODE_CBC_DECRYPT = 3 [Mode]`: AES cipher block chaining decryption mode.
- `MODE_MAX = 4 [Mode]`: Maximum value for the mode enum.
