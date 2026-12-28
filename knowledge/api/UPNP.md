# UPNP (Godot 4.8)

Inherits: `RefCounted`

Universal Plug and Play (UPnP) functions for network device discovery, querying and port forwarding.

## Properties

- `discover_ipv6: bool = false`: If `true`, IPv6 is used for `UPNPDevice` discovery.
- `discover_local_port: int = 0`: If `0`, the local port to use for discovery is chosen automatically by the system. If `1`, discovery will be done from the source port 1900 (same as destination port). Otherwise, the value will be used as the port.
- `discover_multicast_if: String = ""`: Multicast interface to use for discovery. Uses the default multicast interface if empty.

## Methods

- `add_device(device: UPNPDevice) -> void`: Adds the given `UPNPDevice` to the list of discovered devices.
- `add_port_mapping(port: int, port_internal: int = 0, desc: String = "", proto: String = "UDP", duration: int = 0) -> int const`: Adds a mapping to forward the external `port` (between 1 and 65535, although recommended to use port 1024 or above) on the default gateway (see `get_gateway`) to the `port_internal` on the local machine for the given protocol `proto` (either `"TCP"` or `"UDP"`, with UDP being the default). If a port mapping for the given port and protocol combination already exists on that gateway device, this method tries to overwrite it. If that is not desired, you can retrieve the gateway manually with `get_gateway` and call `add_port_mapping` on it, if any. Note that forwarding a well-known port (below 1024) with UPnP may fail depending on the device.
- `clear_devices() -> void`: Clears the list of discovered devices.
- `delete_port_mapping(port: int, proto: String = "UDP") -> int const`: Deletes the port mapping for the given port and protocol combination on the default gateway (see `get_gateway`) if one exists. `port` must be a valid port between 1 and 65535, `proto` can be either `"TCP"` or `"UDP"`. May be refused for mappings pointing to addresses other than this one, for well-known ports (below 1024), or for mappings not added via UPnP. See `UPNPResult` for possible return values.
- `discover(timeout: int = 2000, ttl: int = 2, device_filter: String = "InternetGatewayDevice") -> int`: Discovers local `UPNPDevice`s. Clears the list of previously discovered devices.
- `get_device(index: int) -> UPNPDevice const`: Returns the `UPNPDevice` at the given `index`.
- `get_device_count() -> int const`: Returns the number of discovered `UPNPDevice`s.
- `get_gateway() -> UPNPDevice const`: Returns the default gateway. That is the first discovered `UPNPDevice` that is also a valid IGD (InternetGatewayDevice).
- `query_external_address() -> String const`: Returns the external `IP` address of the default gateway (see `get_gateway`) as string. Returns an empty string on error.
- `remove_device(index: int) -> void`: Removes the device at `index` from the list of discovered devices.
- `set_device(index: int, device: UPNPDevice) -> void`: Sets the device at `index` from the list of discovered devices to `device`.

## Constants

- `UPNP_RESULT_SUCCESS = 0 [UPNPResult]`: UPNP command or discovery was successful.
- `UPNP_RESULT_NOT_AUTHORIZED = 1 [UPNPResult]`: Not authorized to use the command on the `UPNPDevice`. May be returned when the user disabled UPNP on their router.
- `UPNP_RESULT_PORT_MAPPING_NOT_FOUND = 2 [UPNPResult]`: No port mapping was found for the given port, protocol combination on the given `UPNPDevice`.
- `UPNP_RESULT_INCONSISTENT_PARAMETERS = 3 [UPNPResult]`: Inconsistent parameters.
- `UPNP_RESULT_NO_SUCH_ENTRY_IN_ARRAY = 4 [UPNPResult]`: No such entry in array. May be returned if a given port, protocol combination is not found on a `UPNPDevice`.
- `UPNP_RESULT_ACTION_FAILED = 5 [UPNPResult]`: The action failed.
- `UPNP_RESULT_SRC_IP_WILDCARD_NOT_PERMITTED = 6 [UPNPResult]`: The `UPNPDevice` does not allow wildcard values for the source IP address.
- `UPNP_RESULT_EXT_PORT_WILDCARD_NOT_PERMITTED = 7 [UPNPResult]`: The `UPNPDevice` does not allow wildcard values for the external port.
- `UPNP_RESULT_INT_PORT_WILDCARD_NOT_PERMITTED = 8 [UPNPResult]`: The `UPNPDevice` does not allow wildcard values for the internal port.
- `UPNP_RESULT_REMOTE_HOST_MUST_BE_WILDCARD = 9 [UPNPResult]`: The remote host value must be a wildcard.
- `UPNP_RESULT_EXT_PORT_MUST_BE_WILDCARD = 10 [UPNPResult]`: The external port value must be a wildcard.
- `UPNP_RESULT_NO_PORT_MAPS_AVAILABLE = 11 [UPNPResult]`: No port maps are available. May also be returned if port mapping functionality is not available.
- `UPNP_RESULT_CONFLICT_WITH_OTHER_MECHANISM = 12 [UPNPResult]`: Conflict with other mechanism. May be returned instead of `UPNP_RESULT_CONFLICT_WITH_OTHER_MAPPING` if a port mapping conflicts with an existing one.
- `UPNP_RESULT_CONFLICT_WITH_OTHER_MAPPING = 13 [UPNPResult]`: Conflict with an existing port mapping.
- `UPNP_RESULT_SAME_PORT_VALUES_REQUIRED = 14 [UPNPResult]`: External and internal port values must be the same.
- `UPNP_RESULT_ONLY_PERMANENT_LEASE_SUPPORTED = 15 [UPNPResult]`: Only permanent leases are supported. Do not use the `duration` parameter when adding port mappings.
- `UPNP_RESULT_INVALID_GATEWAY = 16 [UPNPResult]`: Invalid gateway.
- `UPNP_RESULT_INVALID_PORT = 17 [UPNPResult]`: Invalid port.
- `UPNP_RESULT_INVALID_PROTOCOL = 18 [UPNPResult]`: Invalid protocol.
- `UPNP_RESULT_INVALID_DURATION = 19 [UPNPResult]`: Invalid duration.
- `UPNP_RESULT_INVALID_ARGS = 20 [UPNPResult]`: Invalid arguments.
- `UPNP_RESULT_INVALID_RESPONSE = 21 [UPNPResult]`: Invalid response.
- `UPNP_RESULT_INVALID_PARAM = 22 [UPNPResult]`: Invalid parameter.
- `UPNP_RESULT_HTTP_ERROR = 23 [UPNPResult]`: HTTP error.
- `UPNP_RESULT_SOCKET_ERROR = 24 [UPNPResult]`: Socket error.
- `UPNP_RESULT_MEM_ALLOC_ERROR = 25 [UPNPResult]`: Error allocating memory.
- `UPNP_RESULT_NO_GATEWAY = 26 [UPNPResult]`: No gateway available. You may need to call `discover` first, or discovery didn't detect any valid IGDs (InternetGatewayDevices).
- `UPNP_RESULT_NO_DEVICES = 27 [UPNPResult]`: No devices available. You may need to call `discover` first, or discovery didn't detect any valid `UPNPDevice`s.
- `UPNP_RESULT_UNKNOWN_ERROR = 28 [UPNPResult]`: Unknown error.
