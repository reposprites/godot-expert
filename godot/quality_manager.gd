extends Node
## Five quality tiers with automatic fallback when frames get too slow.
## Add as an autoload. Point `environment` and `sun` at your scene's resources
## with `bind()`. The renderer itself (Forward+/Mobile/Compatibility) is fixed at
## startup, so it is chosen in Project Settings, not here.

signal tier_changed(tier: Tier)

enum Tier { PHONE_OLD, PHONE_NEW, PC_ENTRY, PC_MID, PC_HIGH }

const PRESETS := {
	Tier.PHONE_OLD: {"scale": 0.65, "msaa": Viewport.MSAA_DISABLED, "shadows": false, "shadow_dist": 0.0, "glow": false, "ssao": false, "fps": 30, "lod": 4.0},
	Tier.PHONE_NEW: {"scale": 0.8, "msaa": Viewport.MSAA_2X, "shadows": true, "shadow_dist": 40.0, "glow": true, "ssao": false, "fps": 60, "lod": 2.0},
	Tier.PC_ENTRY: {"scale": 0.77, "msaa": Viewport.MSAA_DISABLED, "shadows": true, "shadow_dist": 60.0, "glow": true, "ssao": false, "fps": 60, "lod": 2.0},
	Tier.PC_MID: {"scale": 1.0, "msaa": Viewport.MSAA_2X, "shadows": true, "shadow_dist": 100.0, "glow": true, "ssao": true, "fps": 0, "lod": 1.0},
	Tier.PC_HIGH: {"scale": 1.0, "msaa": Viewport.MSAA_4X, "shadows": true, "shadow_dist": 200.0, "glow": true, "ssao": true, "fps": 0, "lod": 1.0},
}
const WINDOW_SECONDS := 2.0
const MIN_SCALE := 0.5

@export var adaptive := true

var tier: Tier = Tier.PHONE_NEW
var environment: Environment
var sun: DirectionalLight3D

var _time := 0.0
var _frames := 0
var _good_windows := 0


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	apply(detect())


func bind(new_environment: Environment, new_sun: DirectionalLight3D) -> void:
	environment = new_environment
	sun = new_sun
	apply(tier)


## A starting guess only. Always let the player override it in the options menu.
func detect() -> Tier:
	var ram_gb: float = float(OS.get_memory_info().get("physical", 0)) / 1073741824.0
	if OS.has_feature("mobile") or OS.has_feature("web_android") or OS.has_feature("web_ios"):
		var compat := RenderingServer.get_current_rendering_method() == "gl_compatibility"
		if compat or (ram_gb > 0.0 and ram_gb < 5.0) or OS.get_processor_count() < 8:
			return Tier.PHONE_OLD
		return Tier.PHONE_NEW
	if RenderingServer.get_video_adapter_type() != RenderingDevice.DEVICE_TYPE_DISCRETE_GPU:
		return Tier.PC_ENTRY
	# Godot cannot report GPU speed, so never guess PC_HIGH.
	return Tier.PC_MID


func apply(new_tier: Tier) -> void:
	tier = new_tier
	var p: Dictionary = PRESETS[tier]
	var viewport := get_viewport()
	viewport.scaling_3d_scale = p["scale"]
	viewport.scaling_3d_mode = Viewport.SCALING_3D_MODE_BILINEAR
	if p["scale"] < 1.0 and RenderingServer.get_current_rendering_method() == "forward_plus":
		viewport.scaling_3d_mode = Viewport.SCALING_3D_MODE_FSR
	viewport.msaa_3d = p["msaa"]
	viewport.mesh_lod_threshold = p["lod"]
	Engine.max_fps = p["fps"]
	if sun:
		sun.shadow_enabled = p["shadows"]
		if p["shadows"]:
			sun.directional_shadow_max_distance = p["shadow_dist"]
			sun.directional_shadow_mode = DirectionalLight3D.SHADOW_PARALLEL_4_SPLITS if tier >= Tier.PC_MID else DirectionalLight3D.SHADOW_PARALLEL_2_SPLITS
	if environment:
		environment.glow_enabled = p["glow"]
		environment.ssao_enabled = p["ssao"]  # Ignored by the Mobile renderer.
	_reset_window()
	_good_windows = 0
	tier_changed.emit(tier)


func _process(delta: float) -> void:
	if not adaptive:
		return
	_time += delta
	_frames += 1
	if _time < WINDOW_SECONDS:
		return
	var fps := _frames / _time
	_reset_window()
	_adapt(fps)


## Render resolution reacts first because it is invisible to gameplay and cheap
## to change. Upscaling needs much longer proof than downscaling to avoid flicker.
func _adapt(fps: float) -> void:
	var target: float = float(PRESETS[tier]["fps"])
	if target <= 0.0:
		target = 60.0
	var viewport := get_viewport()
	var preset_scale: float = PRESETS[tier]["scale"]
	if fps < target * 0.85:
		_good_windows = 0
		if viewport.scaling_3d_scale > MIN_SCALE:
			viewport.scaling_3d_scale = maxf(MIN_SCALE, viewport.scaling_3d_scale - 0.1)
		elif tier != Tier.PHONE_OLD and tier != Tier.PC_ENTRY:
			apply((tier - 1) as Tier)
			# Do not jump back to a higher resolution while frames are still slow.
			viewport.scaling_3d_scale = minf(viewport.scaling_3d_scale, MIN_SCALE + 0.2)
	elif fps > target * 0.95 and viewport.scaling_3d_scale < preset_scale:
		_good_windows += 1
		if _good_windows >= 5:
			_good_windows = 0
			viewport.scaling_3d_scale = minf(preset_scale, viewport.scaling_3d_scale + 0.05)


func _reset_window() -> void:
	_time = 0.0
	_frames = 0
