# FileAccess (Godot 4.8)

Inherits: `RefCounted`

Provides methods for file reading and writing operations.

## Properties

- `big_endian: bool`: If `true`, the file is read with big-endian `endianness`. If `false`, the file is read with little-endian endianness. If in doubt, leave this to `false` as most files are written with little-endian endianness.

## Methods

- `close() -> void`: Closes the currently opened file and prevents subsequent read/write operations. Use `flush` to persist the data to disk without closing the file.
- `create_temp(mode_flags: int, prefix: String = "", extension: String = "", keep: bool = false) -> FileAccess static` *(since 4.4)*: Creates a temporary file. This file will be freed when the returned `FileAccess` is freed.
- `eof_reached() -> bool const`: Returns `true` if the file cursor has already read past the end of the file.
- `file_exists(path: String) -> bool static`: Returns `true` if the file exists in the given path.
- `flush() -> void`: Writes the file's buffer to disk. Flushing is automatically performed when the file is closed. This means you don't need to call `flush` manually before closing a file. Still, calling `flush` can be used to ensure the data is safe even if the project crashes instead of being closed gracefully.
- `get_8() -> int const`: Returns the next 8 bits from the file as an integer. This advances the file cursor by 1 byte. See `store_8` for details on what values can be stored and retrieved this way.
- `get_16() -> int const`: Returns the next 16 bits from the file as an integer. This advances the file cursor by 2 bytes. See `store_16` for details on what values can be stored and retrieved this way.
- `get_32() -> int const`: Returns the next 32 bits from the file as an integer. This advances the file cursor by 4 bytes. See `store_32` for details on what values can be stored and retrieved this way.
- `get_64() -> int const`: Returns the next 64 bits from the file as an integer. This advances the file cursor by 8 bytes. See `store_64` for details on what values can be stored and retrieved this way.
- `get_access_time(file: String) -> int static` *(since 4.5)*: Returns the last time the `file` was accessed in Unix timestamp format, or `0` on error. This Unix timestamp can be converted to another format using the `Time` singleton.
- `get_as_text() -> String const`: Returns the whole file as a `String`. Text is interpreted as being UTF-8 encoded. This ignores the file cursor and does not affect it.
- `get_buffer(length: int) -> PackedByteArray const`: Returns next `length` bytes of the file as a `PackedByteArray`. This advances the file cursor by `length` bytes.
- `get_csv_line(delim: String = ",") -> PackedStringArray const`: Returns the next value of the file in CSV (Comma-Separated Values) format. You can pass a different delimiter `delim` to use other than the default `","` (comma). This delimiter must be one-character long, and cannot be a double quotation mark.
- `get_double() -> float const`: Returns the next 64 bits from the file as a floating-point number. This advances the file cursor by 8 bytes.
- `get_error() -> int const`: Returns the last error that happened when trying to perform operations. Compare with the `ERR_FILE_*` constants from `Error`.
- `get_extended_attribute(file: String, attribute_name: String) -> PackedByteArray static` *(since 4.6)*: Reads the file extended attribute with name `attribute_name` as a byte array.
- `get_extended_attribute_string(file: String, attribute_name: String) -> String static` *(since 4.6)*: Reads the file extended attribute with name `attribute_name` as a UTF-8 encoded string.
- `get_extended_attributes_list(file: String) -> PackedStringArray static` *(since 4.6)*: Returns a list of file extended attributes.
- `get_file_as_bytes(path: String) -> PackedByteArray static`: Returns the whole `path` file contents as a `PackedByteArray` without any decoding.
- `get_file_as_string(path: String) -> String static`: Returns the whole `path` file contents as a `String`. Text is interpreted as being UTF-8 encoded.
- `get_float() -> float const`: Returns the next 32 bits from the file as a floating-point number. This advances the file cursor by 4 bytes.
- `get_half() -> float const` *(since 4.4)*: Returns the next 16 bits from the file as a half-precision floating-point number. This advances the file cursor by 2 bytes.
- `get_hidden_attribute(file: String) -> bool static` *(since 4.2)*: Returns `true` if the `hidden` attribute is set on the file at the given path.
- `get_length() -> int const`: Returns the size of the file in bytes. For a pipe, returns the number of bytes available for reading from the pipe.
- `get_line() -> String const`: Returns the next line of the file as a `String`. The returned string doesn't include newline (`\n`) or carriage return (`\r`) characters, but does include any other leading or trailing whitespace. This advances the file cursor to after the newline character at the end of the line.
- `get_md5(path: String) -> String static`: Returns an MD5 String representing the file at the given path or an empty `String` on failure.
- `get_modified_time(file: String) -> int static`: Returns the last time the `file` was modified in Unix timestamp format, or `0` on error. This Unix timestamp can be converted to another format using the `Time` singleton.
- `get_open_error() -> int static`: Returns the result of the last `open` call in the current thread.
- `get_pascal_string() -> String`: Returns a `String` saved in Pascal format from the file, meaning that the length of the string is explicitly stored at the start. See `store_pascal_string`. This may include newline characters. The file cursor is advanced after the bytes read.
- `get_path() -> String const`: Returns the path as a `String` for the current open file.
- `get_path_absolute() -> String const`: Returns the absolute path as a `String` for the current open file.
- `get_position() -> int const`: Returns the file cursor's position in bytes from the beginning of the file. This is the file reading/writing cursor set by `seek` or `seek_end` and advanced by read/write operations.
- `get_read_only_attribute(file: String) -> bool static` *(since 4.2)*: Returns `true` if the `read only` attribute is set on the file at the given path.
- `get_real() -> float const`: Returns the next bits from the file as a floating-point number. This advances the file cursor by either 4 or 8 bytes, depending on the precision used by the Godot build that saved the file.
- `get_sha256(path: String) -> String static`: Returns an SHA-256 `String` representing the file at the given path or an empty `String` on failure.
- `get_size(file: String) -> int static` *(since 4.5)*: Returns the size of the file at the given path, in bytes, or `-1` on error.
- `get_unix_permissions(file: String) -> int static` *(since 4.2)*: Returns the UNIX permissions of the file at the given path.
- `get_var(allow_objects: bool = false) -> Variant const`: Returns the next `Variant` value from the file. If `allow_objects` is `true`, decoding objects is allowed. This advances the file cursor by the number of bytes read.
- `is_open() -> bool const`: Returns `true` if the file is currently opened.
- `open(path: String, flags: int) -> FileAccess static`: Creates a new `FileAccess` object and opens the file for writing or reading, depending on the flags.
- `open_compressed(path: String, mode_flags: int, compression_mode: int = 0) -> FileAccess static`: Creates a new `FileAccess` object and opens a compressed file for reading or writing.
- `open_encrypted(path: String, mode_flags: int, key: PackedByteArray, iv: PackedByteArray = PackedByteArray()) -> FileAccess static`: Creates a new `FileAccess` object and opens an encrypted file in write or read mode. You need to pass a binary key to encrypt/decrypt it.
- `open_encrypted_with_pass(path: String, mode_flags: int, pass: String) -> FileAccess static`: Creates a new `FileAccess` object and opens an encrypted file in write or read mode. You need to pass a password to encrypt/decrypt it.
- `remove_extended_attribute(file: String, attribute_name: String) -> int static` *(since 4.6)*: Removes file extended attribute with name `attribute_name`.
- `resize(length: int) -> int` *(since 4.3)*: Resizes the file to a specified length. The file must be open in a mode that permits writing. If the file is extended, NUL characters are appended. If the file is truncated, all data from the end file to the original length of the file is lost.
- `seek(position: int) -> void`: Sets the file cursor to the specified position in bytes, from the beginning of the file. This changes the value returned by `get_position`.
- `seek_end(position: int = 0) -> void`: Sets the file cursor to the specified position in bytes, from the end of the file. This changes the value returned by `get_position`.
- `set_extended_attribute(file: String, attribute_name: String, data: PackedByteArray) -> int static` *(since 4.6)*: Writes file extended attribute with name `attribute_name` as a byte array.
- `set_extended_attribute_string(file: String, attribute_name: String, data: String) -> int static` *(since 4.6)*: Writes file extended attribute with name `attribute_name` as a UTF-8 encoded string.
- `set_hidden_attribute(file: String, hidden: bool) -> int static` *(since 4.2)*: Sets file `hidden` attribute.
- `set_read_only_attribute(file: String, ro: bool) -> int static` *(since 4.2)*: Sets file `read only` attribute.
- `set_unix_permissions(file: String, permissions: int) -> int static` *(since 4.2)*: Sets file UNIX permissions.
- `store_8(value: int) -> bool`: Stores an integer as 8 bits in the file. This advances the file cursor by 1 byte. Returns `true` if the operation is successful.
- `store_16(value: int) -> bool`: Stores an integer as 16 bits in the file. This advances the file cursor by 2 bytes. Returns `true` if the operation is successful.
- `store_32(value: int) -> bool`: Stores an integer as 32 bits in the file. This advances the file cursor by 4 bytes. Returns `true` if the operation is successful.
- `store_64(value: int) -> bool`: Stores an integer as 64 bits in the file. This advances the file cursor by 8 bytes. Returns `true` if the operation is successful.
- `store_buffer(buffer: PackedByteArray) -> bool`: Stores the given array of bytes in the file. This advances the file cursor by the number of bytes written. Returns `true` if the operation is successful.
- `store_csv_line(values: PackedStringArray, delim: String = ",") -> bool`: Stores the given `PackedStringArray` in the file as a line formatted in the CSV (Comma-Separated Values) format. You can pass a different delimiter `delim` to use other than the default `","` (comma). This delimiter must be one-character long.
- `store_double(value: float) -> bool`: Stores a floating-point number as 64 bits in the file. This advances the file cursor by 8 bytes. Returns `true` if the operation is successful.
- `store_float(value: float) -> bool`: Stores a floating-point number as 32 bits in the file. This advances the file cursor by 4 bytes. Returns `true` if the operation is successful.
- `store_half(value: float) -> bool` *(since 4.4)*: Stores a half-precision floating-point number as 16 bits in the file. This advances the file cursor by 2 bytes. Returns `true` if the operation is successful.
- `store_line(line: String) -> bool`: Stores `line` in the file followed by a newline character (`\n`), encoding the text as UTF-8. This advances the file cursor by the length of the line, after the newline character. The amount of bytes written depends on the UTF-8 encoded bytes, which may be different from `String.length` which counts the number of UTF-32 codepoints. Returns `true` if the operation is successful.
- `store_pascal_string(string: String) -> bool`: Stores the given `String` as a line in the file in Pascal format (i.e. also store the length of the string). Text will be encoded as UTF-8. This advances the file cursor by the number of bytes written depending on the UTF-8 encoded bytes, which may be different from `String.length` which counts the number of UTF-32 codepoints. Returns `true` if the operation is successful.
- `store_real(value: float) -> bool`: Stores a floating-point number in the file. This advances the file cursor by either 4 or 8 bytes, depending on the precision used by the current Godot build.
- `store_string(string: String) -> bool`: Stores `string` in the file without a newline character (`\n`), encoding the text as UTF-8. This advances the file cursor by the length of the string in UTF-8 encoded bytes, which may be different from `String.length` which counts the number of UTF-32 codepoints. Returns `true` if the operation is successful.
- `store_var(value: Variant, full_objects: bool = false) -> bool`: Stores any Variant value in the file. If `full_objects` is `true`, encoding objects is allowed (and can potentially include code). This advances the file cursor by the number of bytes written. Returns `true` if the operation is successful.

