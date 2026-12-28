# RDFramebufferPass (Godot 4.8)

Inherits: `RefCounted`

Framebuffer pass attachment description (used by `RenderingDevice`).

## Properties

- `color_attachments: PackedInt32Array = PackedInt32Array()`: Color attachments in order starting from 0. If this attachment is not used by the shader, pass ATTACHMENT_UNUSED to skip.
- `depth_attachment: int = -1`: Depth attachment. ATTACHMENT_UNUSED should be used if no depth buffer is required for this pass.
- `input_attachments: PackedInt32Array = PackedInt32Array()`: Used for multipass framebuffers (more than one render pass). Converts an attachment to an input. Make sure to also supply it properly in the `RDUniform` for the uniform set.
- `preserve_attachments: PackedInt32Array = PackedInt32Array()`: Attachments to preserve in this pass (otherwise they are erased).
- `resolve_attachments: PackedInt32Array = PackedInt32Array()`: If the color attachments are multisampled, non-multisampled resolve attachments can be provided.

## Constants

- `ATTACHMENT_UNUSED = -1`: Attachment is unused.
