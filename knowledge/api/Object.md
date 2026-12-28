# Object (Godot 4.8)


Base class for all other classes in the engine.

## Methods

- `_get(property: StringName) -> Variant virtual`: Override this method to customize the behavior of `get`. Should return the given `property`'s value, or `null` if the `property` should be handled normally.
- `_get_property_list() -> Dictionary[] virtual`: Override this method to provide a custom list of additional properties to handle by the engine.
- `_init() -> void virtual`: Called when the object's script is instantiated, oftentimes after the object is initialized in memory (through `Object.new()` in GDScript, or `new GodotObject` in C#). It can be also defined to take in parameters. This method is similar to a constructor in most programming languages.
- `_iter_get(iter: Variant) -> Variant virtual` *(since 4.4)*: Returns the current iterable value. `iter` stores the iteration state, but unlike `_iter_init` and `_iter_next` the state is supposed to be read-only, so there is no `Array` wrapper.
- `_iter_init(iter: Array) -> bool virtual` *(since 4.4)*: Initializes the iterator. `iter` stores the iteration state. Since GDScript does not support passing arguments by reference, a single-element array is used as a wrapper. This array should not be resized. Returns `true` so long as the iterator has not reached the end.
- `_iter_next(iter: Array) -> bool virtual` *(since 4.4)*: Moves the iterator to the next iteration. `iter` stores the iteration state. Since GDScript does not support passing arguments by reference, a single-element array is used as a wrapper. This array should not be resized. Returns `true` so long as the iterator has not reached the end.
- `_notification(what: int) -> void virtual`: Called when the object receives a notification, which can be identified in `what` by comparing it with a constant. See also `notification`.
- `_property_can_revert(property: StringName) -> bool virtual`: Override this method to customize the given `property`'s revert behavior. Should return `true` if the `property` has a custom default value and is revertible in the Inspector dock. Use `_property_get_revert` to specify the `property`'s default value.
- `_property_get_revert(property: StringName) -> Variant virtual`: Override this method to customize the given `property`'s revert behavior. Should return the default value for the `property`. If the default value differs from the `property`'s current value, a revert icon is displayed in the Inspector dock.
- `_set(property: StringName, value: Variant) -> bool virtual`: Override this method to customize the behavior of `set`. Should set the `property` to `value` and return `true`, or `false` if the `property` should be handled normally. The `exact` way to set the `property` is up to this method's implementation.
- `_to_string() -> String virtual`: Override this method to customize the return value of `to_string`, and therefore the object's representation as a `String`.
- `_validate_property(property: Dictionary) -> void virtual` *(since 4.2)*: Override this method to customize existing properties. Every property info goes through this method, except properties added with `_get_property_list`. The dictionary contents is the same as in `_get_property_list`.
- `add_user_signal(signal: String, arguments: Array = []) -> void`: Adds a user-defined signal named `signal`. Optional arguments for the signal can be added as an `Array` of dictionaries, each defining a `name` `String` and a `type` ` (see `Variant.Type`). See also `has_user_signal` and `remove_user_signal`.
- `call(method: StringName) -> Variant vararg`: Calls the `method` on the object and returns the result. This method supports a variable number of arguments, so parameters can be passed as a comma separated list.
- `call_deferred(method: StringName) -> Variant vararg`: Calls the `method` on the object during idle time. Always returns `null`, `not` the method's result.
- `callv(method: StringName, arg_array: Array) -> Variant`: Calls the `method` on the object and returns the result. Unlike `call`, this method expects all parameters to be contained inside `arg_array`.
- `can_translate_messages() -> bool const`: Returns `true` if the object is allowed to translate messages with `tr` and `tr_n`. See also `set_message_translation`.
- `cancel_free() -> void` *(since 4.1)*: If this method is called during `NOTIFICATION_PREDELETE`, this object will reject being freed and will remain allocated. This is mostly an internal function used for error handling to avoid the user from freeing objects when they are not intended to.
- `connect(signal: StringName, callable: Callable, flags: int = 0) -> int`: Connects a `signal` by name to a `callable`. Optional `flags` can be also added to configure the connection's behavior (see `ConnectFlags` constants). Returns `OK` if the signal was successfully connected, or `ERR_INVALID_PARAMETER` if the `Callable` is null, invalid, or if the signal doesn't exist on the object.
- `disconnect(signal: StringName, callable: Callable) -> void`: Disconnects a `signal` by name from a given `callable`. If the connection does not exist, prints an error. Use `is_connected` to make sure that the connection exists.
- `emit_signal(signal: StringName) -> int vararg`: Emits the given `signal` by name. The signal must exist, so it should be a built-in signal of this class or one of its inherited classes, or a user-defined signal (see `add_user_signal`). This method supports a variable number of arguments, so parameters can be passed as a comma separated list.
- `free() -> void`: Deletes the object from memory. Pre-existing references to the object become invalid, and any attempt to access them will result in a runtime error. Checking the references with `@GlobalScope.is_instance_valid` will return `false`. This is equivalent to the `memdelete` function in GDExtension C++.
- `get(property: StringName) -> Variant const`: Returns the `Variant` value of the given `property`. If the `property` does not exist, this method returns `null`.
- `get_class() -> String const`: Returns the object's built-in class name, as a `String`. See also `is_class`.
- `get_incoming_connections() -> Dictionary[] const`: Returns an `Array` of signal connections received by this object. Each connection is represented as a `Dictionary` that contains three entries:
- `get_indexed(property_path: NodePath) -> Variant const`: Gets the object's property indexed by the given `property_path`. The path should be a `NodePath` relative to the current object and can use the colon character (`:`) to access nested properties.
- `get_instance_id() -> int const`: Returns the object's unique instance ID. This ID can be saved in `EncodedObjectAsID`, and can be used to retrieve this object instance with `@GlobalScope.instance_from_id`.
- `get_meta(name: StringName, default: Variant = null) -> Variant const`: Returns the object's metadata value for the given entry `name`. If the entry does not exist, returns `default`. If `default` is `null`, an error is also generated.
- `get_meta_list() -> StringName[] const`: Returns the object's metadata entry names as an `Array` of `StringName`s.
- `get_method_argument_count(method: StringName) -> int const` *(since 4.3)*: Returns the number of arguments of the given `method` by name.
- `get_method_list() -> Dictionary[] const`: Returns this object's methods and their signatures as an `Array` of dictionaries. Each `Dictionary` contains the following entries:
- `get_property_list() -> Dictionary[] const`: Returns the object's property list as an `Array` of dictionaries. Each `Dictionary` contains the following entries:
- `get_script() -> Variant const`: Returns the object's `Script` instance, or `null` if no script is attached.
- `get_signal_connection_list(signal: StringName) -> Dictionary[] const`: Returns an `Array` of connections for the given `signal` name. Each connection is represented as a `Dictionary` that contains three entries:
- `get_signal_list() -> Dictionary[] const`: Returns the list of existing signals as an `Array` of dictionaries.
- `get_translation_domain() -> StringName const` *(since 4.4)*: Returns the name of the translation domain used by `tr` and `tr_n`. See also `TranslationServer`.
- `has_connections(signal: StringName) -> bool const` *(since 4.4)*: Returns `true` if any connection exists on the given `signal` name.
- `has_meta(name: StringName) -> bool const`: Returns `true` if a metadata entry is found with the given `name`. See also `get_meta`, `set_meta` and `remove_meta`.
- `has_method(method: StringName) -> bool const`: Returns `true` if the given `method` name exists in the object.
- `has_signal(signal: StringName) -> bool const`: Returns `true` if the given `signal` name exists in the object.
- `has_user_signal(signal: StringName) -> bool const`: Returns `true` if the given user-defined `signal` name exists. Only signals added with `add_user_signal` are included. See also `remove_user_signal`.
- `is_blocking_signals() -> bool const`: Returns `true` if the object is blocking its signals from being emitted. See `set_block_signals`.
- `is_class(class: StringName) -> bool const`: Returns `true` if the object inherits from the given `class`. See also `get_class`.
- `is_connected(signal: StringName, callable: Callable) -> bool const`: Returns `true` if a connection exists between the given `signal` name and `callable`.
- `is_queued_for_deletion() -> bool const`: Returns `true` if the methods `Node.queue_free` or `SceneTree.queue_delete` was called for the object.
- `notification(what: int, reversed: bool = false) -> void`: Sends the given `what` notification to all classes inherited by the object, triggering calls to `_notification`, starting from the highest ancestor (the `Object` class) and going down to the object's script.
- `notify_property_list_changed() -> void`: Emits the `property_list_changed` signal. This is mainly used to refresh the editor, so that the Inspector and editor plugins are properly updated.
- `property_can_revert(property: StringName) -> bool const`: Returns `true` if the given `property` has a custom default value. Use `property_get_revert` to get the `property`'s default value.
- `property_get_revert(property: StringName) -> Variant const`: Returns the custom default value of the given `property`. Use `property_can_revert` to check if the `property` has a custom default value.
- `remove_meta(name: StringName) -> void`: Removes the given entry `name` from the object's metadata. See also `has_meta`, `get_meta` and `set_meta`.
- `remove_user_signal(signal: StringName) -> void` *(since 4.3)*: Removes the given user signal `signal` from the object. See also `add_user_signal` and `has_user_signal`.
- `set(property: StringName, value: Variant) -> void`: Assigns `value` to the given `property`. If the property does not exist or the given `value`'s type doesn't match, nothing happens.
- `set_block_signals(enable: bool) -> void`: If set to `true`, the object becomes unable to emit signals. As such, `emit_signal` and signal connections will not work, until it is set to `false`.
- `set_deferred(property: StringName, value: Variant) -> void`: Assigns `value` to the given `property`, at the end of the current frame. This is equivalent to calling `set` through `call_deferred`.
- `set_indexed(property_path: NodePath, value: Variant) -> void`: Assigns a new `value` to the property identified by the `property_path`. The path should be a `NodePath` relative to this object, and can use the colon character (`:`) to access nested properties.
- `set_message_translation(enable: bool) -> void`: If set to `true`, allows the object to translate messages with `tr` and `tr_n`. Enabled by default. See also `can_translate_messages`.
- `set_meta(name: StringName, value: Variant) -> void`: Adds or changes the entry `name` inside the object's metadata. The metadata `value` can be any `Variant`, although some types cannot be serialized correctly.
- `set_script(script: Variant) -> void`: Attaches `script` to the object, and instantiates it. As a result, the script's `_init` is called. A `Script` is used to extend the object's functionality.
- `set_translation_domain(domain: StringName) -> void` *(since 4.4)*: Sets the name of the translation domain used by `tr` and `tr_n`. See also `TranslationServer`.
- `to_string() -> String`: Returns a `String` representing the object. Defaults to `"<ClassName#RID>"`. Override `_to_string` to customize the string representation of the object.
- `tr(message: StringName, context: StringName = &"") -> String const`: Translates a `message`, using the translation catalogs configured in the Project Settings. Further `context` can be specified to help with the translation. Note that most `Control` nodes automatically translate their strings, so this method is mostly useful for formatted strings or custom drawn text.
- `tr_n(message: StringName, plural_message: StringName, n: int, context: StringName = &"") -> String const`: Translates a `message` or `plural_message`, using the translation catalogs configured in the Project Settings. Further `context` can be specified to help with the translation.

## Signals

- `property_list_changed()`: Emitted when `notify_property_list_changed` is called.
- `script_changed()`: Emitted when the object's script is changed.

## Constants

- `NOTIFICATION_POSTINITIALIZE = 0`: Notification received when the object is initialized, before its script is attached. Used internally.
- `NOTIFICATION_PREDELETE = 1`: Notification received when the object is about to be deleted. Can be used like destructors in object-oriented programming languages.
- `NOTIFICATION_EXTENSION_RELOADED = 2` *(since 4.2)*: Notification received when the object finishes hot reloading. This notification is only sent for extensions classes and derived.
- `CONNECT_DEFERRED = 1 [ConnectFlags]`: Deferred connections trigger their `Callable`s on idle time (at the end of the frame), rather than instantly.
- `CONNECT_PERSIST = 2 [ConnectFlags]`: Persisting connections are stored when the object is serialized (such as when using `PackedScene.pack`). In the editor, connections created through the Signals dock are always persisting.
- `CONNECT_ONE_SHOT = 4 [ConnectFlags]`: One-shot connections disconnect themselves after emission.
- `CONNECT_REFERENCE_COUNTED = 8 [ConnectFlags]`: Reference-counted connections can be assigned to the same `Callable` multiple times. Each disconnection decreases the internal counter. The signal fully disconnects only when the counter reaches 0.
- `CONNECT_APPEND_SOURCE_OBJECT = 16 [ConnectFlags]` *(since 4.5)*: On signal emission, the source object is automatically appended after the original arguments of the signal, regardless of the connected `Callable`'s unbinds which affect only the original arguments of the signal (see `Callable.unbind`, `Callable.get_unbound_arguments_count`).
