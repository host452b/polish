# Godot 4 desktop playtests

## Connect the adapter

1. Copy [playtest.gd](../adapters/godot/playtest.gd) into a trusted test project.
2. Register it as an autoload named `Playtest`. Include it in the test export.
3. Check whether F2 already has a binding. Resolve any conflict before testing.
4. Expose only the necessary state on the current scene root. Use JSON values and plain strings.
5. Record meaningful events after their effects. Keep credentials, chat content and personal data out of the payload.

```gdscript
func playtest_state() -> Dictionary:
    return {"energy": energy, "room": current_room}

# Add this call at the actual transition.
# Playtest.record("rest_complete", {"energy": energy})
```

Use `loop_complete` and `restart` only when the game observes those transitions.
The adapter retains the last 32 events. Time values use milliseconds since engine startup.
Without a state hook, the capture reports `state_supplied=false`.
Set `playtest/revision` during the build if you need an embedded revision check.
Record the source commit and artifact digest in a trusted build manifest.

## Launch

Run these commands from the skill directory. Use absolute paths for the engine and game.
Choose a fresh private directory outside the project for each session.
Use a disposable profile if the game writes saves. The launcher does not isolate game saves.

```bash
python3 scripts/playtest.py verify --godot "$GODOT_BIN" --project "$PROJECT" \
  --scenario office-after-rest --out "$RUN_A"

python3 scripts/playtest.py verify --godot "$GODOT_BIN" --pack "$PACK" \
  --scenario office-after-rest --out "$RUN_B" --sha256 "$PACK_SHA256" --revision "$BUILD_REVISION"
```

For a native game, replace the engine and project arguments with `--executable "$GAME_BIN"`.
On macOS, use the executable inside the app bundle.
The optional `--sha256` checks the PCK in pack mode or the native binary in executable mode.
A binary digest alone does not cover external game data.
The runner records a same-name PCK beside a native executable when present.
Use pack mode to verify an exact PCK digest.
For a checkout, the runner records Git context when possible. It never treats a source directory as a package.

Use `--headless` only for an automated route. Set `--timeout 60` for a 60-second limit when appropriate.
The timeout stops the launched process. Interactive runs wait for the game to close by default.

## Record and inspect

Press F2 at the checkpoint. Add a note about the expected and actual behavior.
The adapter reads the scene state at input time and requests the next rendered frame before opening the note dialog.
The game can advance during that interval. The dialog does not pause the simulation.
Cancel keeps the local capture without a note.
Automation can call `Playtest.capture()` and wait for the snapshot before exit.
Without the runner arguments, the adapter ignores F2 and event calls.

Close the game to finalize the run. Inspect the returned status and engine errors.
The runner writes `build-info.json` and the adapter writes `runtime.json`.
The shared run ID and executable path associate the launch and runtime.
`runtime_confirmed` records a matching response and a successful exit. Check the route separately.
The response depends on a trusted build. It cannot prove an export came from a particular commit by itself.

```bash
python3 scripts/playtest.py capture "$RUN_A/capture-0001"
python3 scripts/playtest.py evaluate "$RUN_A/capture-0001"
python3 scripts/playtest.py compare "$RUN_A/capture-0001" "$RUN_B/capture-0001"
```

Each capture contains `snapshot.json`, `events.jsonl` and `feedback.md`.
Open `screenshot.png` when present. The runner checks its signature only.
A headless capture cannot support visual claims.
A missing or mismatched runtime record leaves the run unverified. Keep the original evidence.
For privacy, store and share only the fields the task requires.

## Smoke test in a source checkout

Set `GODOT_BIN` to a Godot 4 executable. Run `python3 -B -m unittest discover -s tests`.
The optional engine test runs a temporary project and a PCK. It injects an F2 event.
Use `PLAYTEST_WINDOWED=1` with a graphical display to test the screenshot and note dialog too.
