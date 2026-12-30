"""No-prompt ACP discovery in a credential-free scratch environment."""
import argparse,json,os,pathlib,queue,subprocess,tempfile,threading,time
P=pathlib.Path
def probe(stage,command):
    stage=stage.resolve(strict=True)
    desired=set(json.loads((stage/"PACK.json").read_text(encoding="utf8"))["skills"])
    base={k:v for k,v in os.environ.items() if k.upper() in {"SYSTEMROOT","WINDIR","PATH","PATHEXT","COMSPEC","PROGRAMFILES","PROGRAMFILES(X86)","SYSTEMDRIVE","PROCESSOR_ARCHITECTURE","NUMBER_OF_PROCESSORS"}}
    # Explicit scratch environment; never pass inherited auth variables or login requests.
    with tempfile.TemporaryDirectory(prefix="orca-acp-discovery-",ignore_cleanup_errors=True) as tmp:
        home=P(tmp);env=base.copy()
        for key in ["HOME","USERPROFILE","APPDATA","LOCALAPPDATA","XDG_CONFIG_HOME","XDG_DATA_HOME","XDG_CACHE_HOME","TEMP","TMP"]:
            loc=home/key.lower();loc.mkdir(exist_ok=True);env[key]=str(loc)
        messages=queue.Queue();names=set();initialized=False;new=False;reason="no catalog update"
        p=subprocess.Popen(command,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True,encoding="utf8",cwd=stage,env=env)
        def read():
            for line in p.stdout:
                try:messages.put(json.loads(line))
                except ValueError:pass
        reader=threading.Thread(target=read,daemon=True);reader.start()
        def send(m):p.stdin.write(json.dumps(m)+"\n");p.stdin.flush()
        try:
            send({"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":1,"clientCapabilities":{},"clientInfo":{"name":"orca-isolated-qualification","version":"1.0"}}})
            deadline=time.monotonic()+12
            while time.monotonic()<deadline:
                try:r=messages.get(timeout=.4)
                except queue.Empty:
                    if p.poll() is not None:reason="client exited";break
                    continue
                if r.get("id")==1:
                    if "error" in r:reason="initialize rejected";break
                    initialized=True;send({"jsonrpc":"2.0","id":2,"method":"session/new","params":{"cwd":str(stage),"mcpServers":[]}})
                elif r.get("id")==2:
                    if "error" in r:reason="session/new rejected";break
                    new=True
                elif r.get("method")=="session/update":
                    upd=r.get("params",{}).get("update",{})
                    if upd.get("sessionUpdate")=="available_commands_update":
                        names|={str(x.get("name","")).lstrip("/") for x in upd.get("availableCommands",[])}
                        if desired<=names:reason="role skills advertised";break
                elif "id" in r and "method" in r:
                    send({"jsonrpc":"2.0","id":r["id"],"error":{"code":-32601,"message":"No external requests authorized"}})
        finally:
            p.stdin.close()
            try:p.wait(timeout=5)
            except subprocess.TimeoutExpired:p.terminate();p.wait(timeout=5)
            reader.join(timeout=5)
            if reader.is_alive():raise RuntimeError("child shutdown not confirmed")
        return {"initialized":initialized,"newSession":new,"roleSkillsFound":sorted(names&desired),"otherCommands":len(names-desired),"reason":reason,"inferenceTurns":0}
if __name__=="__main__":
    a=argparse.ArgumentParser();a.add_argument("--stage",required=True,type=P);a.add_argument("command",nargs=argparse.REMAINDER);x=a.parse_args()
    cmd=x.command[1:] if x.command and x.command[0]=="--" else x.command
    if not cmd:raise SystemExit("explicit ACP command required")
    print(json.dumps(probe(x.stage,cmd)))
