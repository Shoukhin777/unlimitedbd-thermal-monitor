# Created and owned by Shoukhin.
import json,re
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit:raise ValueError("invalid text")
    return x
from pathlib import Path
def run(d):
    warn=num(d["warning_mc"],-100000,200000);critical=num(d["critical_mc"],-100000,200000)
    if warn>=critical:raise ValueError("invalid threshold")
    out=[];seen=set()
    for x in rows(d["sensors"],256):
        i=ident(x["id"]);t=x["temperature_mc"]
        if i in seen:raise ValueError("duplicate sensor")
        seen.add(i)
        if t is None:s="unavailable"
        else:
            num(t,-100000,200000);s="critical" if t>=critical else "warning" if t>=warn else "normal"
        out.append({"id":i,"temperature_mc":t,"state":s})
    counts={s:sum(x["state"]==s for x in out) for s in ("normal","warning","critical","unavailable")}
    worst="critical" if counts["critical"] else "warning" if counts["warning"] else "unknown" if counts["unavailable"] or not out else "normal"
    return {"sensors":sorted(out,key=lambda x:x["id"]),"counts":counts,"worst":worst}
def collect(root=Path("/sys/class/thermal")):
    out=[]
    for p in sorted(root.glob("thermal_zone*"))[:256]:
        if not re.fullmatch(r"thermal_zone[0-9]{1,6}",p.name):continue
        try:
            with (p/"temp").open("rb") as f:b=f.read(64)
            v=int(b.strip())
            num(v,-100000,200000)
        except (OSError,ValueError):v=None
        out.append({"id":p.name,"temperature_mc":v})
    return out
