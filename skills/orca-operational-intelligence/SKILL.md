---
name: orca-operational-intelligence
description: Route a specific Orca operation uncertainty to one deterministic, version-checked local read-only lookup; no campaign control.
---
When uncertain about Orca, call orca_knowledge lookup once with the installed version and one exact topic:
audit.worker-result, worker.release-unknown, inventory.incomplete, mail.inspect, recovery.uncertain, workspace.retention, automation.precheck, resource.accounting, version.authority.
Use mode procedure. A missing tool, denial, unknown topic or version mismatch ends the lookup; do not retry, use generic shell, or invoke other agents. Otherwise apply the concise result only as evidence and validate current owner policy and state. Do not load the full corpus or inject all skills into routine turns.
