# Measured on real phones

Godot 4.8, web export on iPhone (Compatibility renderer), December 2026.
These are measurements from single projects, not official Godot numbers and not
a general limit.

## Warning: a large shader warm-up at startup can crash the page

**Do not compile everything at once at startup in an iPhone browser. Prepare
only what is needed, and test on a real device.**

Seen on one iPhone 11 Pro Max (iOS 18_7 according to the browser), with a game
that prepared many materials and effects behind its loading screen:

- In Safari and in an app's built-in web view the graphics were lost during that
  preparation and the screen stayed black. The log showed `SceneShaderGLES3:
  Vertex shader compilation failed: (unknown error)` in one run and the same for
  the fragment shader in another, followed by `webglcontextlost`.
- Without the preparation the same build started and ran (see the table below).
- The likely cause is the number of shaders compiled at once. **This is not
  proven** and was seen on a single device.
- Preparing in smaller batches was not tried. Installed apps and desktop PCs
  were not tested for this.
- The trade-off: without a warm-up, shaders compile when something first
  appears, which can cause a short hitch.

## A game without the warm-up

Safari, page embedded in another web page, 2424 x 768, 3D render scale 0.60,
capped at 30 FPS, 3 minutes.

| Average | Frames over 42 ms | Peak triangles | Peak draw calls | Uncapped afterwards |
|---|---|---|---|---|
| 29.9 FPS | 421 of 5385 | 343,689 | 288 | 38 FPS |

One early 10-second window dropped to 26 FPS with a low of 5 (possibly
first-time shader compilation, not checked).

## Test scene: setup

One scene with about 335,000 triangles and 110 draw calls, two devices, one
lighting mood. Light version of the scene: 3D render scale 0.75, MSAA 2x,
shadow map 2048, capped at 30 FPS, render scale lowered automatically down to
0.60 when the frame rate drops.

| Device | 3-minute run | Slowest reading | Render scale at the end |
|---|---|---|---|
| iPhone 11 Pro Max | 30.0 FPS | 21-25 FPS | 0.75 |
| iPhone 17 Pro Max | 29.5 FPS | 22-28 FPS | 0.60 |

## Test scene: what it showed

- Lowering the render scale helped most while the GPU was the limit (iPhone 11
  Pro Max, full version: scale 0.50 saved 26 of about 58 ms per frame).
- Turning sun shadows off gained little (about 3 ms).
- Turning MSAA off is not always faster. Full version (MSAA 4x): 12 ms faster.
  Light version (MSAA 2x): about a quarter *slower* on the iPhone 11 Pro Max
  (four runs), but faster on the iPhone 17 Pro Max. The cause is unknown.
- The full version slowed down heavily on the iPhone 17 Pro Max after 15 to 35
  seconds. Short measurements mislead: measure for at least 3 minutes.
- Avoid compiling many materials at the same moment: switching over 50 at once
  lost the page its graphics context (likely cause, not proven).
- Measured on a Mac, not on a phone: with `alpha_to_coverage`, a shader casts no
  shadow in the Mobile renderer.

## Not measured

Android, low-cost devices, installed (native) apps, the Mobile renderer on a
phone.
