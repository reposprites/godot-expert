# SkinReference (Godot 4.8)

Inherits: `RefCounted`

A reference-counted holder object for a skeleton RID used in the `RenderingServer`.

## Methods

- `get_skeleton() -> RID const`: Returns the `RID` owned by this SkinReference, as returned by `RenderingServer.skeleton_create`.
- `get_skin() -> Skin const`: Returns the `Skin` connected to this SkinReference. In the case of `MeshInstance3D` with no `MeshInstance3D.skin` assigned, this will reference an internal default `Skin` owned by that `MeshInstance3D`.
