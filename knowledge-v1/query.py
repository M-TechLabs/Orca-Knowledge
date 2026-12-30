"""Read-only local knowledge search. Explicit build is the only write operation."""
import argparse, hashlib, json, re, sqlite3, sys, time, uuid
from pathlib import Path
from collections import Counter

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
DB=HERE/"search.sqlite"
SCOPES=("cli","skills","web","source","technical","release","community","policy")

def sha(b): return hashlib.sha256(b).hexdigest()
def readj(p): return json.loads(p.read_text(encoding="utf-8-sig"))
def pointers():
    s=(ROOT/"CURRENT").read_text().strip()
    v=(ROOT/"cli"/"CURRENT").read_text().strip()
    if not re.fullmatch(r"\d{8}T\d{6}Z",s) or not re.fullmatch(r"\d+\.\d+\.\d+",v):
        raise ValueError("Invalid snapshot pointer")
    return s,v
def connect(p=DB):
    return sqlite3.connect(p.as_uri()+"?mode=ro",uri=True)
def emit(x):
    print(json.dumps(x,ensure_ascii=True,separators=(",",":")))
def parts(text, title):
    lines=text.splitlines()
    start=0; heading=title; size=0; fence=False
    for i,line in enumerate(lines):
        match=re.match(r"^#{1,6}\s+(.+)",line) if not fence else None
        if i>start and (match or i-start>=65 or size+len(line)>4200):
            yield heading,start+1,i,"\n".join(lines[start:i])
            start=i; size=0
        if match: heading=match.group(1)[:150]
        size+=len(line)+1
        if re.match(r"^\s*\x60{3,}",line): fence=not fence
    if start<len(lines):
        yield heading,start+1,len(lines),"\n".join(lines[start:])
def inputs(s,v):
    cli=ROOT/"cli"/v
    web=ROOT/"snapshots"/s
    rev=readj(cli/"github"/"provenance.json")["commit"]
    def entry(p,scope,kind,url="",version=v,commit=rev,status="version-matched"):
        return (p,scope,kind,url,version,commit,status)
    index=(cli/"INDEX.md").read_text(encoding="utf-8-sig")
    urls={}
    for line in index.splitlines():
        m=re.search(r"\]\((help/[^)]+|supplement/[^)]+)\).*?\[source\]\((https://[^)]+)\)",line)
        if m: urls[m[1]]=m[2]
    for folder in ("help","supplement"):
        for p in sorted((cli/folder).glob("*.txt")):
            yield entry(p,"cli","captured-help",urls.get(p.relative_to(cli).as_posix(),""))
    for name in ("FLAGS.md","COMMUNITY.md","ORCHESTRATION.md","root-help.txt","runtime-reference/README.md"):
        p=cli/name
        if p.exists(): yield entry(p,"community" if name=="COMMUNITY.md" else "cli","reference")
    for p in sorted((cli/"guides").rglob("*.md")):
        yield entry(p,"skills","bundled-guide",status="version-matched-skill")
    for dirname in ("github","runtime-reference"):
        folder=cli/dirname
        provenance=readj(folder/"provenance.json")
        for path in sorted(provenance["blobs"]):
            p=folder/path
            if p.suffix not in (".ts",".tsx",".md",".json",".js",".mjs"): continue
            url="https://github.com/stablyai/orca/blob/"+rev+"/"+path
            yield entry(p,"source","pinned-source",url,status="upstream-implementation")
    yield entry(cli/"changes.json","cli","version-diff")
    for row in readj(web/"manifest.json")["pages"]:
        yield entry(web/row["path"],"web","website",row["url"],"website:"+s,"","website-snapshot")
    for row in readj(HERE/"upstream"/"provenance.json"):
        p=HERE/"upstream"/row["path"]
        if sha(p.read_bytes())!=row["sha256"]: raise ValueError("Upstream hash drift: "+str(p))
        if row.get("git_blob"):
            b=p.read_bytes()
            # GitHub UTF-8 source can be written with normalized CRLF; compare LF bytes.
            normalized=b.replace(b"\r\n",b"\n")
            if not any(hashlib.sha1(b"blob "+str(len(x)).encode()+b"\0"+x).hexdigest()==row["git_blob"] for x in (b,normalized)):
                raise ValueError("Git blob mismatch: "+str(p))
        scope="release" if row["kind"]=="release" else "technical"
        yield entry(p,scope,row["kind"],row["url"],row["version"],row.get("commit",""),row["status"])
    for name in ("AUTHORITY.md","START-HERE.md","LESSONS.md"):
        yield entry(HERE/name,"policy","local-guidance",version="local",commit="",status="advisory")

