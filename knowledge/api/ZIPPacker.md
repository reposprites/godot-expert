# ZIPPacker (Godot 4.8)

Inherits: `RefCounted`

Allows the creation of ZIP files.

## Properties

- `compression_level: int = -1` *(since 4.5)*: The compression level used when `start_file` is called. Use `ZIPPacker.CompressionLevel` as a reference.

## Methods

- `add_directory(path: String, permissions: int = 493, modified_time: int = 0) -> int` *(since 4.7)*: Adds directory to the archive. If `modified_time` is set to `0`, current system time is used.
- `close() -> int`: Closes the underlying resources used by this instance.
- `close_file() -> int`: Stops writing to a file within the archive.
- `open(path: String, append: int = 0) -> int`: Opens a zip file for writing at the given path using the specified write mode.
- `start_file(path: String, permissions: int = 420, modified_time: int = 0) -> int`: Starts writing to a file within the archive. Only one file can be written at the same time. If `modified_time` is set to `0`, current system time is used.
- `write_file(data: PackedByteArray) -> int`: Write the given `data` to the file.

## Constants

- `APPEND_CREATE = 0 [ZipAppend]`: Create a new zip archive at the given path.
- `APPEND_CREATEAFTER = 1 [ZipAppend]`: Append a new zip archive to the end of the already existing file at the given path.
- `APPEND_ADDINZIP = 2 [ZipAppend]`: Add new files to the existing zip archive at the given path.
- `COMPRESSION_DEFAULT = -1 [CompressionLevel]` *(since 4.5)*: Start a file with the default Deflate compression level (`6`). This is a good compromise between speed and file size.
- `COMPRESSION_NONE = 0 [CompressionLevel]` *(since 4.5)*: Start a file with no compression. This is also known as the "Store" compression mode and is the fastest method of packing files inside a ZIP archive. Consider using this mode for files that are already compressed (such as JPEG, PNG, MP3, or Ogg Vorbis files).
- `COMPRESSION_FAST = 1 [CompressionLevel]` *(since 4.5)*: Start a file with the fastest Deflate compression level (`1`). This is fast to compress, but results in larger file sizes than `COMPRESSION_DEFAULT`. Decompression speed is generally unaffected by the chosen compression level.
- `COMPRESSION_BEST = 9 [CompressionLevel]` *(since 4.5)*: Start a file with the best Deflate compression level (`9`). This is slow to compress, but results in smaller file sizes than `COMPRESSION_DEFAULT`. Decompression speed is generally unaffected by the chosen compression level.
