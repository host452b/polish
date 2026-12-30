# JSON report

Use a single UTF-8 JSON object. Every text field in the example requires a nonempty string.
Give each claim a unique `id`. Keep the source ID as a prefix if you split a claim.
Use `evidence` for redacted record locators. Use an empty list when no relevant record exists.
Both `supported` and `contradicted` require at least one locator.
Use `unknown` for missing proof. Reserve `out_of_scope` for an explicit exclusion.
Explain each status in `reason`. Record any missing evidence in `next_action`.

## Example

Policy P2 requires quarterly sign-off for production administrators.
The report claims completion for Q2. The only Q2 sign-off covers staging.
The design and the production outcome need separate decisions.

```json
{
  "scope": "Q2 production administrator review under policy P2",
  "claims": [
    {
      "id": "R4-design",
      "claim": "The documented process requires quarterly sign-off.",
      "status": "supported",
      "evidence": ["Policy P2 section 3", "Design D section 2"],
      "reason": "The design specifies the required frequency and signature.",
      "next_action": "Retain the design reference."
    },
    {
      "id": "R4-operation",
      "claim": "All production administrators completed review in Q2.",
      "status": "unknown",
      "evidence": ["Report R4 appendix B"],
      "reason": "The Q2 sign-off covers staging only.",
      "next_action": "Request the signed Q2 production roster."
    }
  ]
}
```

Run from the skill directory with Python 3.10 or later.

```sh
python3 scripts/check_report.py report.json
```

Exit code 0 means the report meets the format rules. It cannot establish that records exist or controls work.