def build():
    s,v=pointers()
    temp=HERE/("build-"+uuid.uuid4().hex+".sqlite")
    db=sqlite3.connect(temp)
    counts=Counter(); seen=set()
    try:
        db.execute("create table meta(key text primary key,value text)")
        db.execute("create table files(path text primary key,sha256 text,scope text,kind text,url text,version text,commit_sha text,status text)")
        db.execute("create table sections(id text primary key,path text,start integer,end integer,heading text)")
        db.execute("create virtual table search using fts5(id UNINDEXED, heading, body, path, scope UNINDEXED, version UNINDEXED)")
        for p,scope,kind,url,version,commit,status in inputs(s,v):
            p=p.resolve()
            if str(p) in seen: continue
            seen.add(str(p))
            raw=p.read_bytes(); digest=sha(raw); text=raw.decode("utf-8-sig")
            db.execute("insert into files values (?,?,?,?,?,?,?,?)",(str(p),digest,scope,kind,url,version,commit,status))
            counts[scope+":files"]+=1
            for heading,lo,hi,chunk in parts(text,p.name):
                if not chunk.strip(): continue
                ident=sha((str(p)+"\0"+digest+"\0"+str(lo)+"\0"+str(hi)).encode())[:24]
                db.execute("insert into sections values (?,?,?,?,?)",(ident,str(p),lo,hi,heading))
                db.execute("insert into search values (?,?,?,?,?,?)",(ident,heading,chunk,p.name,scope,version))
                counts[scope+":sections"]+=1
        db.executemany("insert into meta values (?,?)",[("snapshot",s),("version",v),("schema","1")])
        db.commit()
        if db.execute("pragma integrity_check").fetchone()!=("ok",): raise ValueError("integrity error")
        if db.execute("select count(*) from sections").fetchone()!=db.execute("select count(*) from search").fetchone(): raise ValueError("index mismatch")
        db.close()
        temp.replace(DB)
    except BaseException:
        db.close()
        temp.unlink(missing_ok=True)
        raise
    emit({"ok":True,"snapshot":s,"version":v,"counts":dict(counts)})
def current(db):
    meta=dict(db.execute("select key,value from meta"))
    if (meta["snapshot"],meta["version"])!=pointers(): raise ValueError("Corpus pointer changed; rebuild explicitly")
    return meta
def validated(path,digest):
    raw=Path(path).read_bytes()
    if sha(raw)!=digest: raise ValueError("Source changed; rebuild explicitly: "+path)
    return raw.decode("utf-8-sig")
