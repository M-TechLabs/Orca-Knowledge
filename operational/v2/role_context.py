"""Bounded first-turn context attribution and opt-in Codex terminal profile plan.
No model startup, settings changes, prompt output, or runtime authorization.
"""
import argparse
import json
import pathlib
import re

MAX_BYTES=10_000_000
NAMES={"functions","clock","collaboration","mcp__cua_repl"}
def size(value):
    return len(json.dumps(value,ensure_ascii=False,separators=(",",":")).encode("utf-8"))
def textsize(value):
    return len(value.encode("utf-8"))
def enum(value):
    return value if isinstance(value,str) and re.fullmatch(r"[A-Za-z0-9_.-]{1,80}",value) else None
def attribute(path):
    with path.open("rb") as handle:
        data=handle.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES:raise ValueError("rollout exceeds bound")
    rows=[json.loads(line) for line in data.decode("utf-8-sig").splitlines() if line.strip()]
    if not rows or rows[0].get("type")!="session_meta":raise ValueError("missing session metadata")
    completes=[r["payload"] for r in rows if r.get("type")=="event_msg" and r.get("payload",{}).get("type")=="task_complete"]
    contexts=[r["payload"] for r in rows if r.get("type")=="turn_context"]
    usage=[r["payload"]["info"]["total_token_usage"] for r in rows if r.get("type")=="event_msg" and r.get("payload",{}).get("type")=="token_count" and r["payload"].get("info")]
    if len(completes)!=1 or len(contexts)!=1 or not usage:raise ValueError("expected one completed native turn")
    u=usage[-1]
    inp,cached,out,total=[u[k] for k in ("input_tokens","cached_input_tokens","output_tokens","total_tokens")]
    if any(type(x) is not int or x<0 for x in (inp,cached,out,total)) or cached>inp or total<inp:raise ValueError("invalid usage")
    dev=[]; user=[]; schemas={}; seen=set(); updates=0; started_reply=False
    for r in rows:
        if r.get("type")!="response_item":continue
        p=r.get("payload",{})
        if p.get("type")=="message" and p.get("role")=="assistant":
            started_reply=True
        if started_reply:continue
        if p.get("type") not in ("message","additional_tools"):continue
        if p.get("id"):
            if p["id"] in seen:continue
            seen.add(p["id"])
        if p["type"]=="additional_tools":
            updates+=1
            if updates>1:raise ValueError("dynamic initial tool list; cannot attribute one catalog")
            for ns in p.get("tools",[]):
                name=ns.get("name")
                key=name if name in NAMES else "other"
                s=schemas.setdefault(key,{"name":key,"toolCount":0,"serializedBytes":0})
                s["toolCount"]+=len(ns.get("tools",[]))
                s["serializedBytes"]+=size(ns)
        elif p.get("role") in ("developer","user"):
            blocks=[textsize(c["text"]) for c in p.get("content",[]) if c.get("type")=="input_text" and isinstance(c.get("text"),str)]
            (dev if p["role"]=="developer" else user).append(blocks)
    ctx=contexts[0]
    return {"input":inp,"cachedInput":cached,"uncachedInput":inp-cached,"output":out,"total":total,
            "nativeDurationMs":completes[0].get("duration_ms"),"timeToFirstTokenMs":completes[0].get("time_to_first_token_ms"),
            "model":enum(ctx.get("model")),"effort":enum(ctx.get("effort")),"serviceTier":enum(ctx.get("service_tier")),
            "approval":enum(ctx.get("approval_policy")),"sandbox":enum(ctx.get("sandbox_policy",{}).get("type")),
            "developerBlocksBytes":dev,"userBlocksBytes":user,"toolNamespaces":list(schemas.values()),
            "baseMetadataBytesNonadditive":size(rows[0]["payload"].get("base_instructions",{})),
            "note":"Recorded client byte counts, not component model tokens. Metadata/world_state excluded from additive block totals. Tool list excludes later updates."}

def plan(role,*,family,version,orca_version,model,effort,surface,session,fast,sandbox,mode,enabled=False,independent_task=False,no_tools=False):
    # Caller declarations are not runtime proof; this produces args only.
    eligible=(enabled is True and independent_task is True and family=="codex" and version=="0.180.0" and
              orca_version=="1.4.328" and model=="gpt-6-luna" and effort=="medium" and surface=="terminal" and
              session=="new" and fast=="off" and sandbox=="read-only" and mode=="canary")
    flags=[]
    if eligible and role=="memory-light":flags=["--no-read-memories"]
    elif eligible and role=="no-tool-lean" and no_tools is True:
        flags=["--no-subagents","--disable","multi_agent_v2","--disable","computer_use","--disable","plugins","--no-read-memories"]
    return {"decision":"canary-plan" if flags else "skip","args":flags,"authority":"Plan only; no dispatch or production authorization. Rollback is omission of these flags on a future fresh session."}
def main():
    p=argparse.ArgumentParser()
    s=p.add_subparsers(dest="command",required=True)
    a=s.add_parser("attribute");a.add_argument("rollout",type=pathlib.Path)
    q=s.add_parser("plan");q.add_argument("role")
    for k in ("family","version","orca-version","model","effort","surface","session","fast","sandbox","mode"):q.add_argument("--"+k,default="")
    q.add_argument("--enabled",action="store_true");q.add_argument("--independent-task",action="store_true");q.add_argument("--no-tools",action="store_true")
    x=vars(p.parse_args());command=x.pop("command")
    print(json.dumps(attribute(x["rollout"]) if command=="attribute" else plan(**x),separators=(",",":")))
if __name__=="__main__":main()
