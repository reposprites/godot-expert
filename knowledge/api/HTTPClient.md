# HTTPClient (Godot 4.8)

Inherits: `RefCounted`

Low-level hyper-text transfer protocol client.

## Properties

- `blocking_mode_enabled: bool = false`: If `true`, execution will block until all data is read from the response.
- `connection: StreamPeer`: The connection to use for this client.
- `read_chunk_size: int = 65536`: The size of the buffer used and maximum bytes to read per iteration. See `read_response_body_chunk`.

## Methods

- `close() -> void`: Closes the current connection, allowing reuse of this `HTTPClient`.
- `connect_to_host(host: String, port: int = -1, tls_options: TLSOptions = null) -> int`: Connects to a host. This needs to be done before any requests are sent.
- `get_response_body_length() -> int const`: Returns the response's body length.
- `get_response_code() -> int const`: Returns the response's HTTP status code.
- `get_response_headers() -> PackedStringArray`: Returns the response headers.
- `get_response_headers_as_dictionary() -> Dictionary`: Returns all response headers as a `Dictionary`. Each entry is composed by the header name, and a `String` containing the values separated by `"; "`. The casing is kept the same as the headers were received.
- `get_status() -> int const`: Returns a `Status` constant. Need to call `poll` in order to get status updates.
- `has_response() -> bool const`: If `true`, this `HTTPClient` has a response available.
- `is_response_chunked() -> bool const`: If `true`, this `HTTPClient` has a response that is chunked.
- `poll() -> int`: This needs to be called in order to have any request processed. Check results with `get_status`.
- `query_string_from_dict(fields: Dictionary) -> String`: Generates a GET/POST application/x-www-form-urlencoded style query string from a provided dictionary, e.g.:
- `read_response_body_chunk() -> PackedByteArray`: Reads one chunk from the response.
- `request(method: int, url: String, headers: PackedStringArray, body: String = "") -> int`: Sends an HTTP request to the connected host with the given `method`.
- `request_raw(method: int, url: String, headers: PackedStringArray, body: PackedByteArray) -> int`: Sends a raw HTTP request to the connected host with the given `method`.
- `set_http_proxy(host: String, port: int) -> void`: Sets the proxy server for HTTP requests.
- `set_https_proxy(host: String, port: int) -> void`: Sets the proxy server for HTTPS requests.

## Constants

