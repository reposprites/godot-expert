# X509Certificate (Godot 4.8)

Inherits: `Resource`

An X509 certificate (e.g. for TLS).

## Methods

- `load(path: String) -> int`: Loads a certificate from `path` ("*.crt" file).
- `load_from_string(string: String) -> int` *(since 4.1)*: Loads a certificate from the given `string`.
- `save(path: String) -> int`: Saves a certificate to the given `path` (should be a "*.crt" file).
- `save_to_string() -> String` *(since 4.1)*: Returns a string representation of the certificate, or an empty string if the certificate is invalid.
