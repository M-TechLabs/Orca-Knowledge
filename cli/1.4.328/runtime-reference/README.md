# Orca 1.4.328 runtime notes


## Worker origin and terminal accounting

- Read the current item owner, exact UID, open status, assignment and link count before making a claim. Keep long histories local. The limit is 1,000 links across all types in [bot-items.ts, line 72](src/shared/bots/items/bot-items.ts).
- [worker-origin.ts, lines 41–61](src/main/runtime/rpc/methods/bots/items/worker-origin.ts) checks closure and link capacity. An existing link can be reused for a valid continuation. [worker-start-method.ts, lines 97–101](src/main/runtime/rpc/methods/orchestration/worker/worker-start-method.ts) checks the origin before preparation. An absent receipt cannot prove that nothing started.

## Scheduler and accounts

- The [automation runner](src/main/automations/dispatch/automation-launch-runner.ts) records a failed precheck before dispatch. Inspect the final state, outer message, exit, stdout, stderr, truncation, timeout, chat ID and dispatch timestamps together. A campaign-specific intentional skip requires its exact expected receipt. An unavailable usage field by itself proves nothing about model activity.
- [Earlier attempts](src/main/automations/dispatch/earlier-run-waits.ts) and [restart recovery](src/main/automations/dispatch/automation-restart-catch-up.ts) affect overlap. Confirm the existing schedule, recurrence, timezone, latest run and next invocation after a restart.
- The [account switch setting](src/main/persistence/applying-settings/automatic-account-switch-settings-update.ts) is distinct from recovering the same account after a refresh. Preserve route, allowance, speed, reasoning settings and model evidence separately. A healthy account does not prove that a particular model or tool is exposed.

## Windows and data retention

- Check the [Windows directory guard](src/main/updater/lifecycle/windows-update-install-directory.ts) and the actual registered path. Verify the signed package and subsequent executable, version and settings separately.
- Read [workspace chat cleanup](src/main/workspaces/cleanup/chat-history/deleted-workspace-chat-history-sweep.ts) before any cleanup. Verify the Orca chat and provider transcript options independently. A missing checkout never proves its conversation can be discarded.

Public edition: local campaign-specific lines omitted.
