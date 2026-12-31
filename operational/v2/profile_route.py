"""Fail-closed route selection for disposable Orca terminal-command canaries.
No subprocess, environment edits, prompt injection, or production authorization.
The caller is responsible for checking the actual workspace and runtime.
"""
import argparse
import json
import re
from role_context import plan

TOPICS = {
    "audit.worker-result.no-tools": ("no-tool-lean", False),
    "resource.accounting.no-tools": ("no-tool-lean", False),
    "audit.evidence.packet": ("memory-light", False),
    "audit.evidence.read-only": ("memory-light", True),
}

def route(topic, *, transport, workspace_scope, needs_tools, enabled=False,
          independent_task=False, family="", version="", orca_version="",
          model="", effort="", session="", fast="", sandbox="", mode="",
          service_tier="", approval="", web_search="", packet_verified=False, packet_digest=""):
    def hold(reason):
        return {"decision":"hold","transport":transport,"profile":None,"args":[],
                "reason":reason,"productionAuthorized":False}
    if transport != "orca-terminal-command":
        return hold("No qualified per-launch profile/Fast control for this transport; no fallback")
    if workspace_scope != "disposable" or session != "new":
        return hold("Only a fresh disposable workspace is eligible")
    if not enabled:
        return hold("Opt-in disabled; omit profile arguments on future fresh baseline")
    if (service_tier,approval,web_search)!=("default","never","disabled"):
        return hold("Required default service tier, never approval, and disabled web search not declared")
    if topic=="audit.evidence.packet":
        if packet_verified is not True or not isinstance(packet_digest,str) or not re.fullmatch(r"[0-9a-fA-F]{64}",packet_digest):
            return hold("Missing caller-attested pinned packet digest")
    elif packet_verified or packet_digest:
        return hold("Unexpected packet metadata")
    expected = TOPICS.get(topic)
    if expected is None or type(needs_tools) is not bool or needs_tools != expected[1]:
        return hold("Unknown topic or capability mismatch")
    profile = expected[0]
    result = plan(profile, family=family, version=version, orca_version=orca_version,
        model=model, effort=effort, session=session, fast=fast, sandbox=sandbox,
        mode=mode, enabled=enabled, independent_task=independent_task,
        surface="terminal", no_tools=not needs_tools)
    if result["decision"] != "canary-plan":
        return hold("Unqualified runtime declarations or policy")
    return {"decision":"canary-plan","transport":transport,"profile":profile,
            "args":result["args"],"productionAuthorized":False,
            "packetDigest":packet_digest.lower() if packet_verified else None,
            "requiredLaunchControls":{"serviceTier":service_tier,"approval":approval,"webSearch":web_search},
            "authority":"Typed argument additions only. Verify actual launch scope, runtime and receipt independently."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("topic")
    for key in ("transport","workspace-scope","family","version","orca-version",
                "model","effort","session","fast","sandbox","mode","service-tier","approval","web-search","packet-digest"):
        p.add_argument("--"+key,default="")
    capabilities=p.add_mutually_exclusive_group(required=True)
    capabilities.add_argument("--needs-tools",dest="needs_tools",action="store_true")
    capabilities.add_argument("--no-tools",dest="needs_tools",action="store_false")
    p.add_argument("--packet-verified",action="store_true")
    p.add_argument("--enabled",action="store_true")
    p.add_argument("--independent-task",action="store_true")
    print(json.dumps(route(**vars(p.parse_args())),separators=(",",":")))

if __name__=="__main__":main()
