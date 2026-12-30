# Community evidence · checked 2026-12-29

These are leads for local verification, not product guarantees. Issue state is a snapshot. Use the tagged source for reproducibility and current GitHub for later changes.

- [Issue 81713](https://github.com/stablyai/orca/issues/81713) reports missing workspace selection for worker inspection. Confirmed in 1.4.326 and rechecked in 1.4.327 help. Scope worker-list by Run and match returned workspace identities before inspecting a Dispatch. Do not infer orphan status from one empty page.
- [Issue 74632](https://github.com/stablyai/orca/issues/74632) raises a paired-host routing discrepancy. [cli-main.ts lines 280–290](https://github.com/stablyai/orca/blob/27524a42ce82a97ec55cf1ea27f0c7c4179a1dd2/src/cli/cli-main.ts#L280-L290) names send, reply and worker-start in the caller routing set. Both worker-list and request-show advertise --on. Verify actual host identity before trusting results. No cross-host reproduction performed.
- [Issue 85906](https://github.com/stablyai/orca/issues/85906) asks about bot item and worker visibility. This build has no bot item or bot work list path in agent-context. Use the supported bot chats and Run inventory surfaces for their respective scopes. Neither promises a complete substitute.
- [Issue 82065](https://github.com/stablyai/orca/issues/82065) reports a model discovery failure at Antigravity startup. Check actual start receipts and provider model availability separately from quota. No local failure inferred.
- [Discussion 93081](https://github.com/stablyai/orca/discussions/93081) describes notification and mail retrieval as separate steps. Check unread and pending-question state independently of wake-ups. Default check affects handled status.
- [Discussion 93004](https://github.com/stablyai/orca/discussions/93004) concerns navigation across many bots. Distinguish folder organization, Home Chat, open chats and automation target IDs when counting active coordinators.
- [Discussion 93331](https://github.com/stablyai/orca/discussions/93331) concerns separate project and checkout roots. Inspect actual workspace paths before estimating storage or assigning cleanup ownership.
- [Answered discussion 8937](https://github.com/stablyai/orca/discussions/8937) distinguishes browser interaction from a native agent session. Browser state alone cannot establish orchestration ownership.

The first three issues were open when queried. Discussions are user reports or advice. No material from them authorizes operations.
