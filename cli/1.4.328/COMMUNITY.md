# Community cross-checks for Orca 1.4.328

The issue and pull request states below were checked on 30 December 2026. The discussion notes retain the previous 29 December evaluation. Community reports guide local verification. They cannot grant permission.

- [Issue 81713](https://github.com/stablyai/orca/issues/81713) remains open. Local help has no workspace selector for worker-list or worker-show. Page the intended Run and resolve the returned workspace identity.
- [Issue 74632](https://github.com/stablyai/orca/issues/74632) remains open. The [caller routing decision](https://github.com/stablyai/orca/blob/4f816346f01766765b7f5898dac160e3fed0160a/src/cli/cli-main.ts#L285-L294) still names send, reply and worker-start. The advertised paired --on behavior of worker-list and request-show was not tested across hosts. Verify the host before relying on either result.
- [Issue 85906](https://github.com/stablyai/orca/issues/85906) remains open. The normal registry omits bot item and work paths. Their installed help and tagged definitions are in the [supplement](INDEX.md#additional-help). A list of chats or workers cannot enumerate these items.
- [Issue 82065](https://github.com/stablyai/orca/issues/82065) remains open. Compare the live Antigravity model catalog, the launch receipt and actual worker separately. Quota availability cannot resolve a missing or ambiguous model.
- [Change 94593](https://github.com/stablyai/orca/pull/94593) is closed. This build returned exit 1 for an explicit nonexistent Run. The real Run returned distinct dispatches over two pages.
- [Change 93870](https://github.com/stablyai/orca/pull/93870) is closed. Preserve and read back the entire precheck when editing its timeout. No schedule edit was needed to test the release.

## Discussions retained from the prior check

- [Discussion 93081](https://github.com/stablyai/orca/discussions/93081) describes notification and mail retrieval as separate steps. Check unread and pending-question state independently of wake-ups. Default check affects handled status.
- [Discussion 93004](https://github.com/stablyai/orca/discussions/93004) concerns navigation across many bots. Distinguish folder organization, Home Chat, open chats and automation target IDs when counting active coordinators.
- [Discussion 93331](https://github.com/stablyai/orca/discussions/93331) concerns separate project and checkout roots. Inspect actual workspace paths before estimating storage or assigning cleanup ownership.
- [Answered discussion 8937](https://github.com/stablyai/orca/discussions/8937) distinguishes browser interaction from a native agent session. Browser state alone cannot establish orchestration ownership.
