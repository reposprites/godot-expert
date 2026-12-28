# XMLParser (Godot 4.8)

Inherits: `RefCounted`

Provides a low-level interface for creating parsers for XML files.

## Methods

- `get_attribute_count() -> int const`: Returns the number of attributes in the currently parsed element.
- `get_attribute_name(idx: int) -> String const`: Returns the name of an attribute of the currently parsed element, specified by the `idx` index.
- `get_attribute_value(idx: int) -> String const`: Returns the value of an attribute of the currently parsed element, specified by the `idx` index.
- `get_current_line() -> int const`: Returns the current line in the parsed file, counting from 0.
- `get_named_attribute_value(name: String) -> String const`: Returns the value of an attribute of the currently parsed element, specified by its `name`. This method will raise an error if the element has no such attribute.
- `get_named_attribute_value_safe(name: String) -> String const`: Returns the value of an attribute of the currently parsed element, specified by its `name`. This method will return an empty string if the element has no such attribute.
- `get_node_data() -> String const`: Returns the contents of a text node. This method will raise an error if the current parsed node is of any other type.
- `get_node_name() -> String const`: Returns the name of a node. This method will raise an error if the currently parsed node is a text node.
- `get_node_offset() -> int const`: Returns the byte offset of the currently parsed node since the beginning of the file or buffer. This is usually equivalent to the number of characters before the read position.
- `get_node_type() -> int`: Returns the type of the current node. Compare with `NodeType` constants.
- `has_attribute(name: String) -> bool const`: Returns `true` if the currently parsed element has an attribute with the `name`.
- `is_empty() -> bool const`: Returns `true` if the currently parsed element is empty, e.g. `<element />`.
- `open(file: String) -> int`: Opens an XML `file` for parsing. This method returns an error code.
- `open_buffer(buffer: PackedByteArray) -> int`: Opens an XML raw `buffer` for parsing. This method returns an error code.
- `read() -> int`: Parses the next node in the file. This method returns an error code.
- `seek(position: int) -> int`: Moves the buffer cursor to a certain offset (since the beginning) and reads the next node there. This method returns an error code.
- `skip_section() -> void`: Skips the current section. If the currently parsed node contains more inner nodes, they will be ignored and the cursor will go to the closing of the current element.

## Constants

- `NODE_NONE = 0 [NodeType]`: There's no node (no file or buffer opened).
- `NODE_ELEMENT = 1 [NodeType]`: An element node type, also known as a tag, e.g. `<title>`.
- `NODE_ELEMENT_END = 2 [NodeType]`: An end of element node type, e.g. `</title>`.
- `NODE_TEXT = 3 [NodeType]`: A text node type, i.e. text that is not inside an element. This includes whitespace.
- `NODE_COMMENT = 4 [NodeType]`: A comment node type, e.g. `<!--A comment-->`.
- `NODE_CDATA = 5 [NodeType]`: A node type for CDATA (Character Data) sections, e.g. `<![CDATA[CDATA section]]>`.
- `NODE_UNKNOWN = 6 [NodeType]`: An unknown node type.
