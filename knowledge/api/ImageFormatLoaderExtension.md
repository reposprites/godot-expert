# ImageFormatLoaderExtension (Godot 4.8)

Inherits: `ImageFormatLoader`

Base class for creating `ImageFormatLoader` extensions (adding support for extra image formats).

## Methods

- `_get_recognized_extensions() -> PackedStringArray virtual const`: Returns the list of file extensions for this image format. Files with the given extensions will be treated as image file and loaded using this class.
- `_load_image(image: Image, fileaccess: FileAccess, flags: int, scale: float) -> int virtual`: Loads the content of `fileaccess` into the provided `image`.
- `add_format_loader() -> void`: Add this format loader to the engine, allowing it to recognize the file extensions returned by `_get_recognized_extensions`.
- `remove_format_loader() -> void`: Remove this format loader from the engine.
