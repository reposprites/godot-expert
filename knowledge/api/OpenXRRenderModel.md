# OpenXRRenderModel (Godot 4.8)

Inherits: `Node3D`
New in 4.5

This node will display an OpenXR render model.

## Properties

- `render_model: RID = RID()`: The render model RID for the render model to load, as returned by `OpenXRRenderModelExtension.render_model_create` or `OpenXRRenderModelExtension.render_model_get_all`.

## Methods

- `get_top_level_path() -> String const`: Returns the top level path related to this render model.

## Signals

- `render_model_top_level_path_changed()`: Emitted when the top level path of this render model has changed.
