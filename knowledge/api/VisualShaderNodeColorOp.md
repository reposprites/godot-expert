# VisualShaderNodeColorOp (Godot 4.8)

Inherits: `VisualShaderNode`

A `Color` operator to be used within the visual shader graph.

## Properties

- `operator: int = 0`: An operator to be applied to the inputs.

## Constants

- `OP_SCREEN = 0 [Operator]`: Produce a screen effect with the following formula:
- `OP_DIFFERENCE = 1 [Operator]`: Produce a difference effect with the following formula:
- `OP_DARKEN = 2 [Operator]`: Produce a darken effect with the following formula:
- `OP_LIGHTEN = 3 [Operator]`: Produce a lighten effect with the following formula:
- `OP_OVERLAY = 4 [Operator]`: Produce an overlay effect with the following formula:
- `OP_DODGE = 5 [Operator]`: Produce a dodge effect with the following formula:
- `OP_BURN = 6 [Operator]`: Produce a burn effect with the following formula:
- `OP_SOFT_LIGHT = 7 [Operator]`: Produce a soft light effect with the following formula:
- `OP_HARD_LIGHT = 8 [Operator]`: Produce a hard light effect with the following formula:
- `OP_MAX = 9 [Operator]`: Represents the size of the `Operator` enum.