- `METHOD_GET = 0 [Method]`: HTTP GET method. The GET method requests a representation of the specified resource. Requests using GET should only retrieve data.
- `METHOD_HEAD = 1 [Method]`: HTTP HEAD method. The HEAD method asks for a response identical to that of a GET request, but without the response body. This is useful to request metadata like HTTP headers or to check if a resource exists.
- `METHOD_POST = 2 [Method]`: HTTP POST method. The POST method is used to submit an entity to the specified resource, often causing a change in state or side effects on the server. This is often used for forms and submitting data or uploading files.
- `METHOD_PUT = 3 [Method]`: HTTP PUT method. The PUT method asks to replace all current representations of the target resource with the request payload. (You can think of POST as "create or update" and PUT as "update", although many services tend to not make a clear distinction or change their meaning).
- `METHOD_DELETE = 4 [Method]`: HTTP DELETE method. The DELETE method requests to delete the specified resource.
- `METHOD_OPTIONS = 5 [Method]`: HTTP OPTIONS method. The OPTIONS method asks for a description of the communication options for the target resource. Rarely used.
- `METHOD_TRACE = 6 [Method]`: HTTP TRACE method. The TRACE method performs a message loop-back test along the path to the target resource. Returns the entire HTTP request received in the response body. Rarely used.
- `METHOD_CONNECT = 7 [Method]`: HTTP CONNECT method. The CONNECT method establishes a tunnel to the server identified by the target resource. Rarely used.
- `METHOD_PATCH = 8 [Method]`: HTTP PATCH method. The PATCH method is used to apply partial modifications to a resource.
- `METHOD_MAX = 9 [Method]`: Represents the size of the `Method` enum.
- `STATUS_DISCONNECTED = 0 [Status]`: Status: Disconnected from the server.
- `STATUS_RESOLVING = 1 [Status]`: Status: Currently resolving the hostname for the given URL into an IP.
- `STATUS_CANT_RESOLVE = 2 [Status]`: Status: DNS failure: Can't resolve the hostname for the given URL.
- `STATUS_CONNECTING = 3 [Status]`: Status: Currently connecting to server.
- `STATUS_CANT_CONNECT = 4 [Status]`: Status: Can't connect to the server.
- `STATUS_CONNECTED = 5 [Status]`: Status: Connection established.
- `STATUS_REQUESTING = 6 [Status]`: Status: Currently sending request.
- `STATUS_BODY = 7 [Status]`: Status: HTTP body received.
- `STATUS_CONNECTION_ERROR = 8 [Status]`: Status: Error in HTTP connection.
- `STATUS_TLS_HANDSHAKE_ERROR = 9 [Status]`: Status: Error in TLS handshake.
- `RESPONSE_CONTINUE = 100 [ResponseCode]`: HTTP status code `100 Continue`. Interim response that indicates everything so far is OK and that the client should continue with the request (or ignore this status if already finished).
- `RESPONSE_SWITCHING_PROTOCOLS = 101 [ResponseCode]`: HTTP status code `101 Switching Protocol`. Sent in response to an `Upgrade` request header by the client. Indicates the protocol the server is switching to.
- `RESPONSE_PROCESSING = 102 [ResponseCode]`: HTTP status code `102 Processing` (WebDAV). Indicates that the server has received and is processing the request, but no response is available yet.
- `RESPONSE_OK = 200 [ResponseCode]`: HTTP status code `200 OK`. The request has succeeded. Default response for successful requests. Meaning varies depending on the request:
- `RESPONSE_CREATED = 201 [ResponseCode]`: HTTP status code `201 Created`. The request has succeeded and a new resource has been created as a result of it. This is typically the response sent after a PUT request.
- `RESPONSE_ACCEPTED = 202 [ResponseCode]`: HTTP status code `202 Accepted`. The request has been received but not yet acted upon. It is non-committal, meaning that there is no way in HTTP to later send an asynchronous response indicating the outcome of processing the request. It is intended for cases where another process or server handles the request, or for batch processing.
- `RESPONSE_NON_AUTHORITATIVE_INFORMATION = 203 [ResponseCode]`: HTTP status code `203 Non-Authoritative Information`. This response code means returned meta-information set is not exact set as available from the origin server, but collected from a local or a third party copy. Except this condition, 200 OK response should be preferred instead of this response.
- `RESPONSE_NO_CONTENT = 204 [ResponseCode]`: HTTP status code `204 No Content`. There is no content to send for this request, but the headers may be useful. The user-agent may update its cached headers for this resource with the new ones.
- `RESPONSE_RESET_CONTENT = 205 [ResponseCode]`: HTTP status code `205 Reset Content`. The server has fulfilled the request and desires that the client resets the "document view" that caused the request to be sent to its original state as received from the origin server.
- `RESPONSE_PARTIAL_CONTENT = 206 [ResponseCode]`: HTTP status code `206 Partial Content`. This response code is used because of a range header sent by the client to separate download into multiple streams.
- `RESPONSE_MULTI_STATUS = 207 [ResponseCode]`: HTTP status code `207 Multi-Status` (WebDAV). A Multi-Status response conveys information about multiple resources in situations where multiple status codes might be appropriate.
- `RESPONSE_ALREADY_REPORTED = 208 [ResponseCode]`: HTTP status code `208 Already Reported` (WebDAV). Used inside a DAV: propstat response element to avoid enumerating the internal members of multiple bindings to the same collection repeatedly.
- `RESPONSE_IM_USED = 226 [ResponseCode]`: HTTP status code `226 IM Used` (WebDAV). The server has fulfilled a GET request for the resource, and the response is a representation of the result of one or more instance-manipulations applied to the current instance.
- `RESPONSE_MULTIPLE_CHOICES = 300 [ResponseCode]`: HTTP status code `300 Multiple Choice`. The request has more than one possible responses and there is no standardized way to choose one of the responses. User-agent or user should choose one of them.
- `RESPONSE_MOVED_PERMANENTLY = 301 [ResponseCode]`: HTTP status code `301 Moved Permanently`. Redirection. This response code means the URI of requested resource has been changed. The new URI is usually included in the response.
- `RESPONSE_FOUND = 302 [ResponseCode]`: HTTP status code `302 Found`. Temporary redirection. This response code means the URI of requested resource has been changed temporarily. New changes in the URI might be made in the future. Therefore, this same URI should be used by the client in future requests.
- `RESPONSE_SEE_OTHER = 303 [ResponseCode]`: HTTP status code `303 See Other`. The server is redirecting the user agent to a different resource, as indicated by a URI in the Location header field, which is intended to provide an indirect response to the original request.
- `RESPONSE_NOT_MODIFIED = 304 [ResponseCode]`: HTTP status code `304 Not Modified`. A conditional GET or HEAD request has been received and would have resulted in a 200 OK response if it were not for the fact that the condition evaluated to `false`.
- `RESPONSE_USE_PROXY = 305 [ResponseCode]` **deprecated** Many clients ignore this response code for security reasons. It is also deprecated by the HTTP standard.: HTTP status code `305 Use Proxy`.
- `RESPONSE_SWITCH_PROXY = 306 [ResponseCode]` **deprecated** Many clients ignore this response code for security reasons. It is also deprecated by the HTTP standard.: HTTP status code `306 Switch Proxy`.
- `RESPONSE_TEMPORARY_REDIRECT = 307 [ResponseCode]`: HTTP status code `307 Temporary Redirect`. The target resource resides temporarily under a different URI and the user agent MUST NOT change the request method if it performs an automatic redirection to that URI.
- `RESPONSE_PERMANENT_REDIRECT = 308 [ResponseCode]`: HTTP status code `308 Permanent Redirect`. The target resource has been assigned a new permanent URI and any future references to this resource ought to use one of the enclosed URIs.
- `RESPONSE_BAD_REQUEST = 400 [ResponseCode]`: HTTP status code `400 Bad Request`. The request was invalid. The server cannot or will not process the request due to something that is perceived to be a client error (e.g., malformed request syntax, invalid request message framing, invalid request contents, or deceptive request routing).
- `RESPONSE_UNAUTHORIZED = 401 [ResponseCode]`: HTTP status code `401 Unauthorized`. Credentials required. The request has not been applied because it lacks valid authentication credentials for the target resource.
- `RESPONSE_PAYMENT_REQUIRED = 402 [ResponseCode]`: HTTP status code `402 Payment Required`. This response code is reserved for future use. Initial aim for creating this code was using it for digital payment systems, however this is not currently used.
- `RESPONSE_FORBIDDEN = 403 [ResponseCode]`: HTTP status code `403 Forbidden`. The client does not have access rights to the content, i.e. they are unauthorized, so server is rejecting to give proper response. Unlike `401`, the client's identity is known to the server.
- `RESPONSE_NOT_FOUND = 404 [ResponseCode]`: HTTP status code `404 Not Found`. The server can not find requested resource. Either the URL is not recognized or the endpoint is valid but the resource itself does not exist. May also be sent instead of 403 to hide existence of a resource if the client is not authorized.
- `RESPONSE_METHOD_NOT_ALLOWED = 405 [ResponseCode]`: HTTP status code `405 Method Not Allowed`. The request's HTTP method is known by the server but has been disabled and cannot be used. For example, an API may forbid DELETE-ing a resource. The two mandatory methods, GET and HEAD, must never be disabled and should not return this error code.
- `RESPONSE_NOT_ACCEPTABLE = 406 [ResponseCode]`: HTTP status code `406 Not Acceptable`. The target resource does not have a current representation that would be acceptable to the user agent, according to the proactive negotiation header fields received in the request. Used when negotiation content.
- `RESPONSE_PROXY_AUTHENTICATION_REQUIRED = 407 [ResponseCode]`: HTTP status code `407 Proxy Authentication Required`. Similar to 401 Unauthorized, but it indicates that the client needs to authenticate itself in order to use a proxy.
- `RESPONSE_REQUEST_TIMEOUT = 408 [ResponseCode]`: HTTP status code `408 Request Timeout`. The server did not receive a complete request message within the time that it was prepared to wait.
- `RESPONSE_CONFLICT = 409 [ResponseCode]`: HTTP status code `409 Conflict`. The request could not be completed due to a conflict with the current state of the target resource. This code is used in situations where the user might be able to resolve the conflict and resubmit the request.
- `RESPONSE_GONE = 410 [ResponseCode]`: HTTP status code `410 Gone`. The target resource is no longer available at the origin server and this condition is likely permanent.
- `RESPONSE_LENGTH_REQUIRED = 411 [ResponseCode]`: HTTP status code `411 Length Required`. The server refuses to accept the request without a defined Content-Length header.
- `RESPONSE_PRECONDITION_FAILED = 412 [ResponseCode]`: HTTP status code `412 Precondition Failed`. One or more conditions given in the request header fields evaluated to `false` when tested on the server.
- `RESPONSE_REQUEST_ENTITY_TOO_LARGE = 413 [ResponseCode]`: HTTP status code `413 Entity Too Large`. The server is refusing to process a request because the request payload is larger than the server is willing or able to process.
- `RESPONSE_REQUEST_URI_TOO_LONG = 414 [ResponseCode]`: HTTP status code `414 Request-URI Too Long`. The server is refusing to service the request because the request-target is longer than the server is willing to interpret.
- `RESPONSE_UNSUPPORTED_MEDIA_TYPE = 415 [ResponseCode]`: HTTP status code `415 Unsupported Media Type`. The origin server is refusing to service the request because the payload is in a format not supported by this method on the target resource.
- `RESPONSE_REQUESTED_RANGE_NOT_SATISFIABLE = 416 [ResponseCode]`: HTTP status code `416 Requested Range Not Satisfiable`. None of the ranges in the request's Range header field overlap the current extent of the selected resource or the set of ranges requested has been rejected due to invalid ranges or an excessive request of small or overlapping ranges.
- `RESPONSE_EXPECTATION_FAILED = 417 [ResponseCode]`: HTTP status code `417 Expectation Failed`. The expectation given in the request's Expect header field could not be met by at least one of the inbound servers.
- `RESPONSE_IM_A_TEAPOT = 418 [ResponseCode]`: HTTP status code `418 I'm A Teapot`. Any attempt to brew coffee with a teapot should result in the error code "418 I'm a teapot". The resulting entity body MAY be short and stout.
- `RESPONSE_MISDIRECTED_REQUEST = 421 [ResponseCode]`: HTTP status code `421 Misdirected Request`. The request was directed at a server that is not able to produce a response. This can be sent by a server that is not configured to produce responses for the combination of scheme and authority that are included in the request URI.
- `RESPONSE_UNPROCESSABLE_ENTITY = 422 [ResponseCode]`: HTTP status code `422 Unprocessable Entity` (WebDAV). The server understands the content type of the request entity (hence a 415 Unsupported Media Type status code is inappropriate), and the syntax of the request entity is correct (thus a 400 Bad Request status code is inappropriate) but was unable to process the contained instructions.
- `RESPONSE_LOCKED = 423 [ResponseCode]`: HTTP status code `423 Locked` (WebDAV). The source or destination resource of a method is locked.
- `RESPONSE_FAILED_DEPENDENCY = 424 [ResponseCode]`: HTTP status code `424 Failed Dependency` (WebDAV). The method could not be performed on the resource because the requested action depended on another action and that action failed.
- `RESPONSE_UPGRADE_REQUIRED = 426 [ResponseCode]`: HTTP status code `426 Upgrade Required`. The server refuses to perform the request using the current protocol but might be willing to do so after the client upgrades to a different protocol.
- `RESPONSE_PRECONDITION_REQUIRED = 428 [ResponseCode]`: HTTP status code `428 Precondition Required`. The origin server requires the request to be conditional.
- `RESPONSE_TOO_MANY_REQUESTS = 429 [ResponseCode]`: HTTP status code `429 Too Many Requests`. The user has sent too many requests in a given amount of time (see "rate limiting"). Back off and increase time between requests or try again later.
- `RESPONSE_REQUEST_HEADER_FIELDS_TOO_LARGE = 431 [ResponseCode]`: HTTP status code `431 Request Header Fields Too Large`. The server is unwilling to process the request because its header fields are too large. The request MAY be resubmitted after reducing the size of the request header fields.
- `RESPONSE_UNAVAILABLE_FOR_LEGAL_REASONS = 451 [ResponseCode]`: HTTP status code `451 Response Unavailable For Legal Reasons`. The server is denying access to the resource as a consequence of a legal demand.
- `RESPONSE_INTERNAL_SERVER_ERROR = 500 [ResponseCode]`: HTTP status code `500 Internal Server Error`. The server encountered an unexpected condition that prevented it from fulfilling the request.
- `RESPONSE_NOT_IMPLEMENTED = 501 [ResponseCode]`: HTTP status code `501 Not Implemented`. The server does not support the functionality required to fulfill the request.
- `RESPONSE_BAD_GATEWAY = 502 [ResponseCode]`: HTTP status code `502 Bad Gateway`. The server, while acting as a gateway or proxy, received an invalid response from an inbound server it accessed while attempting to fulfill the request. Usually returned by load balancers or proxies.
- `RESPONSE_SERVICE_UNAVAILABLE = 503 [ResponseCode]`: HTTP status code `503 Service Unavailable`. The server is currently unable to handle the request due to a temporary overload or scheduled maintenance, which will likely be alleviated after some delay. Try again later.
- `RESPONSE_GATEWAY_TIMEOUT = 504 [ResponseCode]`: HTTP status code `504 Gateway Timeout`. The server, while acting as a gateway or proxy, did not receive a timely response from an upstream server it needed to access in order to complete the request. Usually returned by load balancers or proxies.
- `RESPONSE_HTTP_VERSION_NOT_SUPPORTED = 505 [ResponseCode]`: HTTP status code `505 HTTP Version Not Supported`. The server does not support, or refuses to support, the major version of HTTP that was used in the request message.
- `RESPONSE_VARIANT_ALSO_NEGOTIATES = 506 [ResponseCode]`: HTTP status code `506 Variant Also Negotiates`. The server has an internal configuration error: the chosen variant resource is configured to engage in transparent content negotiation itself, and is therefore not a proper end point in the negotiation process.
- `RESPONSE_INSUFFICIENT_STORAGE = 507 [ResponseCode]`: HTTP status code `507 Insufficient Storage`. The method could not be performed on the resource because the server is unable to store the representation needed to successfully complete the request.
- `RESPONSE_LOOP_DETECTED = 508 [ResponseCode]`: HTTP status code `508 Loop Detected`. The server terminated an operation because it encountered an infinite loop while processing a request with "Depth: infinity". This status indicates that the entire operation failed.
- `RESPONSE_NOT_EXTENDED = 510 [ResponseCode]`: HTTP status code `510 Not Extended`. The policy for accessing the resource has not been met in the request. The server should send back all the information necessary for the client to issue an extended request.
- `RESPONSE_NETWORK_AUTH_REQUIRED = 511 [ResponseCode]`: HTTP status code `511 Network Authentication Required`. The client needs to authenticate to gain network access.