def search(args):
    terms=[x for x in args.terms if x.strip()]
    if not terms or len(" ".join(terms))>240: raise ValueError("Supply 1-240 characters of search text")
    phrase=lambda x:'"'+x.replace('"','""')+'"'
    q=" AND ".join(map(phrase,terms))
    with connect() as db:
        meta=current(db)
        clauses=["search match ?"]; params=[q]
        if args.scope:
            clauses.append("search.scope=?");params.append(args.scope)
        else:
            clauses.append("search.scope!='mjobs'")
        if args.version:
            clauses.append("search.version=?");params.append(args.version)
        else:
            clauses.append("(search.scope!='release' or search.version=?)");params.append(meta["version"])
        sql="""select search.id,sections.heading,sections.path,sections.start,sections.end,files.sha256,files.scope,files.kind,files.url,files.version,files.commit_sha,files.status,snippet(search,2,'[',']','...',32)
        from search join sections on search.id=sections.id join files on sections.path=files.path where """+" AND ".join(clauses)+" order by bm25(search,0,8,1,3,0,0),sections.path,sections.start limit ?"
        params.append(args.limit*6)
        rows=db.execute(sql,params).fetchall()
        fallback=False
        if not rows and len(terms)==1 and len(terms[0].split())>1:
            params[0]=" AND ".join(map(phrase,terms[0].split())); rows=db.execute(sql,params).fetchall(); fallback=True
        keys="id heading path start end sha256 scope kind url version commit status excerpt".split()
        hits=[]; seen_hits=set()
        for row in rows:
            hit=dict(zip(keys,row))
            if hit["scope"]=="skills":
                components=Path(hit["path"]).parts
                skill=components[components.index("guides")+1]
                key=(hit["scope"],hit["version"],skill,hit["heading"].casefold())
            else:
                key=(hit["path"],hit["start"])
            if key in seen_hits: continue
            seen_hits.add(key)
            validated(hit["path"],hit["sha256"])
            hit["excerpt"]=hit["excerpt"][:650]
            hits.append(hit)
            if len(hits)>=args.limit: break
        emit({"ok":True,"version":meta["version"],"fallback":fallback,"hits":hits,"note":"Evidence only; not authority. Open only needed IDs."})
def section(args):
    with connect() as db:
        current(db)
        row=db.execute("select s.path,s.start,s.end,s.heading,f.sha256,f.scope,f.url,f.version,f.commit_sha,f.status from sections s join files f on s.path=f.path where id=?",(args.id,)).fetchone()
        if row is None: raise ValueError("Unknown section ID")
        path,lo,hi,heading,digest,scope,url,version,commit,status=row
        if scope=="mjobs" and args.scope!="mjobs": raise ValueError("Explicit --scope mjobs is required for private local operating references")
        lines=validated(path,digest).splitlines()
        body="\n".join(lines[lo-1:hi]); limit=args.max_chars
        emit({"ok":True,"id":args.id,"heading":heading,"path":path,"start":lo,"end":hi,"sha256":digest,"scope":scope,"url":url,"version":version,"commit":commit,"status":status,"complete":len(body)<=limit,"text":body[:limit]})
def health():
    with connect() as db:
        meta=current(db)
        if db.execute("pragma integrity_check").fetchone()!=("ok",): raise ValueError("integrity error")
        for path,digest in db.execute("select path,sha256 from files"): validated(path,digest)
        counts=dict(db.execute("select scope,count(*) from files group by scope"))
        sections=dict(db.execute("select scope,count(*) from search group by scope"))
        emit({"ok":True,**meta,"files":counts,"sections":sections,"database_bytes":DB.stat().st_size})
def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    sub.add_parser("build",help="Explicitly rebuild local index; does not touch Orca.")
    sub.add_parser("health",help="Verify source hashes and index integrity.")
    q=sub.add_parser("search");q.add_argument("terms",nargs="+");q.add_argument("--scope",choices=SCOPES);q.add_argument("--version");q.add_argument("--limit",type=int,choices=range(1,6),default=3)
    o=sub.add_parser("open");o.add_argument("id");o.add_argument("--scope",choices=SCOPES);o.add_argument("--max-chars",type=int,choices=range(500,6001),default=4200,metavar="500..6000")
    a=p.parse_args()
    if a.command=="build": build()
    elif a.command=="health": health()
    elif a.command=="search": search(a)
    else: section(a)
if __name__=="__main__":
    try: main()
    except (OSError,ValueError,KeyError,sqlite3.Error) as e:
        emit({"ok":False,"error":str(e)})
        sys.exit(2)
