# OpenXRInteractionProfileMetadata (Godot 4.8)

Inherits: `Object`
New in 4.1

Meta class registering supported devices in OpenXR.

## Methods

- `register_interaction_profile(display_name: String, openxr_path: String, openxr_extension_names: String) -> void`: Registers an interaction profile using its OpenXR designation (e.g. `/interaction_profiles/khr/simple_controller` is the profile for OpenXR's simple controller profile).
- `register_io_path(interaction_profile: String, display_name: String, toplevel_path: String, openxr_path: String, openxr_extension_names: String, action_type: int) -> void`: Registers an input/output path for the given `interaction_profile`. The profile should previously have been registered using `register_interaction_profile`. `display_name` is the description shown to the user. `toplevel_path` specifies the bind path this input/output can be bound to (e.g. `/user/hand/left` or `/user/hand/right`). `openxr_path` is the action input/output being registered (e.g. `/user/hand/left/input/aim/pose`). `openxr_extension_names` restricts this input/output to an enabled/available extension, this doesn't need to repeat the extension on the profile but relates to overlapping extension (e.g. `XR_EXT_palm_pose` that introduces `…/input/palm_ext/pose` input paths). `action_type` defines the type of input or output provided by OpenXR.
- `register_path_rename(old_name: String, new_name: String) -> void` *(since 4.6)*: Allows for renaming old input/output paths to new paths in order to load and process older action maps.
- `register_profile_rename(old_name: String, new_name: String) -> void` *(since 4.2)*: Allows for renaming old interaction profile paths to new paths in order to load and process older action maps.
- `register_top_level_path(display_name: String, openxr_path: String, openxr_extension_names: String) -> void`: Registers a top level path to which profiles can be bound. For instance `/user/hand/left` refers to the bind point for the player's left hand. Extensions can register additional top level paths, for instance a haptic vest extension might register `/user/body/vest`.
