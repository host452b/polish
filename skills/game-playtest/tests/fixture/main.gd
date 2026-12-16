extends Node

var energy := 23


func playtest_state() -> Dictionary:
	return {"energy": energy, "location": "office"}


func _ready() -> void:
	await get_tree().process_frame
	var recorder := get_node("/root/Playtest")
	for i in 35:
		recorder.record("walk", {"step": i})
	recorder.record("enter_break_room")
	energy += 20
	recorder.record("rest")
	recorder.record("loop_complete", {"energy": energy})
	$Status.text = "Tea break  /  Back in the office\n\nEnergy  %d" % energy
	await get_tree().process_frame
	var key := InputEventKey.new()
	key.pressed = true
	key.keycode = KEY_F2
	Input.parse_input_event(key)
	for i in 8:
		await get_tree().process_frame
	for child in recorder.get_children():
		if child is ConfirmationDialog:
			for field in child.get_children():
				if field is LineEdit:
					field.text = "The energy meter changed."
			child.confirmed.emit()
	get_tree().quit()
