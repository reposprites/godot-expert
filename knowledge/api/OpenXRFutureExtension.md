# OpenXRFutureExtension (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.5

The OpenXR Future extension allows for asynchronous APIs to be used.

## Methods

- `cancel_future(future: int) -> void`: Cancels an in-progress future. `future` must be an `XrFutureEXT` value previously returned by an API that started an asynchronous function.
- `is_active() -> bool const`: Returns `true` if futures are available in the OpenXR runtime used. This function will only return a usable result after OpenXR has been initialized.
- `register_future(future: int, on_success: Callable = Callable()) -> OpenXRFutureResult`: Register an OpenXR Future object so we monitor for completion. `future` must be an `XrFutureEXT` value previously returned by an API that started an asynchronous function.
