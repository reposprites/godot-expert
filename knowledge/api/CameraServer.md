# CameraServer (Godot 4.8)

Inherits: `Object`

Server keeping track of different cameras accessible in Godot.

## Properties

- `monitoring_feeds: bool = false` *(since 4.5)*: If `true`, the server is actively monitoring available camera feeds.

## Methods

- `add_feed(feed: CameraFeed) -> void`: Adds the camera `feed` to the camera server.
- `feeds() -> CameraFeed[]`: Returns an array of `CameraFeed`s.
- `get_feed(index: int) -> CameraFeed`: Returns the `CameraFeed` corresponding to the camera with the given `index`.
- `get_feed_count() -> int`: Returns the number of `CameraFeed`s registered.
- `remove_feed(feed: CameraFeed) -> void`: Removes the specified camera `feed`.

## Signals

- `camera_feed_added(id: int)`: Emitted when a `CameraFeed` is added (e.g. a webcam is plugged in).
- `camera_feed_removed(id: int)`: Emitted when a `CameraFeed` is removed (e.g. a webcam is unplugged).
- `camera_feeds_updated()` *(since 4.5)*: Emitted when camera feeds are updated.

## Constants

- `FEED_RGBA_IMAGE = 0 [FeedImage]`: The RGBA camera image.
- `FEED_YCBCR_IMAGE = 0 [FeedImage]`: The `YCbCr` camera image.
- `FEED_Y_IMAGE = 0 [FeedImage]`: The Y component camera image.
- `FEED_CBCR_IMAGE = 1 [FeedImage]`: The CbCr component camera image.
