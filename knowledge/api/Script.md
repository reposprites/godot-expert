# Script (Godot 4.8)

Inherits: `Resource`

A class stored as a resource.

## Properties

- `source_code: String`: The script source code or an empty string if source code is not available. When set, does not reload the class implementation automatically.

## Methods

- `can_instantiate() -> bool const`: Returns `true` if the script can be instantiated.
- `get_base_script() -> Script const`: Returns the script directly inherited by this script.
- `get_global_name() -> StringName const` *(since 4.3)*: Returns the class name associated with the script, if there is one. Returns an empty string otherwise.
- `get_instance_base_type() -> StringName const`: Returns the script's base type.
- `get_property_default_value(property: StringName) -> Variant`: Returns the default value of the specified property.
- `get_rpc_config() -> Variant const` *(since 4.4)*: Returns a `Dictionary` mapping method names to their RPC configuration defined by this script.
- `get_script_constant_map() -> Dictionary`: Returns a dictionary containing constant names and their values.
- `get_script_method_list() -> Dictionary[]`: Returns the list of methods in this `Script`.
- `get_script_property_list() -> Dictionary[]`: Returns the list of properties in this `Script`.
- `get_script_signal_list() -> Dictionary[]`: Returns the list of signals defined in this `Script`.
- `has_script_method(method_name: StringName) -> bool const` *(since 4.7)*: Returns `true` if the script, or a base class, defines a method with the given name.
- `has_script_signal(signal_name: StringName) -> bool const`: Returns `true` if the script, or a base class, defines a signal with the given name.
- `has_source_code() -> bool const`: Returns `true` if the script contains non-empty source code.
- `instance_has(base_object: Object) -> bool const` **deprecated** Compare this script with `Object.get_script` instead.: Returns `true` if `base_object` is an instance of this script.
- `is_abstract() -> bool const` *(since 4.2)*: Returns `true` if the script is an abstract script. An abstract script does not have a constructor and cannot be instantiated.
- `is_tool() -> bool const`: Returns `true` if the script is a tool script. A tool script can run in the editor.
- `reload(keep_state: bool = false) -> int`: Reloads the script's class implementation. Returns an error code.
