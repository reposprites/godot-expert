# ResourceImporter (Godot 4.8)

Inherits: `RefCounted`

Base class for resource importers.

## Methods

- `_get_build_dependencies(path: String) -> PackedStringArray virtual const` *(since 4.5)*: Called when the engine compilation profile editor wants to check what build options an imported resource needs. For example, `ResourceImporterDynamicFont` has a property called `ResourceImporterDynamicFont.multichannel_signed_distance_field`, that depends on the engine to be build with the "msdfgen" module. If that resource happened to be a custom one, it would be handled like this:

## Constants

- `IMPORT_ORDER_DEFAULT = 0 [ImportOrder]`: The default import order.
- `IMPORT_ORDER_SCENE = 100 [ImportOrder]`: The import order for scenes, which ensures scenes are imported `after` all other core resources such as textures. Custom importers should generally have an import order lower than `100` to avoid issues when importing scenes that rely on custom resources.
