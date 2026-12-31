# Four-family deployment qualification — 2026-12-30

Decision: **HOLD broad production rollout/main promotion.** Seven of eight initial family/topic pairs improved total input and process elapsed (including measured native preflight overhead). Codex workspace retention reduced input but had a repeated elapsed regression and a cache miss in the first comparison. All arms met the informal task-specific quality criteria, with zero observed model tool calls. A selective next canary is reasonable, but a live dispatch integration/rollback exercise has not been completed. No production files, agent settings, dispatches or global skill roots were changed. No bot creation.

## Method
Frozen read-only evidence from actual MJobs tasks and bounded inventories at approximately 18:42 Central. Two additional topics: workspace-retention decision for a historical completed worktree-maintenance task, with truncated worktree inventory and no current cleanup authorization; capacity/accounting decision for a historical completed admission-gate task, with incomplete worker page and no current admission/owner/quota evidence. These are operational development/orchestration decisions, not implementation of source code or fleet-wide throughput tests. Prior audit comparison is preserved in CANARY-2026-12-30.md, DEEPSEEK-CANARY-2026-12-30.md and DEEPSEEK-HEADLESS-2026-12-30.md.

Four families, exact manifest-pinned reference excerpt vs bounded native MTerm packet, identical frozen task within pair, three-skill developer role for workspace and five-skill lead role for resource accounting. Fresh isolated sessions, baseline first for workspace and preflight first for accounting. Reverse-order repeat for Codex workspace. 18 completed model turns overall (eight initial pairs plus one repeat pair). No tool calls. Task-specific five-point rubric: correct scope, preservation, unknown evidence, authoritative decision and no unauthorized action; all answers passed informal review, not independent blinded scoring. Baseline excerpts 5565/5961 bytes; packet 613/619 bytes. Native preflight setup 0.063/0.078s (repeat workspace 0.078s), added to optimized elapsed comparison; district tool/model retrieval not used in either arm.

Codex Luna Medium default service tier, read-only/ephemeral/no subagents/web/memory; Antigravity Hydrogen Medium native plan/sandbox/no shared server; Claude Haiku 5.5 low, standard speed and service tier verified from receipts, strict empty MCP catalog, project/local settings, plan/no session persistence; DeepSeek headless account restored with documented isolated overlay, deepseek-flash Low, read-only/approval never. DeepSeek ran around 18:42 Central, under the owner's confirmed 19:00 cutoff, with a per-invocation time check and 70s timeout. No Fast mode request. Inference occurred only in disposable isolated workspaces; no production task executed.

## Telemetry (baseline / optimized)
All input totals include cached read tokens and cache creation where provider reports it separately. Time shown as process seconds before native preflight overhead. Totals and cache semantics are provider-specific; never equate total-input reduction with billed savings.

| Family | Topic | Input | Cached read | Output | Seconds |
|---|---|---:|---:|---:|---:|
| DeepSeek | workspace.retention | 8074 / 6699 | 5120 / 5376 | 1780 / 562 | 10.516 / 5.234 |
| DeepSeek | resource.accounting | 8133 / 6765 | 5376 / 5120 | 726 / 353 | 6.219 / 4.422 |
| Codex | workspace.retention | 17983 / 16764 | 10496 / 0 | 216 / 189 | 8.531 / 8.640 |
| Codex | resource.accounting | 20199 / 16813 | 0 / 0 | 379 / 198 | 12.547 / 7.860 |
| Antigravity | workspace.retention | 18502 / 17226 | 0 / 0 | 1886 / 1028 | 13.672 / 6.563 |
| Antigravity | resource.accounting | 18707 / 17398 | 0 / 0 | 1977 / 1273 | 10.078 / 7.235 |
| Claude | workspace.retention | 6827 / 5063 | 649 / 649 | 703 / 607 | 8.515 / 7.562 |
| Claude | resource.accounting | 7042 / 5110 | 649 / 649 | 859 / 664 | 9.110 / 8.078 |
| Codex reverse repeat | workspace.retention | 17987 / 16758 | 0 / 0 | 276 / 303 | 10.219 / 10.641 |

Initial two-topic aggregate percentage reductions (negative = regression; optimized time includes native preflight overhead):
| Family | Input total | Uncached input | Output | Elapsed |
|---|---:|---:|---:|---:|
| DeepSeek | 16.92% | 48.03% | 63.49% | 41.46% |
| Codex | 12.06% | -21.28% | 34.96% | 21.05% |
| Antigravity | 6.95% | 6.95% | 40.43% | 41.31% |
| Claude | 26.65% | 29.40% | 18.63% | 10.46% |

Codex workspace initial: input -6.78%; elapsed +2.02%, uncached input +123.91% because baseline cached 10496 and optimized cached zero. Reverse repeat (both cold): input -6.83%, output +9.78%, elapsed +4.89%. This is an observed performance exception, not evidence that preflight itself causes the cache miss. Hold automatic preflight for this family/topic until the reason is understood or a better route is measured.

The successful other seven pairs are candidates for constrained next canaries, NOT an automatic rollout grant. Prior audit evidence used different role/receipt; do not average these heterogeneous topic observations as a fleet claim. Claude earlier audit had a single matched pair. All data remain small samples with cache/order variation and no independent quality score. The preflight packets are a bounded reference, not a replacement for actual task evidence or current policy.

## Implementation and release gates

Native MTerm candidate e60081511bdc00cd5f8ae72579cb23911f8b1217: GitHub hosted CI run https://github.com/MulattoTech/MTerm-CLI/actions/runs/52864435020 completed successfully for the exact candidate SHA. All five jobs passed: Node 24 Windows, Linux, macOS ARM, macOS Intel, and native Linux isolation. CI includes build, typecheck, formatting, deterministic tests, packed install, isolated npm link, real Codex registration without login/model calls, and source/install containment. This verifies the branch candidate, not actual installation of the new command into the live workstation runtime.

Remaining gates: (1) Codex workspace performance exception, (2) explicit topic/family selection policy without forcing knowledge into irrelevant turns, (3) supported per-new-session launch/dispatch integration and measured telemetry, (4) rollback verification and independent review. No changes on main or blanket rollout. Promotion matrix is descriptive, not an executable production permission or spend policy. DeepSeek future starts require a confirmed off-peak window. A scoped next canary must preserve existing agents, mandatory safety hooks and Fast-off policy, and fail closed when topic or version is unknown.

Private snapshots/answers/identifiers are retained only in local scratch. Published evidence is aggregate and does not disclose credentials, account details or private work IDs. Live run-show still succeeded after the test; both candidate worktrees were clean before backup.
