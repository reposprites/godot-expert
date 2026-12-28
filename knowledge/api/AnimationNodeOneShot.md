# AnimationNodeOneShot (Godot 4.8)

Inherits: `AnimationNodeSync`

Plays an animation once in an `AnimationNodeBlendTree`.

## Properties

- `abort_on_reset: bool = false` *(since 4.6)*: If `true`, the sub-animation will abort if resumed with a reset after a prior interruption.
- `autorestart: bool = false`: If `true`, the sub-animation will restart automatically after finishing.
- `autorestart_delay: float = 1.0`: The delay after which the automatic restart is triggered, in seconds.
- `autorestart_random_delay: float = 0.0`: If `autorestart` is `true`, a random additional delay (in seconds) between 0 and this value will be added to `autorestart_delay`.
- `break_loop_at_end: bool = false` *(since 4.3)*: If `true`, breaks the loop at the end of the loop cycle for transition, even if the animation is looping.
- `fadein_curve: Curve` *(since 4.1)*: Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit `Curve`.
- `fadein_time: float = 0.0`: The fade-in duration. For example, setting this to `1.0` for a 5 second length animation will produce a cross-fade that starts at 0 second and ends at 1 second during the animation.
- `fadeout_curve: Curve` *(since 4.1)*: Determines how cross-fading between animations is eased. If empty, the transition will be linear. Should be a unit `Curve`.
- `fadeout_time: float = 0.0`: The fade-out duration. For example, setting this to `1.0` for a 5 second length animation will produce a cross-fade that starts at 4 second and ends at 5 second during the animation.
- `mix_mode: int = 0`: The blend type.

## Constants

- `ONE_SHOT_REQUEST_NONE = 0 [OneShotRequest]`: The default state of the request. Nothing is done.
- `ONE_SHOT_REQUEST_FIRE = 1 [OneShotRequest]`: The request to play the animation connected to "shot" port.
- `ONE_SHOT_REQUEST_ABORT = 2 [OneShotRequest]`: The request to stop the animation connected to "shot" port.
- `ONE_SHOT_REQUEST_FADE_OUT = 3 [OneShotRequest]` *(since 4.1)*: The request to fade out the animation connected to "shot" port.
- `MIX_MODE_BLEND = 0 [MixMode]`: Blends two animations. See also `AnimationNodeBlend2`.
- `MIX_MODE_ADD = 1 [MixMode]`: Blends two animations additively. See also `AnimationNodeAdd2`.
