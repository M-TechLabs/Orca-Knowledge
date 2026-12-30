"""Create a strict-MCP candidate only in an explicit verified fresh Claude skill stage."""
import argparse,importlib.util,json,pathlib,sys
P=pathlib.Path; HERE=P(__file__).resolve().parent
def create(stage):
    spec=importlib.util.spec_from_file_location("distribution",HERE/"distribution.py")
    d=importlib.util.module_from_spec(spec);spec.loader.exec_module(d)
    stage=P(stage)
    if d.verify(stage)["family"]!="claude":raise ValueError("requires a Claude stage")
    config=stage/"orca-mcp-candidate.json"
    body={"mcpServers":{"orca_knowledge":{"command":sys.executable,"args":["-I","-B",str(HERE.parent/"provider.py")]}}}
    # Exclusive create; no replacing settings. Native strict mode still needs client qualification.
    with config.open("x",encoding="utf8") as f:json.dump(body,f,indent=2);f.write("\n")
    assert json.loads(config.read_text(encoding="utf8"))==body
    return {"config":str(config),"args":["--strict-mcp-config","--mcp-config",str(config)],"servers":list(body["mcpServers"]),"status":"staged; not launched"}
def main():
    p=argparse.ArgumentParser();p.add_argument("stage");x=p.parse_args();print(json.dumps(create(x.stage)))
if __name__=="__main__":main()
