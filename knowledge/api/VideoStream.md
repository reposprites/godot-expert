# VideoStream (Godot 4.8)

Inherits: `Resource`

Base resource for video streams.

## Properties

- `file: String = ""`: The video file path or URI that this `VideoStream` resource handles.

## Methods

- `_instantiate_playback() -> VideoStreamPlayback virtual required`: Called when the video starts playing, to initialize and return a subclass of `VideoStreamPlayback`.
