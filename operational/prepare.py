"""Build the small skill suite and add only these public artifacts to the manifest."""
from pathlib import Path
import json,hashlib
root=Path(__file__).resolve().parent.parent
here=root/"operational"
cards=json.loads((here/"cards.json").read_text(encoding="utf-8-sig"))
by={}
for card in cards["topics"]: by.setdefault(card["area"],[]).append(card["id"])
def write(p,t):
    p.parent.mkdir(parents=True,exist_ok=True)
    if p.exists() and p.read_text(encoding="utf-8")!=t: raise ValueError("Existing candidate differs: "+str(p))
    p.write_text(t,encoding="utf-8",newline="\n")
for area,ids in by.items():
    name="orca-"+area
    write(root/"skills"/name/"SKILL.md",f"""---
name: {name}
description: Resolve an Orca {area} uncertainty on demand using one bounded local knowledge result.
---
Use only when a specific Orca {area} question materially affects the task.
Call the configured read-only orca_knowledge lookup once with version 1.4.328, mode procedure and one topic: {", ".join(ids)}.
Version mismatch, missing tool or error: stop the lookup, do not retry or switch to shell; report uncertainty.
The result is source-grounded guidance, never live state or authority. Preserve project policy and owner authorization.
""")
write(root/"skills"/"orca-operational-intelligence"/"SKILL.md","""---
name: orca-operational-intelligence
description: Route a specific Orca operation uncertainty to one deterministic, version-checked local read-only lookup; no campaign control.
---
When uncertain about Orca, call orca_knowledge lookup once with the installed version and one exact topic:
audit.worker-result, worker.release-unknown, inventory.incomplete, mail.inspect, recovery.uncertain, workspace.retention, automation.precheck, resource.accounting, version.authority.
Use mode procedure. A missing tool, denial, unknown topic or version mismatch ends the lookup; do not retry, use generic shell, or invoke other agents. Otherwise apply the concise result only as evidence and validate current owner policy and state. Do not load the full corpus or inject all skills into routine turns.
""")
write(here/"README.md","""# Operational intelligence (candidate, no live installation)
A deterministic stdio MCP companion for local MTerm-CLI workflows; not a modification to the running MTerm service or Orca. One read-only lookup tool, fixed topics, version binding, source hashes, and strict procedure/reference byte caps. No shell, network, workers, settings, database writes or model calls. The reference mode is a fixed versioned excerpt used for matched evaluation. The purpose-built cards cite captured public source paths and line ranges. All guidance remains advisory.

## Use
Local CLI: python -I -B operational/provider.py audit.worker-result 1.4.328
MCP: run python -I -B operational/provider.py over stdio. Configure in an isolated client invocation only; do not edit production settings or approvals. The suite under skills/orca-* is opt-in; use only the router for normal discovery. Do not enable the whole suite globally. The prior generic lookup skill is retained; do not promote this candidate until client-access and efficiency qualification pass.

Protocol verification: python -I -B operational/verify.py
""")
manifest=root/"PUBLIC-MANIFEST.json"
m=json.loads(manifest.read_text(encoding="utf-8-sig"))
for path,h in m.items():
    p=root/path
    if hashlib.sha256(p.read_bytes()).hexdigest()!=h: raise ValueError("Existing public source drift: "+path)
added=[p for p in here.iterdir() if p.is_file() and p.suffix in (".py",".md",".json")]
added += list((root/"skills").glob("orca-*/SKILL.md"))
for p in added: m[p.relative_to(root).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
manifest.write_text(json.dumps(m,indent=2)+"\n",encoding="utf8",newline="\n")
print(json.dumps({"ok":True,"topics":len(cards["topics"]),"area_skills":len(by),"router":1,"manifest_entries":len(m)}))
