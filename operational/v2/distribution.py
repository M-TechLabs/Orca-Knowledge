"""Stage and verify managed skill packs. Never install into existing agent or bot homes."""
import argparse, hashlib, json, os, pathlib, stat, tempfile
P=pathlib.Path
ROOT=P(__file__).resolve().parents[2]
HERE=P(__file__).resolve().parent
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def plain(p):
    s=p.lstat()
    return not p.is_symlink() and not (getattr(s,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",1024))
def config():
    m=json.loads((ROOT/"PUBLIC-MANIFEST.json").read_text(encoding="utf-8-sig"))
    source=HERE/"roles.json"
    if m.get("operational/v2/roles.json")!=digest(source): raise ValueError("role manifest drift")
    c=json.loads(source.read_text(encoding="utf8"))
    if (ROOT/"cli/CURRENT").read_text(encoding="utf-8-sig").strip()!=c["version"]: raise ValueError("version drift")
    return m,c
def plan(role,family):
    m,c=config()
    if role not in c["roles"] or family not in c["adapters"]: raise ValueError("unsupported role or family")
    names=c["roles"][role]
    if len(names)!=len(set(names)):raise ValueError("duplicate role entries")
    entries={}
    for n in names:
        if not n.startswith("orca-") or not n.replace("-","").isalnum():raise ValueError("invalid skill name")
        rel=f"skills/{n}/SKILL.md"
        f=ROOT/rel
        if not all(plain(p) for p in (f,f.parent,f.parent.parent)) or digest(f)!=m.get(rel):raise ValueError("source drift")
        entries[n]=m[rel]
    return {"role":role,"family":family,"version":c["version"],"skillRoot":c["adapters"][family],"skills":entries}
def stage(role,family,parent):
    parent=P(parent).resolve(strict=True)
    if not parent.is_dir():raise ValueError("parent must exist")
    p=plan(role,family)
    dst=P(tempfile.mkdtemp(prefix="orca-v2-"+role+"-",dir=parent))
    root=dst/p["skillRoot"]
    for n,h in p["skills"].items():
        target=root/n/"SKILL.md";target.parent.mkdir(parents=True,exist_ok=False)
        target.write_bytes((ROOT/"skills"/n/"SKILL.md").read_bytes())
        if digest(target)!=h:raise ValueError("copy drift")
    (dst/"PACK.json").write_text(json.dumps(p,indent=2)+"\n",encoding="utf8")
    result=verify(dst)
    return {"stage":str(dst),**result}
def verify(dst):
    dst=P(dst)
    if not plain(dst):raise ValueError("linked stage")
    marker=dst/"PACK.json"
    if not plain(marker):raise ValueError("linked manifest")
    p=json.loads(marker.read_text(encoding="utf8"))
    expected=plan(p["role"],p["family"])
    if p!=expected:raise ValueError("staging manifest drift")
    root=dst/p["skillRoot"]
    for ancestor in (root,root.parent):
        if not plain(ancestor):raise ValueError("linked skill root")
    if {x.name for x in root.iterdir()}!=set(p["skills"]):raise ValueError("unexpected/missing skill")
    for n,h in p["skills"].items():
        folder=root/n; file=folder/"SKILL.md"
        if not plain(folder) or not plain(file) or {x.name for x in folder.iterdir()}!={"SKILL.md"} or digest(file)!=h:raise ValueError("staged skill drift")
    # This verifies the pack only, not the harness's inherited/global sources.
    return {"ok":True,"role":p["role"],"family":p["family"],"count":len(p["skills"]),"skillNames":sorted(p["skills"]),"scope":"stage-only"}
def main():
    a=argparse.ArgumentParser()
    sp=a.add_subparsers(dest="op",required=True)
    for op in ("plan","stage"):
        s=sp.add_parser(op);s.add_argument("role");s.add_argument("family")
        if op=="stage":s.add_argument("parent")
    s=sp.add_parser("verify");s.add_argument("directory")
    x=a.parse_args()
    result=plan(x.role,x.family) if x.op=="plan" else stage(x.role,x.family,x.parent) if x.op=="stage" else verify(x.directory)
    print(json.dumps(result))
if __name__=="__main__":main()
