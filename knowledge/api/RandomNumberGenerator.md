# RandomNumberGenerator (Godot 4.8)

Inherits: `RefCounted`

Provides methods for generating pseudo-random numbers.

## Properties

- `seed: int = 0`: Initializes the random number generator state based on the given seed value. A given seed will give a reproducible sequence of pseudo-random numbers.
- `state: int = 0`: The current state of the random number generator. Save and restore this property to restore the generator to a previous state:

## Methods

- `rand_weighted(weights: PackedFloat32Array) -> int` *(since 4.3)*: Returns a random integer between `0` and the size of the array that is passed as a parameter. Each value in the array should be a non-negative floating-point number that represents the relative likelihood that it will be returned as an index. A higher value means the value is more likely to be returned as an index, while a value of `0` means it will never be returned as an index.
- `randf() -> float`: Returns a pseudo-random float between `0.0` and `1.0` (inclusive).
- `randf_range(from: float, to: float) -> float`: Returns a pseudo-random float between `from` and `to` (inclusive).
- `randfn(mean: float = 0.0, deviation: float = 1.0) -> float`: Returns a `normally-distributed`, pseudo-random floating-point number from the specified `mean` and a standard `deviation`. This is also known as a Gaussian distribution.
- `randi() -> int`: Returns a pseudo-random 32-bit unsigned integer between `0` and `4294967295` (inclusive).
- `randi_range(from: int, to: int) -> int`: Returns a pseudo-random 32-bit signed integer between `from` and `to` (inclusive).
- `randomize() -> void`: Sets up a time-based seed for this `RandomNumberGenerator` instance. Unlike the `@GlobalScope` random number generation functions, different `RandomNumberGenerator` instances can use different seeds.
