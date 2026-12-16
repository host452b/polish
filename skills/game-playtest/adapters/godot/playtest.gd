extends Node
## Optional Godot 4 autoload. Only a supervised playtest enables capture.

const HISTORY := 32
var _dir := ""
var _id := ""
var _events: Array[Dictionary] = []
var _number := 0
var _busy := false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for arg in OS.get_cmdline_user_args():
		if arg.begins_with("--playtest-dir="):
			_dir = arg.trim_prefix("--playtest-dir=")
		elif arg.begins_with("--playtest-id="):
			_id = arg.trim_prefix("--playtest-id=")
	if not _dir.is_absolute_path() or _id.is_empty():
		_dir = ""
		set_process_input(false)
		return
	var path := _dir.path_join("runtime.json")
	if not DirAccess.dir_exists_absolute(_dir) or FileAccess.file_exists(path):
		_dir = ""
		return
	var runtime := {
		"run_id": _id,
		"engine": Engine.get_version_info()["string"],
		"executable": OS.get_executable_path(),
		"revision": str(ProjectSettings.get_setting("playtest/revision", "")),
		"display": DisplayServer.get_name(),
	}
	if not _write(path, JSON.stringify(runtime, "\t")):
		_dir = ""


func record(event: String, fields: Dictionary = {}) -> void:
	if _dir.is_empty():
		return
	_events.append({"ms": Time.get_ticks_msec(), "event": event, "fields": fields.duplicate(true)})
	if _events.size() > HISTORY:
		_events.pop_front()


func _input(event: InputEvent) -> void:
	if event is InputEventKey and event.keycode == KEY_F2 and event.pressed and not event.echo:
		if not _dir.is_empty():
			get_viewport().set_input_as_handled()
			capture()


func capture() -> void:
	if _dir.is_empty() or _busy:
		return
	_busy = true
	_number += 1
	var folder := _dir.path_join("capture-%04d" % _number)
	if DirAccess.make_dir_absolute(folder) != OK:
		push_error("Cannot create playtest capture folder.")
		_busy = false
		return
	var scene := get_tree().current_scene
	var snapshot := {
		"run_id": _id, "ms": Time.get_ticks_msec(),
		"scene": scene.scene_file_path if scene else "",
		"state": {}, "state_supplied": false, "screen": "headless"
	}
	if scene and scene.has_method("playtest_state"):
		var state = scene.call("playtest_state")
		if state is Dictionary:
			snapshot.state = state.duplicate(true)
			snapshot.state_supplied = true
	var lines := ""
	for item in _events:
		lines += JSON.stringify(item) + "\n"
	var has_window := DisplayServer.get_name() != "headless"
	if has_window:
		await RenderingServer.frame_post_draw
		var image := get_viewport().get_texture().get_image()
		snapshot.screen = "unavailable"
		if image and not image.is_empty():
			if image.save_png(folder.path_join("screenshot.png")) == OK:
				snapshot.screen = "saved"
	var ticket := "# Playtest %04d\n\nScene: %s\nTime: %d ms\n\n" % [_number, snapshot.scene, snapshot.ms]
	ticket += "## Reproduction\n\n"
	for item in lines.split("\n", false):
		var e: Dictionary = JSON.parse_string(item)
		ticket += "- %d ms · %s\n" % [e.ms, e.event]
	ticket += "\n## Player note\n\n"
	var ok := _write(folder.path_join("events.jsonl"), lines)
	ok = _write(folder.path_join("feedback.md"), ticket) and ok
	if ok and _write(folder.path_join("snapshot.json"), JSON.stringify(snapshot, "\t")):
		print("Playtest capture ", folder)
		if has_window:
			_prompt(folder, ticket)
			return
	_busy = false


func _prompt(folder: String, ticket: String) -> void:
	var dialog := ConfirmationDialog.new()
	dialog.title = "Playtest feedback"
	dialog.ok_button_text = "Save locally"
	var note := LineEdit.new()
	note.placeholder_text = "What did you expect? What happened?"
	note.max_length = 500
	dialog.add_child(note)
	add_child(dialog)
	dialog.confirmed.connect(func():
		_write(folder.path_join("feedback.md"), ticket + note.text + "\n")
		_busy = false
		dialog.queue_free()
	)
	dialog.canceled.connect(func():
		_busy = false
		dialog.queue_free()
	)
	dialog.popup_centered(Vector2i(430, 110))
	note.grab_focus()


func _write(path: String, content: String) -> bool:
	var file := FileAccess.open(path, FileAccess.WRITE)
	if file == null:
		push_error("Cannot write playtest file " + path)
		return false
	file.store_string(content)
	file.flush()
	var ok := file.get_error() == OK
	file.close()
	if not ok:
		push_error("Incomplete playtest file " + path)
	return ok
