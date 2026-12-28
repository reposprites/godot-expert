# FuzzySearch (Godot 4.8)

Inherits: `RefCounted`
New in 4.8

Provides fuzzy string searching and matching capabilities.

## Properties

- `case_sensitive: bool = false`: Whether the query character casing should be matched exactly or not.
- `filter_cutoff: float = 30.0`: Minimum score for filtering results returned by `search_all`.
- `filter_factor: float = 0.1`: Biases the filtering cutoff score between the average score and max score. Value should be between `0` and `1`.
- `filter_low_scores: bool = true`: If `true`, lower quality matches are not returned by `search_all`. The default filtering behavior is tuned to keep exact matches and reject significantly broken up matches. Setting this to `false` can potentially improve results when searching a small number of items.
- `max_misses: int = 2`: Maximum number of non-matched characters in the query before skipping a target as non-matching. This option is ignored if `use_exact_tokens` is `true`.
- `max_results: int = 100`: Maximum number of results which can be returned by `search_all`.
- `start_offset: int = 0`: Number of leading characters to omit from matching. For example, this can be used to skip a common prefix such as `res://`.
- `use_exact_tokens: bool = false`: If `true`, only targets which contain each token as a non-overlapping substring are returned. Gaps and missed characters are not considered valid matches, but `case_sensitive` is still used.

## Methods

- `search(query: String, target: String) -> FuzzySearchMatch const`: Searches the `target` for `query`, returning a `FuzzySearchMatch` instance on success or `null` otherwise.
- `search_all(query: String, targets: PackedStringArray) -> FuzzySearchMatch[] const`: Searches all of `targets` for `query` and returns up to the top `max_results` scoring values. The results are sorted by score in descending order. Low quality results are removed if `filter_low_scores` is `true`.
