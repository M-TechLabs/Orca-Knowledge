# DeepSeek headless account recovery — 2026-12-30

## Root cause and supported resolution

Installed DeepSeek Harness 0.4.0-rc.2, package @deepseek-ai/dsh-headless, README.md, "Credentials": the shipped headless profile explicitly disables the managed credentials store, authorization service and DeepSeek account service. It uses launch-time API-key credentials by default and intentionally ignores GUI-saved account authentication. This is a profile-composition choice, not a missing login or a filesystem access boundary.

The installed profile dump confirmed disabled: true for the credentials row. The package's shipped cordis.patch.yml confirmed all three disabled rows. The official installed README explicitly documents restoring all three with disabled: false as a per-invocation --patch overlay. No secret read or credential transfer is necessary. Previous overlays changed model selection or store location but did not re-enable these services.

The companion deepseek-headless-account.yml is the candidate used in an already authenticated isolated DSH_HOME. It restores the three documented services and selects the account provider, deepseek-flash, Low effort. The composed profile dump verified all three services enabled and the intended route selected. No default or normal user profile changed. Never point this overlay at another user's home, copy a credential store, or disable sandbox/approval policy. Restoring stored authentication deliberately allows the headless process to use the selected home's existing credentials; do not install it globally.

Example (PowerShell, explicit isolated home and workspace, during an owner-confirmed off-peak window only):
`$env:DSH_HOME = '<already authenticated isolated harness home>'`
`dsh --profile headless --patch '<verified overlay path>' --json --permission-mode read-only --approval-policy never -`
Supply the task on stdin. Use a fresh session. The example is not an automatic dispatcher or a time policy; the actual test runner checked the local 19:00 Central cutoff before each attempt and refused starts with less than 100 seconds remaining, with a 70-second subprocess timeout.

## Actual matched headless canary

Same frozen live-workload receipt and matched raw-reference vs native-preflight prompt as CANARY-2026-12-30.md and DEEPSEEK-CANARY-2026-12-30.md. Fresh reviewer pack per arm; read-only, approvals never, explicit account route/Low effort, no Fast switch, no live worker or tool activity. Both headless process exits 0, final reason completed, zero tool_call events, one committed assistant step. Both completed before 18:37 Central (confirmed user off-peak cutoff 19:00).

| Metric | Raw reference | Native preflight |
|---|---:|---:|
| Reference bytes | 6688 | 925 |
| Uncached input tokens | 8195 | 1353 |
| Cached read tokens | 0 | 5376 |
| Cache write tokens | 0 | 0 |
| Total input tokens | 8195 | 6729 |
| Output tokens | 973 | 695 |
| Combined total tokens | 9168 | 7424 |
| Process wall seconds | 6.422 | 4.719 |
| Tool calls | 0 | 0 |

Usage source: native headless NDJSON committed step, totalTokens equals uncached inputTokens plus cacheReadTokens plus outputTokens in these observations. Total input -17.89%, uncached input -83.49%, output -28.57%, combined -19.02%, elapsed -26.52%. Baseline-first single pair with cache reuse; do not attribute the entire uncached or speed difference to preflight or infer billed cost. Web measurements were separately recorded and not directly comparable because profile context differs. No repeat on additional topics.

Both answers addressed the six audit points; raw-reference answer suggested active-only pagination and release retry in discussion despite the read-only scope. Optimized answer avoided both and retained ownership until evidence proved release. No actions were performed. Assessment informal.

## Decision

Headless account authentication blocker **resolved for the isolated supported configuration**, superseding the authentication hold of the preceding report. No credentials copied or exposed, no live agents altered, isolated Web listener remained available, live campaign read-only query returned success. This does not qualify an automatic Orca dispatcher, guarantee savings on other tasks, or prove production model-facing skill activation. Test varied tasks and repeat cold/warm comparisons before broad deployment; confirm a future off-peak window before any DeepSeek inference. Keep Fast off.

Only aggregate metrics and configuration are published; no private identifiers, transcripts, account data, credentials or machine paths. Prior reports remain intact.
