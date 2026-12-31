# Deterministic family/topic deployment gate — 2026-12-30

**Decision: candidate backed up; production and actual dispatch remain HOLD.** The existing promotion matrix has not been elevated. The live campaign is unchanged.

Implementation: [MTerm-CLI candidate 20ab3eb](https://github.com/MulattoTech/MTerm-CLI/commit/20ab3eb36cfa99867ae6e2a714aab163b88d0e1e).

The opt-in knowledge gate verifies the pinned public manifest and exact-version promotion matrix. It returns no packet by default, for unknown lanes, existing or unverified sessions, Fast not explicitly off, production mode, and the excluded Codex workspace-retention performance regression. Only the literal next-canary-only status permits retrieval. DeepSeek additionally requires an explicit owner-confirmed, timezone-qualified dated interval with at least two minutes remaining; no automatic daily schedule is inferred. The invocation flags are caller declarations, not runtime proof or spend authorization.

Verification:
- Red test observed before implementation; Node 24.21.0 build and both scoped tests passed, including integrity drift, production and existing-session refusal, a simulated DeepSeek cutoff, and byte-identical original task on disabled rollback.
- Actual pinned corpus: 21 CLI comparisons across seven family selectors and three topics; 8 returned a reference packet (only explicit eligible canary requests), 13 returned skip without any packet. No model requests.
- Codex: audit and accounting eligible; workspace retention blocked. Claude and Antigravity: all three eligible. DeepSeek: all skipped because the confirmed 19:00 Central cutoff had passed. Other three tested family selectors (Copilot, Cursor, OpenCode) absent from the matrix and all skipped. All other unknown families also default to skip.
- Installed Orca help confirms worker-start supports --spec-file for a new worker, but neither worker-start nor agent launch exposes an explicit per-launch Fast-off option. Actual isolated dispatch, runtime setting attestation, telemetry, and runtime rollback are not established by this test. No run creation, worker start, existing-agent mutation, bot creation, settings or installation change was attempted.
- Existing live run remained readable before and after the work; no campaign commands other than read-only inspection were issued.
- Pure task rollback validated; actual dispatch rollback and independent review remain unperformed. The candidate is not deployed. Previous hosted CI applies only to the earlier SHA, not this commit.

Next: establish a supported new-session runtime proof of Fast-off and isolation; verify that the actual dispatch consumes the prepared task, that telemetry includes the gate overhead, and that disabling future injection leaves the baseline task unchanged without modifying existing agents. Obtain independent review and exact-head hosted checks before any production promotion. Do not reopen the Codex workspace-retention lane without new matched evidence.
