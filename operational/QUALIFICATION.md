# Candidate qualification — 2026-12-30
Scope: Orca 1.4.328 knowledge only; standalone local MCP companion. No live integration, no production configuration, no campaign action. Candidate source commit 3e36ff31330e08aca7d8cafb41962461ac9fdd51.

## Deterministic gate
Run python -I -B operational/verify.py. Nine topics; six invalid inputs rejected; version pointer drift and source tampering rejected; stdio protocol passed. Maximum procedure 925 bytes; matched baseline 1805 bytes; 200 warm lookups median 0.563 ms and p95 0.829 ms. Cold protocol process 45.49 ms. No inference.
A fresh Codex 0.180.0 app server with isolated CODEX_HOME and explicit mcp_servers.orca_knowledge command/args passed initialize, ephemeral thread/start, mcpServerStatus/list and mcpServer/tool/call for both modes; no turn/start. Procedure 925 bytes / 5.23 ms; reference 1805 bytes / 1.43 ms. Whole probe 278.34 ms. These timings are single-host observations. This is client accessibility, not proof of automatic skill discovery or full harness interoperability.

## Matched two-turn evaluation
Same read-only scenario: distinguish worker result / terminal release_unknown, incomplete scoped inventory and cursor, non-consuming mail inspection, and independent acceptance. Identical model, effort, default service tier (Fast off), ephemeral sandbox read-only, no memories, web, or subagents. Each arm explicitly instructed to call lookup once with audit.worker-result and version 1.4.328. Control mode reference; treatment mode procedure. No other tool actions. No live data.

| Metric | Reference | Procedure |
| --- | ---: | ---: |
| Input tokens | 45327 | 45156 |
| Cached input | 37053 | 37052 |
| Uncached input | 8274 | 8104 |
| Output tokens | 391 | 362 |
| Elapsed seconds | 13.555 | 11.220 |
| Successful MCP calls | 1 | 1 |

Both cited versioned sources and covered the central rubric: task outcome separate from release, unknown not resolved, scoped cursor pagination and incomplete results, non-consuming mail, independent acceptance. Control used an active-only example and warned it omits retained/unknown resources; treatment explicitly scoped by run and host and distinguished acceptance from release more clearly. This was an informal human-readable rubric review, not blinded independent evaluation.

Procedure payload reduction about 49%; total input reduction 0.38%; uncached input reduction 2.05%; output reduction 7.42%; elapsed reduction 17.23%. One pair, fixed order; cache and latency effects are not controlled statistically. Neither billed cost nor universal benefit is established. Both arms used the provider, so this isolates compression, not the effect of skill installation or no-tool behavior. The large shared client context dominates input; a compact card alone cannot eliminate it. Raw local logs, environment paths, and private account details are not published.

## Promotion gate
Keep candidate opt-in. Do not globally register every skill or alter active sessions. Prove fresh-session routing and direct tool visibility separately for each harness. Evaluate representative no-lookup and lookup scenarios with equal exposure, randomized/counterbalanced order, accuracy gates, and token/cache/wall-time measurements before general deployment. Do not retry denied or missing tool calls. Prefer the deterministic provider for lookup; retain archived corpus for human audit and rare escalation.
