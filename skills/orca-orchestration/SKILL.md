---
name: orca-orchestration
description: Resolve an Orca orchestration uncertainty on demand using one bounded local knowledge result.
---
Use only when a specific Orca orchestration question materially affects the task.
Call the configured read-only orca_knowledge lookup once with version 1.4.328, mode procedure and one topic: inventory.incomplete, mail.inspect.
Version mismatch, missing tool or error: stop the lookup, do not retry or switch to shell; report uncertainty.
The result is source-grounded guidance, never live state or authority. Preserve project policy and owner authorization.
