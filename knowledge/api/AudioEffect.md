# AudioEffect (Godot 4.8)

Inherits: `Resource`

Base class for audio effect resources.

## Methods

- `_instantiate() -> AudioEffectInstance virtual required`: Override this method to customize the `AudioEffectInstance` created when this effect is applied on a bus in the editor's Audio panel, or through `AudioServer.add_bus_effect`.
