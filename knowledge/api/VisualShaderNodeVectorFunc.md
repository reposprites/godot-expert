# VisualShaderNodeVectorFunc (Godot 4.8)

Inherits: `VisualShaderNodeVectorBase`

A vector function to be used within the visual shader graph.

## Properties

- `function: int = 0`: The function to be performed.

## Constants

- `FUNC_NORMALIZE = 0 [Function]`: Normalizes the vector so that it has a length of `1` but points in the same direction.
- `FUNC_SATURATE = 1 [Function]`: Clamps the value between `0.0` and `1.0`.
- `FUNC_NEGATE = 2 [Function]`: Returns the opposite value of the parameter.
- `FUNC_RECIPROCAL = 3 [Function]`: Returns `1/vector`.
- `FUNC_ABS = 4 [Function]`: Returns the absolute value of the parameter.
- `FUNC_ACOS = 5 [Function]`: Returns the arc-cosine of the parameter.
- `FUNC_ACOSH = 6 [Function]`: Returns the inverse hyperbolic cosine of the parameter.
- `FUNC_ASIN = 7 [Function]`: Returns the arc-sine of the parameter.
- `FUNC_ASINH = 8 [Function]`: Returns the inverse hyperbolic sine of the parameter.
- `FUNC_ATAN = 9 [Function]`: Returns the arc-tangent of the parameter.
- `FUNC_ATANH = 10 [Function]`: Returns the inverse hyperbolic tangent of the parameter.
- `FUNC_CEIL = 11 [Function]`: Finds the nearest integer that is greater than or equal to the parameter.
- `FUNC_COS = 12 [Function]`: Returns the cosine of the parameter.
- `FUNC_COSH = 13 [Function]`: Returns the hyperbolic cosine of the parameter.
- `FUNC_DEGREES = 14 [Function]`: Converts a quantity in radians to degrees.
- `FUNC_EXP = 15 [Function]`: Base-e Exponential.
- `FUNC_EXP2 = 16 [Function]`: Base-2 Exponential.
- `FUNC_FLOOR = 17 [Function]`: Finds the nearest integer less than or equal to the parameter.
- `FUNC_FRACT = 18 [Function]`: Computes the fractional part of the argument.
- `FUNC_INVERSE_SQRT = 19 [Function]`: Returns the inverse of the square root of the parameter.
- `FUNC_LOG = 20 [Function]`: Natural logarithm.
- `FUNC_LOG2 = 21 [Function]`: Base-2 logarithm.
- `FUNC_RADIANS = 22 [Function]`: Converts a quantity in degrees to radians.
- `FUNC_ROUND = 23 [Function]`: Finds the nearest integer to the parameter.
- `FUNC_ROUNDEVEN = 24 [Function]`: Finds the nearest even integer to the parameter.
- `FUNC_SIGN = 25 [Function]`: Extracts the sign of the parameter, i.e. returns `-1` if the parameter is negative, `1` if it's positive and `0` otherwise.
- `FUNC_SIN = 26 [Function]`: Returns the sine of the parameter.
- `FUNC_SINH = 27 [Function]`: Returns the hyperbolic sine of the parameter.
- `FUNC_SQRT = 28 [Function]`: Returns the square root of the parameter.
- `FUNC_TAN = 29 [Function]`: Returns the tangent of the parameter.
- `FUNC_TANH = 30 [Function]`: Returns the hyperbolic tangent of the parameter.
- `FUNC_TRUNC = 31 [Function]`: Returns a value equal to the nearest integer to the parameter whose absolute value is not larger than the absolute value of the parameter.
- `FUNC_ONEMINUS = 32 [Function]`: Returns `1.0 - vector`.
- `FUNC_MAX = 33 [Function]`: Represents the size of the `Function` enum.
