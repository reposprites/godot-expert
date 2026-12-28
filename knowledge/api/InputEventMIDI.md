# InputEventMIDI (Godot 4.8)

Inherits: `InputEvent`

Represents a MIDI message from a MIDI device, such as a musical keyboard.

## Properties

- `channel: int = 0`: The MIDI channel of this message, ranging from `0` to `15`. MIDI channel `9` is reserved for percussion instruments.
- `controller_number: int = 0`: The unique number of the controller, if `message` is `MIDI_MESSAGE_CONTROL_CHANGE`, otherwise this is `0`. This value can be used to identify sliders for volume, balance, and panning, as well as switches and pedals on the MIDI device. See the `General MIDI specification` for a small list.
- `controller_value: int = 0`: The value applied to the controller. If `message` is `MIDI_MESSAGE_CONTROL_CHANGE`, this value ranges from `0` to `127`, otherwise it is `0`. See also `controller_value`.
- `instrument: int = 0`: The instrument (also called `program` or `preset`) used on this MIDI message. This value ranges from `0` to `127`.
- `message: int = 0`: Represents the type of MIDI message (see the `MIDIMessage` enum).
- `pitch: int = 0`: The pitch index number of this MIDI message. This value ranges from `0` to `127`.
- `pressure: int = 0`: The strength of the key being pressed. This value ranges from `0` to `127`.
- `velocity: int = 0`: The velocity of the MIDI message. This value ranges from `0` to `127`. For a musical keyboard, this corresponds to how quickly the key was pressed, and is rarely above `110` in practice.
