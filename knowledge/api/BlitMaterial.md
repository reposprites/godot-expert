# BlitMaterial (Godot 4.8)

Inherits: `Material`
New in 4.7

A material that processes blit calls to a DrawableTexture.

## Properties

- `blend_mode: int = 0`: The manner in which the newly blitted texture is blended with the original DrawableTexture.

## Constants

- `BLEND_MODE_MIX = 0 [BlendMode]`: Mix blending mode. Colors are assumed to be independent of the alpha (opacity) value.
- `BLEND_MODE_ADD = 1 [BlendMode]`: Additive blending mode.
- `BLEND_MODE_SUB = 2 [BlendMode]`: Subtractive blending mode.
- `BLEND_MODE_MUL = 3 [BlendMode]`: Multiplicative blending mode.
- `BLEND_MODE_DISABLED = 4 [BlendMode]`: No blending mode, direct color copy.
- `BLEND_MODE_PREMULTIPLIED_ALPHA = 5 [BlendMode]` *(since 4.8)*: Mix blending mode. Colors are assumed to be premultiplied by the alpha (opacity) value.
