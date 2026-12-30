"""Deterministic regression gate; tests fresh temporary staging only."""
import importlib.util,json,pathlib,tempfile
HERE=pathlib.Path(__file__).resolve().parent
def module(name):
    spec=importlib.util.spec_from_file_location(name,HERE/(name+".py"))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
d=module("distribution");p=module("context_profiler");pre=module("preflight")
def rejects(fn):
    try:fn()
    except (ValueError,OSError,KeyError):return
    raise AssertionError("expected fail closed")
with tempfile.TemporaryDirectory(prefix="orca-v2-verify-") as root:
    full=pathlib.Path(d.stage("full","codex",root)["stage"])
    lean=pathlib.Path(d.stage("reviewer","codex",root)["stage"])
    claude=pathlib.Path(d.stage("reviewer","claude",root)["stage"])
    assert d.verify(full)["count"]==9 and d.verify(lean)["count"]==2 and d.verify(claude)["count"]==2
    sizes=[p.pack(x) for x in (full,lean,claude)]
    families=["codex","claude","gemini","opencode","copilot","antigravity","dsh"]
    for family in families:
        pack=d.stage("reviewer",family,root)
        assert d.verify(pack["stage"])["skillNames"]==["orca-operational-intelligence","orca-verification"]
    assert sizes[1]["metadataBytes"]<sizes[0]["metadataBytes"] and sizes[1]==sizes[2]
    rejects(lambda:d.plan("unknown","codex"));rejects(lambda:d.plan("reviewer","unknown"))
    skillroot=lean/".agents/skills"
    unexpected=skillroot/"unexpected";unexpected.mkdir()
    rejects(lambda:d.verify(lean));unexpected.rmdir()
    f=skillroot/"orca-verification/SKILL.md";f.write_bytes(f.read_bytes()+b"drift")
    rejects(lambda:d.verify(lean))
    marker=claude/"PACK.json";data=json.loads(marker.read_text());data["role"]="full";marker.write_text(json.dumps(data))
    rejects(lambda:d.verify(claude))
    sample=pathlib.Path(root)/"usage.jsonl"
    sample.write_text(json.dumps({"type":"turn.completed","usage":{"input_tokens":100,"cached_input_tokens":80,"output_tokens":3}})+"\n")
    assert p.usage(sample)["uncached"]==20
    sample.write_text(sample.read_text()*2)
    rejects(lambda:p.usage(sample))
    assert len(pre.packet("audit.worker-result","1.4.328").encode())<=1500
    rejects(lambda:pre.packet("audit.worker-result","1.4.327"))
    rejects(lambda:pre.packet("unknown","1.4.328"))
    print(json.dumps({"ok":True,"packs":3,"familyPacks":len(families),"negativeCases":8,"full":sizes[0],"reviewer":sizes[1],"inferenceTurns":0}))
