import json,os,re
W=re.compile(r"[^\W_]+")
O=dict(happy="yay",sad="sorry",tired="rest",anxious="breathe",angry="vent",excited="woohoo",lonely="company",bored="game")
def nm(s):return[w for w in W.findall(s)if w[0].isupper()and w!="I"]
def sv(d):
 n=d.get("name","");h=d.get("history",[])or[];m=d.get("message","");mw={w.lower()for w in W.findall(m)}
 rc=[];seen=set()
 for l in h:
  if l[:6]=="user: ":
   x=l[6:];lw={w.lower()for w in W.findall(x)}
   if any(len(w)>2 and w in lw for w in mw):
    for q in nm(x):
     if q not in seen:seen.add(q);rc.append(q)
 pv=[]
 for l in h:
  if l[:11]=="companion: ":pv=[w.lower()for w in W.findall(l[11:])]
 tail="ok"
 while 1:
  r=" ".join([n+",",O.get(d.get("mood"),"yay")]+(["-",", ".join(rc)]if rc else[])+[tail])
  if[w.lower()for w in W.findall(r)]!=pv:break
  tail+=" ok"
 mn=list(dict.fromkeys(nm(m)))
 rm=["noted "+x for x in mn[:10]]if len(mn)<=10 else[("noted "+", ".join(mn[i:i+5]))[:100]for i in range(0,len(mn),5)]
 return{"reply":r[:400],"remember":rm}
d=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output");os.makedirs(o,exist_ok=True)
for f in sorted(os.listdir(d)):
 if f.endswith(".in"):
  a=sv(json.loads(open(os.path.join(d,f),encoding="utf-8").readline()))
  open(os.path.join(o,f[:-3]+".out"),"w",encoding="utf-8").write(json.dumps(a,ensure_ascii=False,separators=(",",":")))
