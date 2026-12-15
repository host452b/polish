# Evidence for a result

1. Match each claim to a target, revision, environment, and check.
2. Reuse evidence only while its inputs and target still match. Rerun affected checks when they change.
3. Inspect the exit status, output, failures, and skipped cases. Check what the command actually exercised.
4. For a regression, reproduce the failure and verify the fix with the same case.
5. For a build, test the intended artifact. For remote delivery, read back the remote revision and status.
6. Check worker claims against primary evidence. Report missing access, failures, and gaps separately.

A successful request can use the wrong configuration. Verify the active configuration against the requested one.
A passing linter establishes only the checks it ran. A local build cannot establish a remote deployment.
Use a repeatable script when it makes verification easier. Record the command and observed result.
