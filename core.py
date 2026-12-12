# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
import copy,hashlib
def run(d):
    g=d["workflow"];tn=ident(d["text_node"]);sn=ident(d["seed_node"])
    if not isinstance(g,dict) or not 1<=len(g)<=200 or len(json.dumps(g,allow_nan=False))>262144:raise ValueError("workflow limit")
    for k,v in g.items():
        ident(k)
        if not isinstance(v,dict) or not isinstance(v.get("inputs"),dict) or not isinstance(v.get("class_type"),str):raise ValueError("API graph required")
    if g[tn]["class_type"]!="CLIPTextEncode" or g[sn]["class_type"]!="KSampler" or not isinstance(g[tn]["inputs"].get("text"),str) or type(g[sn]["inputs"].get("seed")) is not int:raise ValueError("unsupported selector")
    out=[];seen=set()
    for x in rows(d["variations"],16):
        t=text(x["prompt"],1000);s=num(x["seed"],0,2**63-1);p=copy.deepcopy(g);p[tn]["inputs"]["text"]=t;p[sn]["inputs"]["seed"]=s
        sha=hashlib.sha256(json.dumps(p,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()).hexdigest()
        if sha in seen:raise ValueError("duplicate job")
        seen.add(sha);out.append({"job_id":sha,"request":{"prompt":p}})
    return {"jobs":out,"count":len(out)}
