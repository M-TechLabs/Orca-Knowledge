"""Inspect actual Codex skills/list without thread/start or inference."""
import argparse,json,os,pathlib,queue,subprocess,tempfile,threading,time
P=pathlib.Path
def probe(command,stages,host=False):
    stages=[p.resolve(strict=True) for p in stages]
    with tempfile.TemporaryDirectory(prefix="orca-context-probe-") as tmp:
        env=os.environ.copy()
        if not host:env["CODEX_HOME"]=tmp
        messages=queue.Queue()
        with open(os.devnull,"w",encoding="utf8") as err:
            p=subprocess.Popen(command+["app-server"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=err,text=True,encoding="utf8",env=env,cwd=tmp)
            def read():
                for line in p.stdout:
                    try:messages.put(json.loads(line))
                    except ValueError:pass
            reader=threading.Thread(target=read,daemon=True);reader.start()
            def call(method,params,ident=None):
                m={"jsonrpc":"2.0","method":method,"params":params}
                if ident is not None:m["id"]=ident
                p.stdin.write(json.dumps(m)+"\n");p.stdin.flush()
                if ident is None:return
                deadline=time.monotonic()+20
                while time.monotonic()<deadline:
                    try:r=messages.get(timeout=max(.01,deadline-time.monotonic()))
                    except queue.Empty:break
                    if r.get("id")==ident and ("result" in r or "error" in r):
                        if "error" in r:raise RuntimeError(method+" failed")
                        return r["result"]
                raise TimeoutError(method)
            try:
                call("initialize",{"clientInfo":{"name":"orca-context-profiler","version":"2.0.0"}},1)
                call("initialized",{})
                result=call("skills/list",{"cwds":[str(s) for s in stages],"forceReload":True},2)
                if len(result["data"])!=len(stages):raise ValueError("incomplete discovery")
                rows=[]
                for path,row in zip(stages,result["data"]):
                    desired=set(json.loads((path/"PACK.json").read_text(encoding="utf8"))["skills"])
                    enabled=[x for x in row["skills"] if x.get("enabled",True)]
                    local=[x for x in enabled if P(x["path"]).is_relative_to(path)]
                    names={x["name"] for x in local}
                    inherited=[x for x in enabled if not P(x["path"]).is_relative_to(path)]
                    rows.append({"role":json.loads((path/"PACK.json").read_text())["role"],"stageFound":len(names),"stageExact":names==desired,"extraEnabled":len(inherited),"totalEnabled":len(enabled),"metadataBytes":sum(len((x["name"]+" "+x.get("description","")).encode()) for x in enabled),"errors":len(row.get("errors",[]))})
                return {"isolatedHome":not host,"rows":rows,"inferenceTurns":0}
            finally:
                p.stdin.close()
                try:p.wait(timeout=5)
                except subprocess.TimeoutExpired:p.terminate();p.wait(timeout=5)
                reader.join(timeout=5)
                if reader.is_alive():raise RuntimeError("client shutdown not confirmed")
def main():
    a=argparse.ArgumentParser();a.add_argument("--stage",action="append",type=P,required=True);a.add_argument("--host",action="store_true",help="Explicitly inspect host-native config, no model turns");a.add_argument("command",nargs="+");x=a.parse_args()
    print(json.dumps(probe(x.command,x.stage,x.host)))
if __name__=="__main__":main()
