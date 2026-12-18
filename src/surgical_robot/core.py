"""ARA 2014 Surgical Robot Explainer core: transparent weighted scoring."""
import math
AGENT="ara2014"; PORT=20140; VERSION="1.0.0"; DATE="2026-12-18"
FIELDS=[('precision_mm', 2, 30, -1), ('latency_ms', 200, 20, -1), ('tremor_filter_pct', 100, 25, 1), ('human_override_pct', 100, 25, 1)]  # key, max, weight, sign
DCOEF=(14, 2, 0.07, 0.03, 0.02, 0)  # base, a, b, c, d, a*b
DEMO_ITEMS=[('Robotic-assisted laparoscopy console', 0.4, 80, 92, 100), ('Orthopedic guidance arm', 0.25, 60, 85, 95), ('Microsurgery teleoperation', 0.1, 120, 97, 100), ('Endoscopy navigation aid', 0.8, 95, 78, 90), ('Surgical training simulator', 1.2, 50, 70, 100)]
def _r1(v): return math.floor(v*10+0.5)/10
def _level(s): return "strong" if s>=75 else ("steady" if s>=55 else "review")
def analyze(items):
    if not isinstance(items,list) or not items: raise ValueError("items must be a non-empty list")
    rows=[]
    for it in items:
        if not isinstance(it,dict): raise ValueError("each item must be an object")
        name=it.get("name")
        if not isinstance(name,str) or not name.strip(): raise ValueError("item name is required")
        vals=[]
        for key,mx,wt,sign in FIELDS:
            v=it.get(key)
            if not isinstance(v,(int,float)) or isinstance(v,bool) or not math.isfinite(v) or v<0:
                raise ValueError("field %s must be a finite number >= 0"%key)
            vals.append(float(v))
        score=0.0; flags=[]
        for v,(key,mx,wt,sign) in zip(vals,FIELDS):
            r=min(v/mx,1.0); score+=wt*(r if sign>0 else 1-r)
            if sign<0 and v>0.75*mx: flags.append("watch:"+key)
        score=_r1(score)
        if score<45: flags.append("review")
        if score>=80: flags.append("strong")
        b,ca,cb,cc,cd,pr=DCOEF
        derived=_r1(b+ca*vals[0]+cb*vals[1]+cc*vals[2]+cd*vals[3]+pr*vals[0]*vals[1])
        rows.append({"name":name,"score":score,"level":_level(score),"derived":derived,"flags":flags})
    best=max(rows,key=lambda r:r["score"])
    return {"agent":AGENT,"date":DATE,"items":rows,"summary":{
        "count":len(rows),"average":_r1(sum(r["score"] for r in rows)/len(rows)),
        "best":best["name"],"caution":sum(1 for r in rows if r["score"]<55 or r["flags"]),
        "total_derived":_r1(sum(r["derived"] for r in rows))}}
def demo():
    return analyze([dict(name=it[0],**{f[0]:v for f,v in zip(FIELDS,it[1:])}) for it in DEMO_ITEMS])
def grafico():
    rows=demo()["items"]; out=['<svg xmlns="http://www.w3.org/2000/svg" width="640" height="360" viewBox="0 0 640 360">',
      '<rect width="640" height="360" fill="#0a1424"/><text x="30" y="40" fill="#ffffff" font-size="22" font-family="sans-serif">ARA 2014 · Surgical Robot Explainer</text>']
    for i,r in enumerate(rows):
        y=70+i*52; wd=int(r["score"]*5.2)
        out.append(f'<text x="30" y="{y+18}" fill="#dbe7f5" font-size="15" font-family="sans-serif">{r["name"][:38]}</text><rect x="30" y="{y+24}" width="520" height="14" rx="7" fill="#16263f"/><rect x="30" y="{y+24}" width="{wd}" height="14" rx="7" fill="#f59e0b"/><text x="560" y="{y+37}" fill="#38bdf8" font-size="16" font-family="sans-serif">{r["score"]:.1f}</text>')
    out.append("</svg>"); return "".join(out)+"\n"
