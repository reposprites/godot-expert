# EditorExportPlugin (Godot 4.8)

Inherits: `RefCounted`

A script that is executed when exporting the project.

## Methods

- `_begin_customize_resources(platform: EditorExportPlatform, features: PackedStringArray) -> bool virtual const`: Return `true` if this plugin will customize resources based on the platform and features used.
- `_begin_customize_scenes(platform: EditorExportPlatform, features: PackedStringArray) -> bool virtual const`: Return `true` if this plugin will customize scenes based on the platform and features used.
- `_customize_resource(resource: Resource, path: String) -> Resource virtual required`: Customize a resource. If changes are made to it, return the same or a new resource. Otherwise, return `null`. When a new resource is returned, `resource` will be replaced by a copy of the new resource.
- `_customize_scene(scene: Node, path: String) -> Node virtual required`: Customize a scene. If changes are made to it, return the same or a new scene. Otherwise, return `null`. If a new scene is returned, it is up to you to dispose of the old one.
- `_end_customize_resources() -> void virtual`: This is called when the customization process for resources ends.
- `_end_customize_scenes() -> void virtual`: This is called when the customization process for scenes ends.
- `_end_generate_apple_embedded_project(path: String, will_build_archive: bool) -> void virtual` *(since 4.7)*: This is called after Xcode project generation, but before it is built.
- `_export_begin(features: PackedStringArray, is_debug: bool, path: String, flags: int) -> void virtual`: Virtual method to be overridden by the user. It is called when the export starts and provides all information about the export. `features` is the list of features for the export, `is_debug` is `true` for debug builds, `path` is the target path for the exported project. `flags` is only used when running a runnable profile, e.g. when using native run on Android.
- `_export_end() -> void virtual`: Virtual method to be overridden by the user. Called when the export is finished.
- `_export_file(path: String, type: String, features: PackedStringArray) -> void virtual`: Virtual method to be overridden by the user. Called for each exported file before `_customize_resource` and `_customize_scene`. The arguments can be used to identify the file. `path` is the path of the file, `type` is the `Resource` represented by the file (e.g. `PackedScene`), and `features` is the list of features for the export.
- `_get_android_dependencies(platform: EditorExportPlatform, debug: bool) -> PackedStringArray virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is called to retrieve the set of Android dependencies provided by this plugin. Each returned Android dependency should have the format of an Android remote binary dependency: `org.godot.example:my-plugin:0.0.0`
- `_get_android_dependencies_maven_repos(platform: EditorExportPlatform, debug: bool) -> PackedStringArray virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is called to retrieve the URLs of Maven repositories for the set of Android dependencies provided by this plugin.
- `_get_android_libraries(platform: EditorExportPlatform, debug: bool) -> PackedStringArray virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is called to retrieve the local paths of the Android libraries archive (AAR) files provided by this plugin.
- `_get_android_manifest_activity_element_contents(platform: EditorExportPlatform, debug: bool) -> String virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is used at export time to update the contents of the `activity` element in the generated Android manifest.
- `_get_android_manifest_application_element_contents(platform: EditorExportPlatform, debug: bool) -> String virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is used at export time to update the contents of the `application` element in the generated Android manifest.
- `_get_android_manifest_element_contents(platform: EditorExportPlatform, debug: bool) -> String virtual const` *(since 4.2)*: Virtual method to be overridden by the user. This is used at export time to update the contents of the `manifest` element in the generated Android manifest.
- `_get_customization_configuration_hash() -> int virtual required const`: Return a hash based on the configuration passed (for both scenes and resources). This helps keep separate caches for separate export configurations.
- `_get_export_features(platform: EditorExportPlatform, debug: bool) -> PackedStringArray virtual const`: Return a `PackedStringArray` of additional features this preset, for the given `platform`, should have.
- `_get_export_option_visibility(platform: EditorExportPlatform, option: String) -> bool virtual const` *(since 4.4)*: Validates `option` and returns the visibility for the specified `platform`. The default implementation returns `true` for all options.
- `_get_export_option_warning(platform: EditorExportPlatform, option: String) -> String virtual const` *(since 4.2)*: Check the requirements for the given `option` and return a non-empty warning string if they are not met.
- `_get_export_options(platform: EditorExportPlatform) -> Dictionary[] virtual const` *(since 4.1)*: Return a list of export options that can be configured for this export plugin.
- `_get_export_options_overrides(platform: EditorExportPlatform) -> Dictionary virtual const` *(since 4.3)*: Return a `Dictionary` of override values for export options, that will be used instead of user-provided values. Overridden options will be hidden from the user interface.
- `_get_name() -> String virtual required const`: Return the name identifier of this plugin (for future identification by the exporter). The plugins are sorted by name before exporting.
- `_should_update_export_options(platform: EditorExportPlatform) -> bool virtual const` *(since 4.1)*: Return `true` if the result of `_get_export_options` has changed and the export options of the preset corresponding to `platform` should be updated.
- `_supports_platform(platform: EditorExportPlatform) -> bool virtual const` *(since 4.2)*: Return `true` if the plugin supports the given `platform`.
- `_update_android_prebuilt_manifest(platform: EditorExportPlatform, manifest_data: PackedByteArray) -> PackedByteArray virtual const` *(since 4.5)*: Provide access to the Android prebuilt manifest and allows the plugin to modify it if needed.
- `add_apple_embedded_platform_bundle_file(path: String) -> void` *(since 4.5)*: Adds an Apple embedded platform bundle file from the given `path` to the exported project.
- `add_apple_embedded_platform_cpp_code(code: String) -> void` *(since 4.5)*: Adds C++ code to the Apple embedded platform export. The final code is created from the code appended by each active export plugin.
- `add_apple_embedded_platform_embedded_framework(path: String) -> void` *(since 4.5)*: Adds a dynamic library (*.dylib, *.framework) to the Linking Phase in the Apple embedded platform's Xcode project and embeds it into the resulting binary.
- `add_apple_embedded_platform_framework(path: String) -> void` *(since 4.5)*: Adds a static library (*.a) or a dynamic library (*.dylib, *.framework) to the Linking Phase to the Apple embedded platform's Xcode project.
- `add_apple_embedded_platform_linker_flags(flags: String) -> void` *(since 4.5)*: Adds linker flags for the Apple embedded platform export.
- `add_apple_embedded_platform_plist_content(plist_content: String) -> void` *(since 4.5)*: Adds additional fields to the Apple embedded platform's project Info.plist file.
- `add_apple_embedded_platform_project_static_lib(path: String) -> void` *(since 4.5)*: Adds a static library from the given `path` to the Apple embedded platform project.
- `add_apple_embedded_platform_spm_package(url: String, version: String, products: PackedStringArray) -> void` *(since 4.8)*: Adds a Swift Package Manager package to the Apple embedded platform's Xcode project. The `url` is the URL of the package, `version` is the version requirement (e.g. "1.0.0"), and `products` is an array of product names to include from the package.
- `add_file(path: String, file: PackedByteArray, remap: bool) -> void`: Adds a custom file to be exported. `path` is the virtual path that can be used to load the file, `file` is the binary data of the file.
- `add_ios_bundle_file(path: String) -> void` **deprecated** Use `add_apple_embedded_platform_bundle_file` instead.: Adds an iOS bundle file from the given `path` to the exported project.
- `add_ios_cpp_code(code: String) -> void` **deprecated** Use `add_apple_embedded_platform_cpp_code` instead.: Adds C++ code to the iOS export. The final code is created from the code appended by each active export plugin.
- `add_ios_embedded_framework(path: String) -> void` **deprecated** Use `add_apple_embedded_platform_embedded_framework` instead.: Adds a dynamic library (*.dylib, *.framework) to Linking Phase in iOS's Xcode project and embeds it into resulting binary.
- `add_ios_framework(path: String) -> void` **deprecated** Use `add_apple_embedded_platform_framework` instead.: Adds a static library (*.a) or a dynamic library (*.dylib, *.framework) to the Linking Phase to the iOS Xcode project.
- `add_ios_linker_flags(flags: String) -> void` **deprecated** Use `add_apple_embedded_platform_linker_flags` instead.: Adds linker flags for the iOS export.
- `add_ios_plist_content(plist_content: String) -> void` **deprecated** Use `add_apple_embedded_platform_plist_content` instead.: Adds additional fields to the iOS project Info.plist file.
- `add_ios_project_static_lib(path: String) -> void` **deprecated** Use `add_apple_embedded_platform_project_static_lib` instead.: Adds a static library from the given `path` to the iOS project.
- `add_macos_plugin_file(path: String) -> void`: Adds file or directory matching `path` to `PlugIns` directory of macOS app bundle.
- `add_shared_object(path: String, tags: PackedStringArray, target: String) -> void`: Adds a shared object or a directory containing only shared objects with the given `tags` and destination `path`.
- `get_export_platform() -> EditorExportPlatform const` *(since 4.4)*: Returns currently used export platform.
- `get_export_preset() -> EditorExportPreset const` *(since 4.4)*: Returns currently used export preset.
- `get_option(name: StringName) -> Variant const` *(since 4.1)*: Returns the current value of an export option supplied by `_get_export_options`.
- `skip() -> void`: To be called inside `_export_file`. Skips the current file, so it's not included in the export.
