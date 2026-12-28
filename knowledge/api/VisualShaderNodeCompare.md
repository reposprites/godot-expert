# VisualShaderNodeCompare (Godot 4.8)

Inherits: `VisualShaderNode`

A comparison function for common types within the visual shader graph.

## Properties

- `condition: int = 0`: Extra condition which is applied if `type` is set to `CTYPE_VECTOR_3D`.
- `function: int = 0`: A comparison function.
- `type: int = 0`: The type to be used in the comparison.

## Constants

- `CTYPE_SCALAR = 0 [ComparisonType]`: A floating-point scalar.
- `CTYPE_SCALAR_INT = 1 [ComparisonType]`: An integer scalar.
- `CTYPE_SCALAR_UINT = 2 [ComparisonType]`: An unsigned integer scalar.
- `CTYPE_VECTOR_2D = 3 [ComparisonType]`: A 2D vector type.
- `CTYPE_VECTOR_3D = 4 [ComparisonType]`: A 3D vector type.
- `CTYPE_VECTOR_4D = 5 [ComparisonType]`: A 4D vector type.
- `CTYPE_BOOLEAN = 6 [ComparisonType]`: A boolean type.
- `CTYPE_TRANSFORM = 7 [ComparisonType]`: A transform (`mat4`) type.
- `CTYPE_MAX = 8 [ComparisonType]`: Represents the size of the `ComparisonType` enum.
- `FUNC_EQUAL = 0 [Function]`: Comparison for equality (`a == b`).
- `FUNC_NOT_EQUAL = 1 [Function]`: Comparison for inequality (`a != b`).
- `FUNC_GREATER_THAN = 2 [Function]`: Comparison for greater than (`a > b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.
- `FUNC_GREATER_THAN_EQUAL = 3 [Function]`: Comparison for greater than or equal (`a >= b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.
- `FUNC_LESS_THAN = 4 [Function]`: Comparison for less than (`a < b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.
- `FUNC_LESS_THAN_EQUAL = 5 [Function]`: Comparison for less than or equal (`a <= b`). Cannot be used if `type` set to `CTYPE_BOOLEAN` or `CTYPE_TRANSFORM`.
- `FUNC_MAX = 6 [Function]`: Represents the size of the `Function` enum.
- `COND_ALL = 0 [Condition]`: The result will be `true` if all components in the vector satisfy the comparison condition.
- `COND_ANY = 1 [Condition]`: The result will be `true` if any component in the vector satisfies the comparison condition.
- `COND_MAX = 2 [Condition]`: Represents the size of the `Condition` enum.
