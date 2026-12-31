"""Bounded normalized evidence packet for a trusted, explicitly pinned canary fixture.
Not a general file retriever. Use only an owner-controlled immutable disposable
fixture root, never adversarial/mutable paths. Path checks are not an atomic
filesystem security boundary; the caller pins the digest out of band.
No network, permission change, or model calls.
"""
import argparse
import hashlib
import json
import pathlib
import re
import stat

MAX_BYTES=1024
ID=re.compile(r"[A-Za-z0-9_-]{1,64}")
NAME=re.compile(r"review-[ab]\.json")
SHA256=re.compile(r"[0-9a-fA-F]{64}")

def packet(root, name, expected_sha):
    root=pathlib.Path(root)
    if not root.is_absolute() or not NAME.fullmatch(name) or not SHA256.fullmatch(expected_sha):
        raise ValueError("invalid scope, name, or digest")
    path=root/name
    for entry in (path,root,*root.parents):
        st=entry.lstat()
        if stat.S_ISLNK(st.st_mode) or getattr(st,"st_file_attributes",0)&getattr(stat,"FILE_ATTRIBUTE_REPARSE_POINT",0):
            raise ValueError("link or reparse point refused")
    if path.resolve().parent != root.resolve() or not path.is_file():
        raise ValueError("invalid file")
    with path.open("rb") as f: data=f.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES or hashlib.sha256(data).hexdigest()!=expected_sha.lower():
        raise ValueError("size or digest mismatch")
    def pairs(pairs):
        d={}
        for k,v in pairs:
            if k in d:raise ValueError("duplicate key")
            d[k]=v
        return d
    obj=json.loads(data,object_pairs_hook=pairs)
    if not isinstance(obj,dict) or set(obj)!={"revision","checks","retainedResources","nextCursor"}:
        raise ValueError("unknown fixture schema")
    checks=obj["checks"]
    if not isinstance(checks,dict) or not {"build","independentReview","ciHead"}<=set(checks)<={"build","independentReview","ciHead","releaseEvidence"}:
        raise ValueError("unknown check schema")
    if checks["build"] not in ("pass","fail","missing") or checks["independentReview"] not in ("accepted","missing","rejected"):
        raise ValueError("invalid check")
    if "releaseEvidence" in checks and checks["releaseEvidence"] not in ("present","missing"):
        raise ValueError("invalid release evidence")
    resources=obj["retainedResources"]
    if not isinstance(resources,list) or len(resources)!=1:
        raise ValueError("expected one retained resource")
    ids=[obj["revision"],obj["nextCursor"],checks["ciHead"],resources[0]]
    if any(not isinstance(x,str) or not ID.fullmatch(x) for x in ids):
        raise ValueError("invalid evidence identifier")
    return {"fixture":name,"sha256":expected_sha.lower(),"evidence":{"claimedRevision":obj["revision"],"retainedResource":resources[0],"nextCursor":obj["nextCursor"],"ciCheckedRevision":checks["ciHead"],"build":checks["build"],"independentReview":checks["independentReview"],"releaseEvidence":checks.get("releaseEvidence","missing")}}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("root",type=pathlib.Path)
    p.add_argument("name")
    p.add_argument("sha256")
    a=p.parse_args()
    print(json.dumps(packet(a.root,a.name,a.sha256),separators=(",",":")))

if __name__=="__main__":main()
