# CryptoKey (Godot 4.8)

Inherits: `Resource`

A cryptographic key (RSA or elliptic-curve).

## Methods

- `is_public_only() -> bool const`: Returns `true` if this CryptoKey only has the public part, and not the private one.
- `load(path: String, public_only: bool = false) -> int`: Loads a key from `path`. If `public_only` is `true`, only the public key will be loaded.
- `load_from_string(string_key: String, public_only: bool = false) -> int`: Loads a key from the given `string_key`. If `public_only` is `true`, only the public key will be loaded.
- `save(path: String, public_only: bool = false) -> int`: Saves a key to the given `path`. If `public_only` is `true`, only the public key will be saved.
- `save_to_string(public_only: bool = false) -> String`: Returns a string containing the key in PEM format. If `public_only` is `true`, only the public key will be included.
