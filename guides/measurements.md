# Measured on real phones

Godot 4.8, web export in Safari (Compatibility renderer), December 2026.
These are measurements from one test scene, not official Godot numbers and not
a general limit.

## Setup

One scene with about 335,000 triangles and 110 draw calls, two devices, one
lighting mood. Light version of the scene: 3D render scale 0.75, MSAA 2x,
shadow map 2048, capped at 30 FPS, render scale lowered automatically down to
0.60 when the frame rate drops.

| Device | 3-minute run | Slowest reading | Render scale at the end |
|---|---|---|---|
| iPhone 11 Pro Max | 30.0 FPS | 21-25 FPS | 0.75 |
| iPhone 17 Pro Max | 29.5 FPS | 22-28 FPS | 0.60 |

## What it showed

- Lowering the render scale helped most while the GPU was the limit (iPhone 11
  Pro Max, full version: scale 0.50 saved 26 of about 58 ms per frame).
- Turning sun shadows off gained little (about 3 ms).
- Turning MSAA off is not always faster. Full version (MSAA 4x): 12 ms faster.
  Light version (MSAA 2x): about a quarter *slower* on the iPhone 11 Pro Max
  (four runs), but faster on the iPhone 17 Pro Max. The cause is unknown.
- The full version slowed down heavily on the iPhone 17 Pro Max after 15 to 35
  seconds. Short measurements mislead: measure for at least 3 minutes.
- Avoid compiling new materials while the game runs: the page once lost its
  graphics context (likely cause, not proven).
- Measured on a Mac, not on a phone: with `alpha_to_coverage`, a shader casts no
  shadow in the Mobile renderer.

## Not measured

Android, low-cost devices, installed (native) apps, the Mobile renderer on a
phone.
