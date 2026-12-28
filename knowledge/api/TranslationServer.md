# TranslationServer (Godot 4.8)

Inherits: `Object`

The server responsible for language translations.

## Properties

- `pseudolocalization_enabled: bool = false`: If `true`, enables the use of pseudolocalization on the main translation domain. See `ProjectSettings.internationalization/pseudolocalization/use_pseudolocalization` for details.

## Methods

- `add_translation(translation: Translation) -> void`: Adds a translation to the main translation domain.
- `clear() -> void`: Removes all translations from the main translation domain.
- `compare_locales(locale_a: String, locale_b: String) -> int const`: Compares two locales and returns a similarity score between `0` (no match) and `10` (full match).
- `find_translations(locale: String, exact: bool) -> Translation[] const` *(since 4.6)*: Returns the `Translation` instances in the main translation domain that match `locale` (see `compare_locales`). If `exact` is `true`, only instances whose locale exactly equals `locale` will be returned.
- `format_number(number: String, locale: String) -> String const` *(since 4.6)*: Converts a number from Western Arabic (0..9) to the numeral system used in the given `locale`.
- `get_all_countries() -> PackedStringArray const`: Returns an array of known country codes.
- `get_all_languages() -> PackedStringArray const`: Returns array of known language codes.
- `get_all_scripts() -> PackedStringArray const`: Returns an array of known script codes.
- `get_country_name(country: String) -> String const`: Returns a readable country name for the `country` code.
- `get_language_name(language: String) -> String const`: Returns a readable language name for the `language` code.
- `get_loaded_locales() -> PackedStringArray const`: Returns an array of all loaded locales of the project.
- `get_locale() -> String const`: Returns the current locale of the project.
- `get_locale_name(locale: String) -> String const`: Returns a locale's language and its variant (e.g. `"en_US"` would return `"English (United States)"`).
- `get_or_add_domain(domain: StringName) -> TranslationDomain` *(since 4.4)*: Returns the translation domain with the specified name. An empty translation domain will be created and added if it does not exist.
- `get_percent_sign(locale: String) -> String const` *(since 4.6)*: Returns the percent sign used in the given `locale`.
- `get_plural_rules(locale: String) -> String const` *(since 4.6)*: Returns the default plural rules for the `locale`.
- `get_script_name(script: String) -> String const`: Returns a readable script name for the `script` code.
- `get_tool_locale() -> String`: Returns the current locale of the editor.
- `get_translation_object(locale: String) -> Translation` **deprecated** Use `find_translations` instead.: Returns the `Translation` instance that best matches `locale` in the main translation domain. Returns `null` if there are no matches.
- `get_translations() -> Translation[] const` *(since 4.6)*: Returns all available `Translation` instances in the main translation domain as added by `add_translation`.
- `has_domain(domain: StringName) -> bool const` *(since 4.4)*: Returns `true` if a translation domain with the specified name exists.
- `has_translation(translation: Translation) -> bool const` *(since 4.6)*: Returns `true` if the main translation domain contains the given `translation`.
- `has_translation_for_locale(locale: String, exact: bool) -> bool const` *(since 4.6)*: Returns `true` if there are any `Translation` instances in the main translation domain that match `locale` (see `compare_locales`). If `exact` is `true`, only instances whose locale exactly equals `locale` are considered.
- `parse_number(number: String, locale: String) -> String const` *(since 4.6)*: Converts `number` from the numeral system used in the given `locale` to Western Arabic (0..9).
- `pseudolocalize(message: StringName) -> StringName const`: Returns the pseudolocalized string based on the `message` passed in.
- `reload_pseudolocalization() -> void`: Reparses the pseudolocalization options and reloads the translation for the main translation domain.
- `remove_domain(domain: StringName) -> void` *(since 4.4)*: Removes the translation domain with the specified name.
- `remove_translation(translation: Translation) -> void`: Removes the given translation from the main translation domain.
- `set_locale(locale: String) -> void`: Sets the locale of the project. The `locale` string will be standardized to match known locales (e.g. `en-US` would be matched to `en_US`).
- `standardize_locale(locale: String, add_defaults: bool = false) -> String const`: Returns a `locale` string standardized to match known locales (e.g. `en-US` would be matched to `en_US`). If `add_defaults` is `true`, the locale may have a default script or country added.
- `translate(message: StringName, context: StringName = &"") -> StringName const`: Returns the current locale's translation for the given message and context.
- `translate_plural(message: StringName, plural_message: StringName, n: int, context: StringName = &"") -> StringName const`: Returns the current locale's translation for the given message, plural message and context.
