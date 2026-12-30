"""No-inference qualification of contract, bounds, integrity and stdio protocol."""
import importlib.util,json,subprocess,sys,tempfile,time,shutil
from pathlib import Path
here=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("knowledge_provider",here/"provider.py")
p=importlib.util.module_from_spec(spec);spec.loader.exec_module(p)
k=p.Knowledge()
assert len(k.cards)==9
good={"topic":"audit.worker-result","version":"1.4.328","mode":"procedure"}
sizes={}
for topic in k.cards:
    value=k.lookup({"topic":topic,"version":k.version})
    sizes[topic]=len(p.encode(value).encode())
    assert sizes[topic]<=p.MAX_PROCEDURE
    assert k.lookup({"topic":topic,"version":k.version})==value
ref=k.lookup({**good,"mode":"reference"})
assert len(p.encode(ref).encode())<=p.MAX_REFERENCE
bad=[{**good,"topic":"../../private"},{**good,"version":"1.4.327"},{**good,"path":"C:/Users/Public"},{**good,"mode":"shell"},{"topic":[],"version":k.version},{}]
for inp in bad:
    try: k.lookup(inp)
    except ValueError: pass
    else: raise AssertionError("invalid input accepted")
timings=[]
for i in range(200):
    t=time.perf_counter_ns();k.lookup(good);timings.append((time.perf_counter_ns()-t)/1e6)
timings.sort()
assert timings[189]<250, timings[189]
with tempfile.TemporaryDirectory() as tmp:
    root=Path(tmp)
    paths=["PUBLIC-MANIFEST.json","operational/cards.json","cli/CURRENT"]
    for c in k.cards.values():
        paths.extend(r["path"] for r in c["refs"])
        if "baseline" in c:paths.append(c["baseline"]["path"])
    for name in set(paths):
        target=root/name; target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p.ROOT/name,target)
    isolated=p.Knowledge(root)
    (root/"cli/CURRENT").write_text("1.4.327")
    try: isolated.lookup(good)
    except ValueError: pass
    else: raise AssertionError("pointer drift accepted")
    (root/"cli/CURRENT").write_text("1.4.328")
    (root/k.cards[good["topic"]]["refs"][0]["path"]).write_text("tampered")
    try: isolated.lookup(good)
    except ValueError: pass
    else: raise AssertionError("tamper accepted")
msgs=[
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"verification","version":"1"}}},
{"jsonrpc":"2.0","method":"notifications/initialized"},
{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}},
{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"lookup","arguments":good}},
{"jsonrpc":"2.0","id":4,"method":"tools/call","params":{"name":"lookup","arguments":{**good,"path":"secret"}}},
]
started=time.perf_counter()
proc=subprocess.run([sys.executable,"-I","-B",str(here/"provider.py")],input="\n".join(map(json.dumps,msgs))+"\n",capture_output=True,text=True,timeout=10,check=True)
out={x["id"]:x for x in map(json.loads,proc.stdout.splitlines())}
assert len(out)==4 and out[1]["result"]["serverInfo"]["name"]=="orca-operational-knowledge"
assert len(out[2]["result"]["tools"])==1 and out[2]["result"]["tools"][0]["annotations"]["readOnlyHint"]
assert not out[3]["result"]["isError"] and json.loads(out[3]["result"]["content"][0]["text"])==k.lookup(good)
assert out[4]["result"]["isError"]
print(json.dumps({"ok":True,"topics":len(sizes),"invalidInputsRejected":len(bad),"pointerDriftRejected":True,"sourceTamperRejected":True,"stdioProtocolPassed":True,"procedureBytes":sizes[good["topic"]],"maxProcedureBytes":max(sizes.values()),"baselineReferenceBytes":len(p.encode(ref).encode()),"warmMedianMs":round(timings[99],3),"warmP95Ms":round(timings[189],3),"coldProcessHandshakeAndCallsMs":round((time.perf_counter()-started)*1000,2),"inferenceTurns":0}))
