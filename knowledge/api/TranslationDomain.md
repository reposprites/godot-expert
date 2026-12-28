# TranslationDomain (Godot 4.8)

Inherits: `RefCounted`
New in 4.4

A self-contained collection of `Translation` resources.

## Properties

- `enabled: bool = true` *(since 4.5)*: If `true`, translation is enabled. Otherwise, `translate` and `translate_plural` will return the input message unchanged regardless of the current locale.
- `pseudolocalization_accents_enabled: bool = true`: Replace all characters with their accented variants during pseudolocalization.
- `pseudolocalization_double_vowels_enabled: bool = false`: Double vowels in strings during pseudolocalization to simulate the lengthening of text due to localization.
- `pseudolocalization_enabled: bool = false`: If `true`, enables pseudolocalization for the project. This can be used to spot untranslatable strings or layout issues that may occur once the project is localized to languages that have longer strings than the source language.
- `pseudolocalization_expansion_ratio: float = 0.0`: The expansion ratio to use during pseudolocalization. A value of `0.3` is sufficient for most practical purposes, and will increase the length of each string by 30%.
- `pseudolocalization_fake_bidi_enabled: bool = false`: If `true`, emulate bidirectional (right-to-left) text when pseudolocalization is enabled. This can be used to spot issues with RTL layout and UI mirroring that will crop up if the project is localized to RTL languages such as Arabic or Hebrew.
- `pseudolocalization_override_enabled: bool = false`: Replace all characters in the string with `*`. Useful for finding non-localizable strings.
- `pseudolocalization_prefix: String = "["`: Prefix that will be prepended to the pseudolocalized string.
- `pseudolocalization_skip_placeholders_enabled: bool = true`: Skip placeholders for string formatting like `%s` or `%f` during pseudolocalization. Useful to identify strings which need additional control characters to display correctly.
- `pseudolocalization_suffix: String = "]"`: Suffix that will be appended to the pseudolocalized string.

## Methods

- `add_translation(translation: Translation) -> void`: Adds a translation.
- `clear() -> void`: Removes all translations.
- `find_translations(locale: String, exact: bool) -> Translation[] const` *(since 4.6)*: Returns the `Translation` instances that match `locale` (see `TranslationServer.compare_locales`). If `exact` is `true`, only instances whose locale exactly equals `locale` will be returned.
- `get_locale_override() -> String const` *(since 4.5)*: Returns the locale override of the domain. Returns an empty string if locale override is disabled.
- `get_translation_object(locale: String) -> Translation const` **deprecated** Use `find_translations` instead.: Returns the `Translation` instance that best matches `locale`. Returns `null` if there are no matches.
- `get_translations() -> Translation[] const` *(since 4.6)*: Returns all available `Translation` instances as added by `add_translation`.
- `has_translation(translation: Translation) -> bool const` *(since 4.6)*: Returns `true` if this translation domain contains the given `translation`.
- `has_translation_for_locale(locale: String, exact: bool) -> bool const` *(since 4.6)*: Returns `true` if there are any `Translation` instances that match `locale` (see `TranslationServer.compare_locales`). If `exact` is `true`, only instances whose locale exactly equals `locale` are considered.
- `pseudolocalize(message: StringName) -> StringName const`: Returns the pseudolocalized string based on the `message` passed in.
- `remove_translation(translation: Translation) -> void`: Removes the given translation.
- `set_locale_override(locale: String) -> void` *(since 4.5)*: Sets the locale override of the domain.
- `translate(message: StringName, context: StringName = &"") -> StringName const`: Returns the current locale's translation for the given message and context.
- `translate_plural(message: StringName, message_plural: StringName, n: int, context: StringName = &"") -> StringName const`: Returns the current locale's translation for the given message, plural message and context.
