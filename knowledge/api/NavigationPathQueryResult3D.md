# NavigationPathQueryResult3D (Godot 4.8)

Inherits: `RefCounted`

Represents the result of a 3D pathfinding query.

## Properties

- `path: PackedVector3Array = PackedVector3Array()`: The resulting path array from the navigation query. All path array positions are in global coordinates. Without customized query parameters this is the same path as returned by `NavigationServer3D.map_get_path`.
- `path_length: float = 0.0` *(since 4.5)*: Returns the length of the path.
- `path_owner_ids: PackedInt64Array = PackedInt64Array()`: The `ObjectID`s of the `Object`s which manage the regions and links each point of the path goes through.
- `path_rids: RID[] = []`: The `RID`s of the regions and links that each point of the path goes through.
- `path_types: PackedInt32Array = PackedInt32Array()`: The type of navigation primitive (region or link) that each point of the path goes through.

## Methods

- `reset() -> void`: Reset the result object to its initial state. This is useful to reuse the object across multiple queries.

## Constants

- `PATH_SEGMENT_TYPE_REGION = 0 [PathSegmentType]`: This segment of the path goes through a region.
- `PATH_SEGMENT_TYPE_LINK = 1 [PathSegmentType]`: This segment of the path goes through a link.
