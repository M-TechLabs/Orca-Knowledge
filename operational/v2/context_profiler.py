"""Read bounded stage metadata and completed Codex JSONL usage; no inference or live access."""
import argparse,json,pathlib,re
P=pathlib.Path
def metadata(path):
    text=path.read_text(encoding="utf8")
    fm=text.split("---",2)
    if len(fm)!=3:raise ValueError("invalid skill frontmatter")
    fields={}
    for line in fm[1].strip().splitlines():
        k,sep,v=line.partition(":")
        if sep and k in ("name","description"):fields[k]=v.strip()
    if set(fields)!={"name","description"}:raise ValueError("missing metadata")
    return fields
def pack(path):
    p=json.loads((path/"PACK.json").read_text(encoding="utf8"))
    skills=[metadata(path/p["skillRoot"]/n/"SKILL.md") for n in p["skills"]]
    return {"skills":len(skills),"metadataBytes":sum(len((s["name"]+" "+s["description"]).encode()) for s in skills),
            "skillBodyBytes":sum((path/p["skillRoot"]/n/"SKILL.md").stat().st_size for n in p["skills"])}
def usage(path):
    if path.stat().st_size>10_000_000:raise ValueError("log exceeds bound")
    rows=[json.loads(l) for l in path.read_text(encoding="utf8").splitlines() if l.strip()]
    turns=[x["usage"] for x in rows if x.get("type")=="turn.completed"]
    if len(turns)!=1 or any(x.get("type") in ("turn.failed","error") for x in rows):raise ValueError("expected one successful turn")
    u=turns[0]; total=u["input_tokens"]; cached=u["cached_input_tokens"]
    if not 0<=cached<=total:raise ValueError("invalid usage")
    calls=[x["item"] for x in rows if x.get("type")=="item.completed" and x.get("item",{}).get("type") in ("mcp_tool_call","command_execution","web_search","file_change","collab_tool_call")]
    answers=[x["item"]["text"] for x in rows if x.get("type")=="item.completed" and x.get("item",{}).get("type")=="agent_message"]
    return {"input":total,"cached":cached,"uncached":total-cached,"output":u["output_tokens"],"toolCalls":len(calls),"finalAnswer":answers[-1] if answers else None}
def main():
    a=argparse.ArgumentParser();a.add_argument("kind",choices=["pack","usage"]);a.add_argument("path",type=P);x=a.parse_args()
    print(json.dumps(pack(x.path) if x.kind=="pack" else usage(x.path)))
if __name__=="__main__":main()