## Constants

- `READ = 1 [ModeFlags]`: Opens the file for read operations. The file cursor is positioned at the beginning of the file.
- `WRITE = 2 [ModeFlags]`: Opens the file for write operations. If the file exists, it is truncated to zero length and its contents are cleared. Otherwise, it is created.
- `READ_WRITE = 3 [ModeFlags]`: Opens the file for read and write operations. Does not truncate the file. The file cursor is positioned at the beginning of the file.
- `WRITE_READ = 7 [ModeFlags]`: Opens the file for read and write operations. If the file exists, it is truncated to zero length and its contents are cleared. Otherwise, it is created. The file cursor is positioned at the beginning of the file.
- `COMPRESSION_FASTLZ = 0 [CompressionMode]`: Uses the `FastLZ` compression method.
- `COMPRESSION_DEFLATE = 1 [CompressionMode]`: Uses the `DEFLATE` compression method.
- `COMPRESSION_ZSTD = 2 [CompressionMode]`: Uses the `Zstandard` compression method.
- `COMPRESSION_GZIP = 3 [CompressionMode]`: Uses the `gzip` compression method.
- `COMPRESSION_BROTLI = 4 [CompressionMode]` *(since 4.1)*: Uses the `brotli` compression method (only decompression is supported).
- `UNIX_READ_OWNER = 256 [UnixPermissionFlags]` *(since 4.2)*: Read for owner bit.
- `UNIX_WRITE_OWNER = 128 [UnixPermissionFlags]` *(since 4.2)*: Write for owner bit.
- `UNIX_EXECUTE_OWNER = 64 [UnixPermissionFlags]` *(since 4.2)*: Execute for owner bit.
- `UNIX_READ_GROUP = 32 [UnixPermissionFlags]` *(since 4.2)*: Read for group bit.
- `UNIX_WRITE_GROUP = 16 [UnixPermissionFlags]` *(since 4.2)*: Write for group bit.
- `UNIX_EXECUTE_GROUP = 8 [UnixPermissionFlags]` *(since 4.2)*: Execute for group bit.
- `UNIX_READ_OTHER = 4 [UnixPermissionFlags]` *(since 4.2)*: Read for other bit.
- `UNIX_WRITE_OTHER = 2 [UnixPermissionFlags]` *(since 4.2)*: Write for other bit.
- `UNIX_EXECUTE_OTHER = 1 [UnixPermissionFlags]` *(since 4.2)*: Execute for other bit.
- `UNIX_SET_USER_ID = 2048 [UnixPermissionFlags]` *(since 4.2)*: Set user id on execution bit.
- `UNIX_SET_GROUP_ID = 1024 [UnixPermissionFlags]` *(since 4.2)*: Set group id on execution bit.
- `UNIX_RESTRICTED_DELETE = 512 [UnixPermissionFlags]` *(since 4.2)*: Restricted deletion (sticky) bit.
