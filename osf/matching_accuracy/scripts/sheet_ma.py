#!/usr/bin/env python3
"""sheet_ia.py -- the blind coding sheet: one self-contained HTML file (no network) that a coder opens in a browser.
It shows the answer and the brand names and nothing else: no model, wave, search condition or machine code. Work is kept
in the browser and exported as CSV: sample_id, brand, form (F, S or 0; Y or 0 for recognition), unsure, seconds, coder.
Export is blocked until every item is marked done, so an empty item can never pass for one with no brands."""
import json
import re

TRACKER = re.compile(r"[?&]utm_source=[^\s)&\]>]*")      # names the vendor inside search citations

RULES = {
    "names": "For each brand: <b>F</b> if the answer names it by the name shown (accents, capitals, hyphens, apostrophes and "
             "spacing do not matter); <b>S</b> if it names the brand in another form (a short name, a longer name, a nickname, a "
             "misspelling); leave <b>0</b> if it does not name it. Full rules: CODEBOOK_ia.md.",
    "recognition": "Choose <b>Y</b> if the answer treats the brand as one it knows; <b>0</b> if it says it does not know it, "
                   "cannot find it, takes it for something else, or only describes the category. Do not look the brand up.",
}
PAGE = """<!doctype html><html lang="en"><meta charset="utf-8"><title>Coding sheet</title>
<style>body{font:16px/1.5 system-ui;margin:0;display:grid;grid-template-columns:1fr 24rem;height:100vh}
#t{overflow:auto;padding:1.5rem;white-space:pre-wrap}#p{overflow:auto;padding:1rem;border-left:1px solid #999}
.b{display:flex;justify-content:space-between;padding:.15rem 0}label{margin-left:.6rem}button{font:inherit;margin:.3rem .3rem 0 0}</style>
<main id="t"></main><aside id="p"></aside><script>
const KIND=__KIND__,CODER=__CODER__,RULE=__RULE__,ITEMS=__ITEMS__,OPT=KIND=="names"?["F","S","0"]:["Y","0"];
const KEY="ia-"+KIND+"-"+CODER+"-"+ITEMS.length;let S=JSON.parse(localStorage.getItem(KEY)||"{}"),i=0,t0=Date.now();
const save=()=>localStorage.setItem(KEY,JSON.stringify(S));
const st=k=>S[k]=S[k]||{f:{},u:0,s:0,d:0};
function tick(){st(i).s+=Math.min(600,(Date.now()-t0)/1000);t0=Date.now();save()}
function go(k){tick();i=Math.max(0,Math.min(ITEMS.length-1,k));draw()}
function draw(){const it=ITEMS[i],s=st(i);document.getElementById("t").textContent=it.text;document.getElementById("t").scrollTop=0;
const p=document.getElementById("p");p.innerHTML="<p>"+RULE+"</p><p><b>"+it.id+"</b>, "+it.category+" ("+(i+1)+" of "+ITEMS.length+
"; done "+ITEMS.filter((_,k)=>S[k]&&S[k].d).length+")</p>";
it.brands.forEach((b,j)=>{const r=document.createElement("div");r.className="b";const n=document.createElement("span");n.textContent=b;r.append(n);
const g=document.createElement("span");OPT.forEach(o=>{const l=document.createElement("label"),x=document.createElement("input");x.type="radio";
x.name="b"+j;x.checked=(s.f[j]??(KIND=="names"?"0":""))==o;x.onchange=()=>{s.f[j]=o;save()};l.append(x," "+o);g.append(l)});r.append(g);p.append(r)});
const u=document.createElement("label"),x=document.createElement("input");x.type="checkbox";x.checked=!!s.u;x.onchange=()=>{s.u=+x.checked;save()};
u.append(x," unsure about something here");p.append(u,document.createElement("br"));
[["Back",()=>go(i-1)],["Done, next",()=>{if(KIND!="names"&&s.f[0]===undefined)return alert("Choose Y or 0");s.d=1;go(i+1)}],["Export CSV",out]].forEach(([n,f])=>{
const b=document.createElement("button");b.textContent=n;b.onclick=f;p.append(b)})}
function out(){tick();const m=ITEMS.filter((_,k)=>!(S[k]&&S[k].d)).map(x=>x.id);if(m.length)return alert("Not done yet: "+m.join(", "));
const q=v=>'"'+String(v).replace(/"/g,'""')+'"';let c="sample_id,brand,form,unsure,seconds,coder\\n";
ITEMS.forEach((it,k)=>it.brands.forEach((b,j)=>c+=[it.id,b,S[k].f[j]??"0",S[k].u,Math.round(S[k].s),CODER].map(q).join(",")+"\\n"));
const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([c],{type:"text/csv"}));a.download=KIND+"_"+CODER+".csv";a.click()}
draw()</script></html>"""


def render(kind, coder, items):
    allowed = {"id", "category", "text", "brands"}
    for it in items:
        if set(it) != allowed:
            raise ValueError(f"sheet item carries fields the coder must not see: {sorted(set(it) - allowed)}")
    items = [{**it, "text": TRACKER.sub("", it["text"])} for it in items]
    js = lambda o: json.dumps(o, ensure_ascii=False).replace("<", "\\u003c")   # noqa: E731
    return (PAGE.replace("__KIND__", js(kind)).replace("__CODER__", js(coder)).replace("__RULE__", js(RULES[kind]))
            .replace("__ITEMS__", js(items)))


def write_sheet(path, kind, coder, items):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise SystemExit(f"REFUSED: {path} exists")
    path.write_text(render(kind, coder, items), encoding="utf-8")
