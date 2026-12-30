# V2 candidate qualification — 2026-12-30
Orca 1.4.328, Codex 0.180.0, local Windows isolated staging. No bots created, no live sessions or global agent configs modified. No credentials copied. All qualification logs remain local; this report publishes aggregate observations only.

## Deterministic gate
Three packs verified (Codex full/reviewer and Claude reviewer); eight negative cases rejected, including unsupported family/role, unknown topic/version, unexpected skills, tampering and invalid usage logs. The V1 provider regression also passed. Full pack: 9 skills, 1030 bytes name/description metadata and 5438 bytes full skill files. Reviewer: 2 skills, 266 metadata bytes and 1372 full-file bytes. Router: 1 skill. The candidate generates real independent copies, uses manifest hashes, rejects unexpected stage entries, and never overwrites existing agent directories.

Using actual Codex app-server initialize + skills/list (no thread or turn started), all three packs were discovered exactly. A fresh temporary CODEX_HOME still exposed 12 other enabled entries; ordinary local configuration exposed 16. The public discovery script was also run successfully after correcting a Windows child-process stderr-handle cleanup defect. Scoped pack isolation passed; absolute native isolation did not. The following inventory is discovery metadata, not exact model input attribution.

| Scope | Full | Reviewer | Router |
|---|---:|---:|---:|
| Stage skills | 9 | 2 | 1 |
| Isolated client total | 21 | 14 | 13 |
| Ordinary client total | 25 | 18 | 17 |
| Ordinary client metadata bytes | 6684 | 5920 | 5810 |

Claude: stage copy integrity only. Local CLI 2.1.358 flags verified. A strict-MCP candidate configuration with one read-only provider is staged separately. No Claude inference or live settings change. See OPTIMIZATIONS.md; reported external reductions cannot be assumed locally.

## Actual matched turns
Luna Medium, default service tier (Fast off), ephemeral read-only execution, same knowledge assessment and evidence. Both role-pack arms explicitly called the same bounded MCP procedure once; preflight arms received the exact same verified 925-byte evidence before the model turn and were instructed not to call tools. Same reviewer stage and core CLI configuration for preflight. No web, subagents or memory reads. Each arm had one completed model turn. Two preflight observations are reported, including the first cache miss. No additional model calls were used for deterministic tests.

| Metric | Full pack lookup | Reviewer lookup | Preflight first | Preflight repeat |
|---|---:|---:|---:|---:|
| Input tokens | 45843 | 45426 | 15042 | 15042 |
| Cached input | 37577 | 37291 | 0 | 7296 |
| Uncached input | 8266 | 8135 | 15042 | 7746 |
| Output tokens | 325 | 359 | 221 | 219 |
| Wall time seconds | 11.065 | 11.613 | 6.284 | 6.250 |
| Successful knowledge calls by model | 1 | 1 | 0 | 0 |

All four answers covered task outcome vs release, release_unknown, scoped inventory and cursor, non-consuming mail, independent acceptance and versioned citations. Informal rubric review, not blinded independent scoring. Preflight packet verification included two local Python processes; 93–100 ms additional wall time. Reviewer pack alone reduced total input 0.91% and uncached input 1.58%, but output increased 10.46% and elapsed increased 4.95%. Preflight vs reviewer lookup reduced total input 66.89%, output 38–39% and model turn duration 45.89–46.18%. First preflight uncached input increased 84.90%; repeat reduced it 4.78%. Cache behavior and order vary; total input savings are not equivalent to billed cost savings. No independently randomized sample; do not generalize to all tasks.

Promotion gate: no bot creation or blanket rollout. Stage isolation only. Use preflight only when a known explicit topic is relevant and version matched; otherwise one on-demand lookup or no knowledge call. Validate fresh native harness settings per family and remove unrelated metadata using supported owner-approved mechanisms, preserving safety controls. Run representative cold/warm randomized trials and measure completed-task quality, uncached tokens, output and wall time before broader deployment.
