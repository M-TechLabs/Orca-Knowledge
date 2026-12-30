"""Local-only, read-only Orca guidance MCP companion for the MTerm workflow.
No shell, subprocess, network, live Orca, arbitrary file access, or model calls.
"""
import hashlib,json,re,sys,time
from pathlib import Path

ROOT=Path(__file__).resolve().parent.parent
HERE=ROOT/"operational"
MAX_REQUEST=32768
MAX_PROCEDURE=1500
MAX_REFERENCE=3400
SUPPORTED={"2024-11-05","2025-03-26","2025-06-18","2025-11-25"}
def encode(obj): return json.dumps(obj,ensure_ascii=True,separators=(",",":"))
def digest(b): return hashlib.sha256(b).hexdigest()
class Knowledge:
    def __init__(self,root=ROOT):
        self.root=Path(root).resolve()
        self.manifest=json.loads((self.root/"PUBLIC-MANIFEST.json").read_text(encoding="utf-8-sig"))
        self.data=json.loads(self.checked("operational/cards.json").decode("utf-8-sig"))
        self.version=self.data["version"]
        self.cards={x["id"]:x for x in self.data["topics"]}
        if len(self.cards)!=len(self.data["topics"]): raise ValueError("duplicate card")
        self.check_version(self.version)
        for card in self.cards.values():
            if not re.fullmatch(r"[a-z0-9.-]{1,64}",card["id"]): raise ValueError("invalid topic")
            for ref in card["refs"]: self.checked(ref["path"])
            if "baseline" in card: self.checked(card["baseline"]["path"])
    def checked(self,path):
        # Only caller-independent, manifest-bound source references from the static registry.
        if path not in self.manifest: raise ValueError("source missing from public manifest")
        resolved=(self.root/path).resolve()
        if not resolved.is_relative_to(self.root): raise ValueError("source path outside repository")
        b=resolved.read_bytes()
        if digest(b)!=self.manifest[path]: raise ValueError("source integrity mismatch")
        return b
    def check_version(self,version):
        if version!=self.version or (self.root/"cli"/"CURRENT").read_text().strip()!=self.version:
            raise ValueError("VERSION_MISMATCH: use matching native help; stop lookup")
    def lookup(self,args):
        if not isinstance(args,dict) or set(args)-{"topic","version","mode"} or not {"topic","version"}<=set(args):
            raise ValueError("Expected topic/version and optional mode only")
        topic=args["topic"];version=args["version"];mode=args.get("mode","procedure")
        if not all(isinstance(x,str) for x in (topic,version,mode)) or mode not in ("procedure","reference"):
            raise ValueError("Invalid topic, version, or mode")
        self.check_version(version)
        if topic not in self.cards: raise ValueError("UNKNOWN_TOPIC: stop; do not retry")
        card=self.cards[topic]
        # Integrity checked again for every hit, including live pointer drift.
        for ref in card["refs"]: self.checked(ref["path"])
        if mode=="reference":
            if "baseline" not in card: raise ValueError("No fixed reference excerpt for topic")
            ref=card["baseline"]; lines=self.checked(ref["path"]).decode("utf-8-sig").splitlines()
            text="\n".join(lines[ref["start"]-1:ref["end"]])
            result={"version":self.version,"topic":topic,"mode":mode,"evidence":text,"source":ref["path"]+":"+str(ref["start"])+"-"+str(ref["end"])}
            limit=MAX_REFERENCE
        else:
            result={"version":self.version,"topic":topic,"mode":mode,"guidance":card["summary"],"sources":[r["path"]+":"+r["lines"] for r in card["refs"]],"authority":"Reference only; no permission or runtime proof."}
            limit=MAX_PROCEDURE
        if len(encode(result).encode())>limit: raise ValueError("RESPONSE_BUDGET: stop; card needs review")
        return result
    def schema(self):
        return {"name":"lookup","description":"One version-matched Orca procedure or fixed reference excerpt. Read-only, no live state. Do not retry failures.","inputSchema":{"type":"object","properties":{"topic":{"type":"string","enum":list(self.cards)},"version":{"type":"string","enum":[self.version]},"mode":{"type":"string","enum":["procedure","reference"],"default":"procedure"}},"required":["topic","version"],"additionalProperties":False},"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}}

def dispatch(k,req):
    if not isinstance(req,dict) or req.get("jsonrpc")!="2.0" or not isinstance(req.get("method"),str):
        return {"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Invalid request"}}
    if "id" not in req: return None
    ident=req["id"]; method=req["method"]; params=req.get("params",{})
    def result(x): return {"jsonrpc":"2.0","id":ident,"result":x}
    def error(code,msg): return {"jsonrpc":"2.0","id":ident,"error":{"code":code,"message":msg}}
    if method=="initialize":
        offered=params.get("protocolVersion") if isinstance(params,dict) else None
        return result({"protocolVersion":offered if offered in SUPPORTED else "2025-03-26","capabilities":{"tools":{}},"serverInfo":{"name":"orca-operational-knowledge","version":"1.0.0"}})
    if method=="ping": return result({})
    if method=="tools/list": return result({"tools":[k.schema()]})
    if method=="tools/call":
        if not isinstance(params,dict) or params.get("name")!="lookup": return error(-32602,"Unknown tool")
        try:
            value=k.lookup(params.get("arguments",{}))
            return result({"content":[{"type":"text","text":encode(value)}],"isError":False})
        except (ValueError,OSError,KeyError,UnicodeError) as e:
            # Fixed bounded error; never expose local paths or raw source.
            msg=str(e)
            safe=msg if isinstance(e,ValueError) and len(msg)<160 and not any(x in msg for x in ("/","\\",":\\")) else "LOOKUP_UNAVAILABLE: stop"
            return result({"content":[{"type":"text","text":safe}],"isError":True})
    return error(-32601,"Method not found")
def main():
    k=Knowledge()
    if len(sys.argv)>1:
        if len(sys.argv) not in (3,4): raise SystemExit("Usage: provider.py TOPIC VERSION [procedure|reference]")
        try: print(encode(k.lookup({"topic":sys.argv[1],"version":sys.argv[2],"mode":sys.argv[3] if len(sys.argv)==4 else "procedure"})))
        except ValueError as e: print(encode({"ok":False,"error":str(e)})); raise SystemExit(2)
        return
    while True:
        line=sys.stdin.buffer.readline(MAX_REQUEST+1)
        if not line: break
        if len(line)>MAX_REQUEST:
            print(encode({"jsonrpc":"2.0","id":None,"error":{"code":-32600,"message":"Request too large"}}),flush=True);break
        try: response=dispatch(k,json.loads(line))
        except (ValueError,TypeError,KeyError):
            response={"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Invalid request"}}
        if response is not None: print(encode(response),flush=True)
if __name__=="__main__": main()
