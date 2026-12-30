# Seven-family qualification — 2026-12-30

Scope: isolated qualification against Orca 1.4.328; no changes to the live campaign, no bots, no global skill installation, no Fast mode. Reviewer packs contain exactly orca-operational-intelligence and orca-verification. The full pack contains nine Orca skills. This measures discovery, not universal effective skill activation or isolation from built-in/inherited context.

| Family | Verified boundary | Result |
|---|---|---|
| Codex 0.180.0 | Fresh native skills/list | Both role skills, 12 additional native/inherited skills |
| Claude Code 2.1.358 | Actual isolated Haiku model session init | Both role skills, 18 additional skills; full arm nine Orca skills |
| Gemini CLI | Native skills list --all | Both enabled, correct staged paths |
| Copilot CLI | Native skill list --json | Both present, correct staged paths |
| OpenCode 2.7.0 | Fresh ACP session, no prompt | Both advertised; 29 other commands |
| Antigravity 1.6.6 | Fresh ACP session, no prompt | Both advertised; 14 other commands |
| DeepSeek Harness 0.4.0-rc.2 | Installed native FileSystemSkillProvider list/get | Both discovered and loaded; complete=true; no model session |

Antigravity project-local discovery uses .agents/skills, not the global Gemini configuration root. Native commands and inherited skills may still be present. All seven staging adapters passed exact pack verification; eight negative tests passed. The DeepSeek result is provider-level only. No other-family paid inference was run in this slice.

## Claude actual single-pair measurements

Haiku 5.5, low effort, non-Fast, no model tool calls, ephemeral isolated sessions, explicit strict MCP configuration, same task and evidence. User hooks were not modified; the normal profile was not used as a baseline. All answers met the informal task rubric. No independent blinded quality scoring or randomized repetitions.

| Metric | Full pack | Reviewer pack | Eager fixture tools | Deferred fixture tools |
|---|---:|---:|---:|---:|
| Input (non-cache) | 2 | 2 | 2 | 2 |
| Cache creation input | 5703 | 4484 | 19200 | 5113 |
| Cache read input | 0 | 1228 | 0 | 1483 |
| Total input | 5705 | 5714 | 19202 | 6598 |
| Output | 452 | 563 | 459 | 429 |
| Elapsed seconds | 3.582 | 4.429 | 3.876 | 3.685 |
| Model tool calls | 0 | 0 | 0 | 0 |

Role pack alone: total input +0.16%, output +24.56%, elapsed +23.65%; cache creation plus non-cache input down 21.37%, confounded by cache reuse. Not a demonstrated performance improvement.

Tool search: same reviewer pack with one knowledge tool and 24 inert fixture tools, explicit ENABLE_TOOL_SEARCH false versus true; deferred discovery reduced total input 65.64%, output 6.54%, elapsed 4.93%. Neither arm invoked a tool. This demonstrates a synthetic no-tool-call case only, not savings in the live catalog or billed cost. Keep permission and safety hooks intact. A task that needs tools may require a discovery round trip.

Prior Luna Medium preflight evidence (see QUALIFICATION.md): reviewer lookup 45,426 total input tokens, 11.613 seconds; repeat preflight 15,042 and 6.250 seconds (66.89% fewer total input tokens, 46.18% lower model-turn elapsed time). First preflight had 15,042 uncached tokens versus 8,135 for lookup; repeat had 7,746. These earlier results were not re-run in this slice.

## Native MTerm-CLI preflight
Implementation branch: https://github.com/MulattoTech/MTerm-CLI/tree/feat/orca-knowledge-preflight-20261230
Commit: e60081511bdc00cd5f8ae72579cb23911f8b1217

Explicit read-only command: mterm-cli knowledge preflight --root PATH --manifest-sha256 HASH --version VERSION --topic TOPIC. Known topics only, version check, pinned manifest integrity, bounded file reads and packet (1500 bytes), no shell/model/dispatch/settings changes. Node 24.21.0 typecheck/build, 11 focused tests, nine Python/native packet matches, roadmap/parity/capability checks. Offline dependency reuse from an identical lockfile checkout; no full suite, hosted CI or independent review asserted. This is a building block, not an automatic production dispatch integration or production binary installation.

## Promotion gate

Do not enable all families globally. Use a disposable canary with owner approval, representative repeated cold/warm matched tasks, native discovery and actual usage metrics; verify safety controls, completed task quality, tool availability, and rollback before rollout. No bot creation. Do not claim all-family savings from Claude and previous Luna measurements.

References:
- https://code.claude.com/docs/en/mcp
- https://code.claude.com/docs/en/settings
- https://antigravity.google/docs/skills
- https://opencode.ai/docs/skills/
