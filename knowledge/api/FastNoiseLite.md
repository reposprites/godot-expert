# FastNoiseLite (Godot 4.8)

Inherits: `Noise`

Generates noise using the FastNoiseLite library.

## Properties

- `cellular_distance_function: int = 0`: Determines how the distance to the nearest/second-nearest point is computed.
- `cellular_jitter: float = 1.0`: Maximum distance a point can move off of its grid position. Set to `0` for an even grid.
- `cellular_return_type: int = 1`: Return type from cellular noise calculations.
- `domain_warp_amplitude: float = 30.0`: Sets the maximum warp distance from the origin.
- `domain_warp_enabled: bool = false`: If enabled, another FastNoiseLite instance is used to warp the space, resulting in a distortion of the noise.
- `domain_warp_fractal_gain: float = 0.5`: Determines the strength of each subsequent layer of the noise which is used to warp the space.
- `domain_warp_fractal_lacunarity: float = 6.0`: The change in frequency between octaves, also known as "lacunarity", of the fractal noise which warps the space. Increasing this value results in higher octaves, producing noise with finer details and a rougher appearance.
- `domain_warp_fractal_octaves: int = 5`: The number of noise layers that are sampled to get the final value for the fractal noise which warps the space.
- `domain_warp_fractal_type: int = 1`: The method for combining octaves into a fractal which is used to warp the space.
- `domain_warp_frequency: float = 0.05`: Frequency of the noise which warps the space. Low frequency results in smooth noise while high frequency results in rougher, more granular noise.
- `domain_warp_type: int = 0`: The warp algorithm.
- `fractal_gain: float = 0.5`: Determines the strength of each subsequent layer of noise in fractal noise.
- `fractal_lacunarity: float = 2.0`: Frequency multiplier between subsequent octaves. Increasing this value results in higher octaves producing noise with finer details and a rougher appearance.
- `fractal_octaves: int = 5`: The number of noise layers that are sampled to get the final value for fractal noise types.
- `fractal_ping_pong_strength: float = 2.0`: Sets the strength of the fractal ping pong type.
- `fractal_type: int = 1`: The method for combining octaves into a fractal.
- `fractal_weighted_strength: float = 0.0`: Higher weighting means higher octaves have less impact if lower octaves have a large impact.
- `frequency: float = 0.01`: The frequency for all noise types. Low frequency results in smooth noise while high frequency results in rougher, more granular noise.
- `noise_type: int = 1`: The noise algorithm used.
- `offset: Vector3 = Vector3(0, 0, 0)`: Translate the noise input coordinates by the given `Vector3`.
- `seed: int = 0`: The random number seed for all noise types.

## Constants

- `TYPE_VALUE = 5 [NoiseType]`: A lattice of points are assigned random values then interpolated based on neighboring values.
- `TYPE_VALUE_CUBIC = 4 [NoiseType]`: Similar to value noise (`TYPE_VALUE`), but slower. Has more variance in peaks and valleys.
- `TYPE_PERLIN = 3 [NoiseType]`: A lattice of random gradients. Their dot products are interpolated to obtain values in between the lattices.
- `TYPE_CELLULAR = 2 [NoiseType]`: Cellular includes both Worley noise and Voronoi diagrams which creates various regions of the same value.
- `TYPE_SIMPLEX = 0 [NoiseType]`: As opposed to `TYPE_PERLIN`, gradients exist in a simplex lattice rather than a grid lattice, avoiding directional artifacts. Internally uses FastNoiseLite's OpenSimplex2 noise type.
- `TYPE_SIMPLEX_SMOOTH = 1 [NoiseType]`: Modified, higher quality version of `TYPE_SIMPLEX`, but slower. Internally uses FastNoiseLite's OpenSimplex2S noise type.
- `FRACTAL_NONE = 0 [FractalType]`: No fractal noise.
- `FRACTAL_FBM = 1 [FractalType]`: Method using Fractional Brownian Motion to combine octaves into a fractal.
- `FRACTAL_RIDGED = 2 [FractalType]`: Method of combining octaves into a fractal resulting in a "ridged" look.
- `FRACTAL_PING_PONG = 3 [FractalType]`: Method of combining octaves into a fractal with a ping pong effect.
- `DISTANCE_EUCLIDEAN = 0 [CellularDistanceFunction]`: Euclidean distance to the nearest point.
- `DISTANCE_EUCLIDEAN_SQUARED = 1 [CellularDistanceFunction]`: Squared Euclidean distance to the nearest point.
- `DISTANCE_MANHATTAN = 2 [CellularDistanceFunction]`: Manhattan distance (taxicab metric) to the nearest point.
- `DISTANCE_HYBRID = 3 [CellularDistanceFunction]`: Blend of `DISTANCE_EUCLIDEAN` and `DISTANCE_MANHATTAN` to give curved cell boundaries.
- `RETURN_CELL_VALUE = 0 [CellularReturnType]`: The cellular distance function will return the same value for all points within a cell.
- `RETURN_DISTANCE = 1 [CellularReturnType]`: The cellular distance function will return a value determined by the distance to the nearest point.
- `RETURN_DISTANCE2 = 2 [CellularReturnType]`: The cellular distance function returns the distance to the second-nearest point.
- `RETURN_DISTANCE2_ADD = 3 [CellularReturnType]`: The distance to the nearest point is added to the distance to the second-nearest point.
- `RETURN_DISTANCE2_SUB = 4 [CellularReturnType]`: The distance to the nearest point is subtracted from the distance to the second-nearest point.
- `RETURN_DISTANCE2_MUL = 5 [CellularReturnType]`: The distance to the nearest point is multiplied with the distance to the second-nearest point.
- `RETURN_DISTANCE2_DIV = 6 [CellularReturnType]`: The distance to the nearest point is divided by the distance to the second-nearest point.
- `DOMAIN_WARP_SIMPLEX = 0 [DomainWarpType]`: The domain is warped using the simplex noise algorithm.
- `DOMAIN_WARP_SIMPLEX_REDUCED = 1 [DomainWarpType]`: The domain is warped using a simplified version of the simplex noise algorithm.
- `DOMAIN_WARP_BASIC_GRID = 2 [DomainWarpType]`: The domain is warped using a simple noise grid (not as smooth as the other methods, but more performant).
- `DOMAIN_WARP_FRACTAL_NONE = 0 [DomainWarpFractalType]`: No fractal noise for warping the space.
- `DOMAIN_WARP_FRACTAL_PROGRESSIVE = 1 [DomainWarpFractalType]`: Warping the space progressively, octave for octave, resulting in a more "liquified" distortion.
- `DOMAIN_WARP_FRACTAL_INDEPENDENT = 2 [DomainWarpFractalType]`: Warping the space independently for each octave, resulting in a more chaotic distortion.
