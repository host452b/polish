extends SceneTree


func _initialize() -> void:
	var packer := PCKPacker.new()
	var result := packer.pck_start(OS.get_cmdline_user_args()[0])
	for file in ["project.godot", "playtest.gd", "main.tscn", "main.gd"]:
		if result == OK:
			result = packer.add_file("res://" + file, "res://" + file)
	if result == OK:
		result = packer.flush()
	quit(result)
