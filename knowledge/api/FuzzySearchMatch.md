# FuzzySearchMatch (Godot 4.8)

Inherits: `RefCounted`
New in 4.8

Result returned by `FuzzySearch` containing match information.

## Properties

- `original_index: int = -1`: The original index of `target` in the provided array of targets when using `FuzzySearch.search_all` otherwise `-1`.
- `score: int = 0`: Match score determined by `FuzzySearch`. Scores are not normalized and generally should not be directly compared between different queries.
- `target: String = ""`: Target string which was matched against.

## Methods

- `get_matched_substrings() -> Vector2i[] const`: Returns each matched substring interval of `target`. The `Vector2i.x` component is the start of the interval and the `Vector2i.y` component is the length, corresponding to the arguments for `String.substr`.
