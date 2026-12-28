# VisualShaderNodeDerivativeFunc (Godot 4.8)

Inherits: `VisualShaderNode`

Calculates a derivative within the visual shader graph.

## Properties

- `function: int = 0`: A derivative function type.
- `op_type: int = 0`: A type of operands and returned value.
- `precision: int = 0`: Sets the level of precision to use for the derivative function. When using the Compatibility renderer, this setting has no effect.

## Constants

- `OP_TYPE_SCALAR = 0 [OpType]`: A floating-point scalar.
- `OP_TYPE_VECTOR_2D = 1 [OpType]`: A 2D vector type.
- `OP_TYPE_VECTOR_3D = 2 [OpType]`: A 3D vector type.
- `OP_TYPE_VECTOR_4D = 3 [OpType]`: A 4D vector type.
- `OP_TYPE_MAX = 4 [OpType]`: Represents the size of the `OpType` enum.
- `FUNC_SUM = 0 [Function]`: Sum of absolute derivative in `x` and `y`.
- `FUNC_X = 1 [Function]`: Derivative in `x` using local differencing.
- `FUNC_Y = 2 [Function]`: Derivative in `y` using local differencing.
- `FUNC_MAX = 3 [Function]`: Represents the size of the `Function` enum.
- `PRECISION_NONE = 0 [Precision]`: No precision is specified, the GPU driver is allowed to use whatever level of precision it chooses. This is the default option and is equivalent to using `dFdx()` or `dFdy()` in text shaders.
- `PRECISION_COARSE = 1 [Precision]`: The derivative will be calculated using the current fragment's neighbors (which may not include the current fragment). This tends to be faster than using `PRECISION_FINE`, but may not be suitable when more precision is needed. This is equivalent to using `dFdxCoarse()` or `dFdyCoarse()` in text shaders.
- `PRECISION_FINE = 2 [Precision]`: The derivative will be calculated using the current fragment and its immediate neighbors. This tends to be slower than using `PRECISION_COARSE`, but may be necessary when more precision is needed. This is equivalent to using `dFdxFine()` or `dFdyFine()` in text shaders.
- `PRECISION_MAX = 3 [Precision]`: Represents the size of the `Precision` enum.
