# ConfigFile (Godot 4.8)

Inherits: `RefCounted`

Helper class to handle INI-style files.

## Methods

- `clear() -> void`: Removes the entire contents of the config.
- `encode_to_text() -> String const`: Obtain the text version of this config file (the same text that would be written to a file).
- `erase_section(section: String) -> void`: Deletes the specified section along with all the key-value pairs inside. Raises an error if the section does not exist.
- `erase_section_key(section: String, key: String) -> void`: Deletes the specified key in a section. Raises an error if either the section or the key do not exist.
- `get_section_keys(section: String) -> PackedStringArray const`: Returns an array of all defined key identifiers in the specified section. Raises an error and returns an empty array if the section does not exist.
- `get_sections() -> PackedStringArray const`: Returns an array of all defined section identifiers.
- `get_value(section: String, key: String, default: Variant = null) -> Variant const`: Returns the current value for the specified section and key. If either the section or the key do not exist, the method returns the fallback `default` value. If `default` is not specified or set to `null`, an error is also raised.
- `has_section(section: String) -> bool const`: Returns `true` if the specified section exists.
- `has_section_key(section: String, key: String) -> bool const`: Returns `true` if the specified section-key pair exists.
- `load(path: String) -> int`: Loads the config file specified as a parameter. The file's contents are parsed and loaded in the `ConfigFile` object which the method was called on.
- `load_encrypted(path: String, key: PackedByteArray) -> int`: Loads the encrypted config file specified as a parameter, using the provided `key` to decrypt it. The file's contents are parsed and loaded in the `ConfigFile` object which the method was called on.
- `load_encrypted_pass(path: String, password: String) -> int`: Loads the encrypted config file specified as a parameter, using the provided `password` to decrypt it. The file's contents are parsed and loaded in the `ConfigFile` object which the method was called on.
- `parse(data: String) -> int`: Parses the passed string as the contents of a config file. The string is parsed and loaded in the ConfigFile object which the method was called on.
- `save(path: String) -> int`: Saves the contents of the `ConfigFile` object to the file specified as a parameter. The output file uses an INI-style structure.
- `save_encrypted(path: String, key: PackedByteArray) -> int`: Saves the contents of the `ConfigFile` object to the AES-256 encrypted file specified as a parameter, using the provided `key` to encrypt it. The output file uses an INI-style structure.
- `save_encrypted_pass(path: String, password: String) -> int`: Saves the contents of the `ConfigFile` object to the AES-256 encrypted file specified as a parameter, using the provided `password` to encrypt it. The output file uses an INI-style structure.
- `set_value(section: String, key: String, value: Variant) -> void`: Assigns a value to the specified key of the specified section. If either the section or the key do not exist, they are created. Passing a `null` value deletes the specified key if it exists, and deletes the section if it ends up empty once the key has been removed.
