# Source

- Repository: https://github.com/heygen-com/hyperframes
- Commit: `b07954d2dac349ef13dd17a6084c40c128396a3d`
- Directory: `skills/hyperframes-cli`
- License: Apache-2.0. See [LICENSE](LICENSE).
- Local changes: source prefix, concise entrypoint, and relative sibling links.
- Selected technical references retain upstream wording except for marked local changes.
- CLI execution uses an explicit package version without the upstream plugin launcher.
- This port omits telemetry instructions, automatic skill installation, and hosted publishing workflows.
- This port does not include the registry or other optional upstream skills.
- The media port uses existing narration and omits synthesis, transcription, and the carve helper.

## Retained references

- `references/doctor-browser.md`
- `references/lint-validate-inspect.md`

Review aligned the doctor reference with the CLI requirement of Node.js 22.19 or later.
