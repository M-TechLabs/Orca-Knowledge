# Orca actual initialization attribution and role-context benchmark — 2026-12-30 Central

Decision: HOLD production activation. A real, repeatable reduction in total input has been measured for tested narrow terminal roles; latency and transport scope still limit promotion. No changes to MJobs agents, global settings, hooks, credentials or global AGENTS.md. Existing Orca 1.4.328 / Codex 0.180.0. DeepSeek was not used after the confirmed 19:00 cutoff.

## Existing native-chat overhead (no inference added)

Read only three previous exact disposable-folder native Codex rollout receipts. On the optimized audit arm total input was 27,067, cache read 0; same initialization block sizes on all three. The following UTF-8 bytes are exact recorded client-side content, not token counts. Count the unique pre-reply message blocks and catalog serialization, not world-state or base metadata again.

| Recorded category | Bytes |
|---|---:|
| First developer/base block | 18,214 |
| Additional memory-related instructions (identified by ablation) | 16,896 |
| Host skill instructions | 7,026 |
| Permission/environment guidance | 9,061 |
| Tool discovery instructions | 4,096 |
| Coordination instructions | 2,673 |
| Inherited global AGENTS wrapper | 17,197 |
| Environment context | 475 |
| Serialized namespace schemas (4 namespaces, 13 child tools) | 44,439 (sum) |
| Actual optimized task | 1,458 |

Initial tool namespace schema sizes: functions 27,374 bytes (4 child tools), clock 527 (1), collaboration 8,084 (6), CUA 8,454 (2). Complete tool array with delimiters is 44,444 bytes. Base-instructions metadata separately serialized to 18,822 bytes; excluded from the aggregate as potentially overlapping. World-state records are diagnostic metadata and excluded. Six configured Orca MCP servers exist on the host, but a server inventory does not establish that each schema was directly sent to the model; namespace payload includes tool-wrapper and built-in functions, not just MCP schemas. There is no reliable model tokenizer installed for exact per-component token counts. Do not allocate the observed provider token total by proportional bytes.

## Matched actual Orca terminal route

Created only three disposable Orca terminal sessions in the previous isolated folder; each ran fresh local Codex exec calls, no continuation, explicit Luna Medium/default service tier, read-only sandbox, no approval requests and web search disabled common to both arms. Native turn_context confirms model/effort/read-only/never; service_tier null with explicit default (not independent provider billing proof). AB/BA order was baseline/lean/lean/baseline. All answers passed informal synthetic worker audit rubric, no model tool calls; policy file SHA256 identical after each run. No changes to AGENTS or global settings. Both arms had same task, installed binary and terminal wrapper. Native Chat and terminal exec are distinct surfaces and are not a direct A/B.

Lean bundle: no-read-memories, no-subagents + disable multi_agent_v2, disable computer_use, disable plugins. Global AGENTS and first developer context remain unchanged. Only for explicitly self-contained no-tool reasoning canaries; do not remove these capabilities for roles that need them.

| Arm | Total input | Cached input | Output | Native ms | End-to-end exec ms |
|---|---:|---:|---:|---:|---:|
| Baseline 1 | 20428 | 0 | 116 | 5210 | 7991 |
| Lean 2 | 12464 | 7296 | 110 | 4337 | 6801 |
| Lean 3 | 12464 | 7296 | 121 | 4356 | 6093 |
| Baseline 4 | 20428 | 0 | 116 | 4981 | 7401 |

Both pairs save 7964 input tokens (38.99%). Native elapsed improves in both; end-to-end improves in both. Cache imbalance (lean 7296 cache hits, baseline zero) means latency is not an isolated configuration effect. No per-token billed cost inferred.

## One-at-a-time ablation (one fresh turn each)

Baseline total input 20428 in both prior arms. Same task, globals, terminal, options. All cases exited 0.

| Only change | Input | Cache read | Output | Native ms | Exec ms | Input reduction |
|---|---:|---:|---:|---:|---:|---:|
| no-read-memories | 16345 | 0 | 112 | 4105 | 6757 | 4083 (19.99%) |
| no-subagents + disable multi_agent_v2 | 18315 | 8960 | 115 | 4257 | 6843 | 2113 (10.34%) |
| disable computer_use | 20428 | 0 | 117 | 5259 | 9343 | 0 |
| disable plugins | 18652 | 0 | 114 | 4042 | 7262 | 1776 (8.69%) |

Memory switch removes the 16,896-byte memory-related developer block, preserving tools, skills and AGENTS. Collaboration switch removes 8084-byte namespace plus 2673 developer bytes. Plugin switch removes CUA schema 8454 bytes and 159 bytes host skill descriptions (and minor function catalog change in combination); computer-use alone did not remove plugin-provided CUA. Sum of isolated token reductions differs from bundle by 8: not strictly additive. These are observed provider input deltas, not universal per-feature costs. Do not turn off plugins or collaboration globally. Mandatory permissions, user instructions and audit hooks retained.

## Representative local evidence review with tool use

Fresh memory-light and baseline terminal exec sessions, same synthetic local MJobs-like fixture/task, precisely one read-only shell command each. Both correctly reported fixture revision, retained resource, cursor, unknown release and missing independent CI. Fixture and policy hashes unchanged. No tool mutation or other calls.

| Arm | Input | Cache read | Uncached input | Output | Native ms | Exec ms |
|---|---:|---:|---:|---:|---:|---:|
| Memory-light | 32933 | 16330 | 16603 | 229 | 9032 | 11911 |
| Baseline | 41056 | 20409 | 20647 | 193 | 8270 | 10742 |

Total input -8123 (19.79%); uncached -4044 (19.59%); native duration +762ms (+9.21%); exec duration +1169ms (+10.88%). Both warm, cache share similar, small samples. The memory-light flag works for self-contained evidence task but does not meet latency gate. Keep memory for any role requiring historical continuity, especially live coordinator. No production promotion.

## Implementation

role_context.py: opt-in explicit terminal-only canary-plan for exact versions; memory-light is a single flag, no-tool-lean is tested bundle. Unknown roles, false opt-in, unsupported family/version/surface, existing session, Fast not off or production always no args. Caller statements are not runtime attestations. No automatic start, config changes, policy weakening, or global skill removal; future rollback omits optional flags on fresh session. Bounded aggregate first-turn rollout parser counts unique response items, never emits raw prompts, rejects multiple turns/dynamic initial catalog and excludes potentially overlapping metadata. Two tests passed after red missing module. Actual prior rollout matches byte counts. Role plan is candidate-only, not in installed MTerm CLI or active campaign.

Independent design review conditionally accepted isolated diagnostic AB/BA, not deployment: cache imbalance, few pairs, surface difference and role limitations. Independent outcome review completed: PASS exploratory context reduction and unchanged task quality; HOLD general production. Lean AB/BA mean native 5095.5 to 4346.5ms (-14.70%) and mean end-to-end 7696 to 6447ms (-16.23%), confounded by cache. Memory-light saves about 20% input across both task shapes but tool-use latency regressed; prefer future task-scoped memory-light canaries. No production activation or cross-family claim. Close exactly the three isolated terminals; verified zero terminal/agent sessions remaining there, test project retained hidden for evidence. Live run-show succeeded before and after. No DeepSeek calls; no main updates or live deployment. Retain local raw receipts only; publish aggregates.
