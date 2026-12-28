# CameraFeed (Godot 4.8)

Inherits: `RefCounted`

A camera feed gives you access to a single physical camera attached to your device.

## Properties

- `feed_is_active: bool = false`: If `true`, the feed is active.
- `feed_transform: Transform2D = Transform2D(1, 0, 0, -1, 0, 1)`: The transform applied to the camera's image.
- `formats: Array = []` *(since 4.4)*: Formats supported by the feed. Each entry is a `Dictionary` describing format parameters.

## Methods

- `_activate_feed() -> bool virtual` *(since 4.4)*: Called when the camera feed is activated.
- `_deactivate_feed() -> void virtual` *(since 4.4)*: Called when the camera feed is deactivated.
- `_get_formats() -> Array virtual const` *(since 4.7)*: Override this method to define supported formats of the camera feed.
- `_set_format(index: int, parameters: Dictionary) -> bool virtual` *(since 4.7)*: Override this method to set the format of the camera feed.
- `get_datatype() -> int const`: Returns feed image data type.
- `get_id() -> int const`: Returns the unique ID for this feed.
- `get_name() -> String const`: Returns the camera's name.
- `get_position() -> int const`: Returns the position of camera on the device.
- `get_texture_tex_id(feed_image_type: int) -> int` *(since 4.4)*: Returns the texture backend ID (usable by some external libraries that need a handle to a texture to write data).
- `set_external(width: int, height: int) -> void` *(since 4.4)*: Sets the feed as external feed provided by another library.
- `set_format(index: int, parameters: Dictionary) -> bool` *(since 4.4)*: Sets the feed format parameters for the given `index` in the `formats` array. Returns `true` on success. By default, the YUYV encoded stream is transformed to `FEED_RGB`. The YUYV encoded stream output format can be changed by setting `parameters`'s `output` entry to one of the following:
- `set_name(name: String) -> void` *(since 4.4)*: Sets the camera's name.
- `set_position(position: int) -> void` *(since 4.4)*: Sets the position of this camera.
- `set_rgb_image(rgb_image: Image) -> void` *(since 4.4)*: Sets RGB image for this feed.
- `set_ycbcr_image(ycbcr_image: Image) -> void` *(since 4.4)*: Sets YCbCr image for this feed.
- `set_ycbcr_images(y_image: Image, cbcr_image: Image) -> void` *(since 4.6)*: Sets Y and CbCr images for this feed.

## Signals

- `format_changed()` *(since 4.4)*: Emitted when the format has changed.
- `frame_changed()` *(since 4.4)*: Emitted when a new frame is available.

## Constants

- `FEED_NOIMAGE = 0 [FeedDataType]`: No image set for the feed.
- `FEED_RGB = 1 [FeedDataType]`: Feed supplies RGB images.
- `FEED_YCBCR = 2 [FeedDataType]`: Feed supplies YCbCr images that need to be converted to RGB.
- `FEED_YCBCR_SEP = 3 [FeedDataType]`: Feed supplies separate Y and CbCr images that need to be combined and converted to RGB.
- `FEED_EXTERNAL = 4 [FeedDataType]` *(since 4.4)*: Feed supplies external image.
- `FEED_UNSPECIFIED = 0 [FeedPosition]`: Unspecified position.
- `FEED_FRONT = 1 [FeedPosition]`: Camera is mounted at the front of the device.
- `FEED_BACK = 2 [FeedPosition]`: Camera is mounted at the back of the device.
