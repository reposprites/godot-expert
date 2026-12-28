# EditorExportPlatformWindows (Godot 4.8)

Inherits: `EditorExportPlatformPC`
New in 4.1

Exporter for Windows.

## Properties

- `application/company_name: String`: Company that produced the application. Required. See `StringFileInfo`.
- `application/console_wrapper_icon: String`: Console wrapper icon file. If left empty, it will fallback to `application/icon`, then to `ProjectSettings.application/config/windows_native_icon`, and lastly, `ProjectSettings.application/config/icon`.
- `application/copyright: String`: Copyright notice for the bundle visible to the user. Optional. See `StringFileInfo`.
- `application/d3d12_agility_sdk_multiarch: bool` *(since 4.3)*: If `true`, and `application/export_d3d12` is set, the Agility SDK DLLs will be stored in arch-specific subdirectories.
- `application/export_angle: int` *(since 4.2)*: If set to `1`, ANGLE libraries are exported with the exported application. If set to `0`, ANGLE libraries are exported only if `ProjectSettings.rendering/gl_compatibility/driver` is set to `"opengl3_angle"`.
- `application/export_d3d12: int` *(since 4.3)*: If set to `1`, the Direct3D 12 runtime libraries (Agility SDK, PIX) are exported with the exported application. If set to `0`, Direct3D 12 libraries are exported only if `ProjectSettings.rendering/rendering_device/driver` is set to `"d3d12"`.
- `application/file_description: String`: File description to be presented to users. Required. See `StringFileInfo`.
- `application/file_version: String`: Version number of the file. Falls back to `ProjectSettings.application/config/version` if left empty. See `StringFileInfo`.
- `application/icon: String`: Application icon file. If left empty, it will fallback to `ProjectSettings.application/config/windows_native_icon`, and then to `ProjectSettings.application/config/icon`.
- `application/icon_interpolation: int`: Interpolation method used to resize application icon.
- `application/modify_resources: bool`: If enabled, icon and metadata of the exported executable is set according to the other `application/*` values.
- `application/product_name: String`: Name of the application. Required. See `StringFileInfo`.
- `application/product_version: String`: Application version visible to the user. Falls back to `ProjectSettings.application/config/version` if left empty. See `StringFileInfo`.
- `application/trademarks: String`: Trademarks and registered trademarks that apply to the file. Optional. See `StringFileInfo`.
- `binary_format/architecture: String`: Application executable architecture.
- `binary_format/embed_pck: bool`: If `true`, project resources are embedded into the executable.
- `codesign/custom_options: PackedStringArray`: Array of the additional command line arguments passed to the code signing tool. See `Sign Tool`.
- `codesign/description: String`: Description of the signed content. See `Sign Tool`.
- `codesign/digest_algorithm: int`: Digest algorithm to use for creating signature. See `Sign Tool`.
- `codesign/enable: bool`: If `true`, executable signing is enabled.
- `codesign/identity: String`: PKCS #12 certificate file used to sign executable or certificate SHA-1 hash (if `codesign/identity_type` is set to "Use certificate store"). See `Sign Tool`.
- `codesign/identity_type: int`: Type of identity to use. See `Sign Tool`.
- `codesign/password: String`: Password for the certificate file used to sign executable. See `Sign Tool`.
- `codesign/timestamp: bool`: If `true`, time-stamp is added to the signature. See `Sign Tool`.
- `codesign/timestamp_server_url: String`: URL of the time stamp server. If left empty, the default server is used. See `Sign Tool`.
- `custom_template/debug: String`: Path to the custom export template. If left empty, default template is used.
- `custom_template/release: String`: Path to the custom export template. If left empty, default template is used.
- `debug/export_console_wrapper: int`: If `true`, a console wrapper executable is exported alongside the main executable, which allows running the project with enabled console output.
- `debug/export_debug_symbols: int` *(since 4.8)*: If `true`, a debug symbol file (`.debugsymbols`) is exported alongside the main executable.
- `shader_baker/enabled: bool` *(since 4.5)*: If `true`, shaders will be compiled and embedded in the application. This option is only supported when using the Forward+ and Mobile renderers.
- `ssh_remote_deploy/cleanup_script: String`: Script code to execute on the remote host when app is finished.
- `ssh_remote_deploy/enabled: bool`: Enables remote deploy using SSH/SCP.
- `ssh_remote_deploy/extra_args_scp: String`: Array of the additional command line arguments passed to the SCP.
- `ssh_remote_deploy/extra_args_ssh: String`: Array of the additional command line arguments passed to the SSH.
- `ssh_remote_deploy/host: String`: Remote host SSH user name and address, in `user@address` format.
- `ssh_remote_deploy/port: String`: Remote host SSH port number.
- `ssh_remote_deploy/run_script: String`: Script code to execute on the remote host when running the app.
- `texture_format/etc2_astc: bool` *(since 4.3)*: If `true`, project textures are exported in the ETC2/ASTC format.
- `texture_format/s3tc_bptc: bool` *(since 4.3)*: If `true`, project textures are exported in the S3TC/BPTC format.

## Removed (do NOT use, old AI training data may still suggest these)

- `texture_format/bptc: bool` (last seen in 4.2)
- `texture_format/etc2: bool` (last seen in 4.2)
- `texture_format/etc: bool` (last seen in 4.2)
- `texture_format/s3tc: bool` (last seen in 4.2)
