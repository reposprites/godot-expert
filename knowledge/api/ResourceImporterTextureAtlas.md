# ResourceImporterTextureAtlas (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a collection of textures from a PNG image into an optimized `AtlasTexture` for 2D rendering.

## Properties

- `atlas_file: String = ""`: Path to the atlas spritesheet. This `must` be set to valid path to a PNG image. Otherwise, the atlas will fail to import.
- `crop_to_region: bool = false`: If `true`, discards empty areas from the atlas. This only affects final sprite positioning, not storage. See also `trim_alpha_border_from_region`.
- `import_mode: int = 0`: `Region:` Imports the atlas in an `AtlasTexture` resource, which is rendered as a rectangle. This is fast to render, but transparent areas still have to be rendered if they can't be trimmed effectively by `trim_alpha_border_from_region`. This can reduce performance when rendering large sprites on screen.
- `trim_alpha_border_from_region: bool = true`: If `true`, trims the region to exclude fully transparent pixels using a clipping rectangle (which is never rotated). This can be used to save memory. See also `crop_to_region`.
