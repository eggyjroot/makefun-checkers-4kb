import os,json;from urllib.request import urlopen as U
RC=[(i//4,2*(i%4)+i//4%2)for i in range(32)]
IX={v:i for i,v in enumerate(RC)};DR=((2,3),(0,1),(0,1,2,3));G=IX.get
NB=[[(G((r+dr,c+dc),-1),G((r+2*dr,c+2*dc),-1))for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1))]for r,c in RC]
def dfs(cur,op,oc,pa,cp,kg,sd,cp2):
 ex=0
 for d in DR[kg*2 or sd]:
  nb,ld=NB[cur][d]
  if ld>=0<op>>nb&1 and not oc>>ld&1:
   ex=1
   if not kg and ld//4==7-7*sd:cp2.append((pa+[ld],cp|1<<nb))
   else:dfs(ld,op^(1<<nb),oc^(1<<cur|1<<nb|1<<ld),pa+[ld],cp|1<<nb,kg,sd,cp2)
 if not ex and cp:cp2.append((pa,cp))
def gen(s):
 B,W,K,sd=s;own=(B,W)[sd];opp=B^W^own;occ=B|W;caps=[];r=[];o=own
 while o:
  sq=(o&-o).bit_length()-1;o&=o-1;dfs(sq,opp,occ,[sq],0,K>>sq&1,sd,caps)
  for d in DR[2*(K>>sq&1)or sd]:
   if(x:=NB[sq][d][0])>=0 and not occ>>x&1:r.append(([sq,x],0))
 return caps or r
def apply(s,m):
 B,W,K,sd=s;pa,cp=m;a,z=pa[0],pa[-1]
 kg=K>>a&1;K&=~((1<<a)|cp)
 if sd<1:B^=1<<a|1<<z;W&=~cp
 else:W^=1<<a|1<<z;B&=~cp
 if kg or z//4==7-7*sd:K|=1<<z
 return(B,W,K,1-sd)
PB=[100+(0,0,2,4,7,11,16,0)[r]+3*(1<c<6)*(1<r<6)-(c%7<1)+(8*(c%4==2)+4*(c==4))*(not r)for r,c in RC]
PK=[144+3*(min(c,7-c)+min(r,7-r))for r,c in RC]
PW=PB[::-1]
def ev(s):
 B,W,K,sd=s;oc=B|W;sc=0
 while oc:
  q=(oc&-oc).bit_length()-1;oc&=oc-1;sc+=(1-2*(w:=W>>q&1))*(PK if K>>q&1 else(PB,PW)[w])[q]
 return(sc+sc*(24-(B|W).bit_count())//96)*(1-2*sd)
TT={};H={};ND=BG=EN=0
Ab=Exception
def order(s,mv,tm,pl=0):return sorted(mv,key=lambda m:(m!=tm,-(c:=m[1]).bit_count()-2*(c&s[2]).bit_count()-((z:=m[0][-1])<4 or z>27),-H.get((m[0][0],z),0)))
EG={}
Eg=Exception
def eg(s,nc=0,a=-99999,b=99999):
 global EN;EN+=1
 if EN>15e3:raise Eg
 if nc>39:return 0
 if(k:=(s,nc))in EG:return EG[k]
 mv=order(s,gen(s),None)
 if not mv:return-90000
 best=-99999
 for m in mv:
  v=-eg(apply(s,m),(nc+1)*(not m[1]),-b,-a)
  if v>best:best=v;a=max(a,v)
  if a>=b:break
 EG[k]=best;return best
def srch(s,d,a,b,pl,nc,gen=gen,apply=apply,order=order):
 global ND;ND+=1
 if ND>BG:raise Ab
 if nc>=40:return 0
 if d<1:
  mv=gen(s)
  if not mv:return-99999+pl
  if not mv[0][1]:return min(b,max(a,ev(s)))
  for m in order(s,mv,None,pl):
   v=-srch(apply(s,m),-1,-b,-a,pl+1,0)
   if v>=b:return b
   if v>a:a=v
  return a
 ent=TT.get(s)
 if ent and ent[0]>=d:
  a,b=(max(a,ent[1]),b)if ent[2]<2 else(a,min(b,ent[1]))
  if a>=b or not ent[2]:return ent[1]
 mv=gen(s)
 if not mv:return-99999+pl
 if(s[0]|s[1]).bit_count()<5:
  try:return eg(s,nc)
  except Eg:return ev(s)
 d+=not mv[1:]
 a0=a;best=-1e9;bm=mv[0]
 for i,m in enumerate(order(s,mv,ent and ent[3],pl)):
  cn=(nc+1)*(not m[1])
  if not i:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  else:
   v=-srch(apply(s,m),d-1-(i>2<d and not m[1]),-a-1,-a,pl+1,cn)
   if a<v<b:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  if v>best:best=v;bm=m;a=max(a,v)
  if a>=b:k=(m[0][0],m[0][-1]);H[k]=H.get(k,0)+d*d;break
 TT[s]=(d,best,(best>=b)+(best<=a0)*2,bm);return best
def best_move(s,budget,mv=None,nc=0):
 global ND,BG,EN;ND=EN=0;BG=budget
 TT.clear();H.clear()
 mv=mv or gen(s);bm=mv[0]if mv else None;bs=0
 for d in range(1,41):
  try:
   a=-1e9;cb=bm
   for m in order(s,mv,bm):
    v=-srch(apply(s,m),d-1,-1e9,-a,1,(nc+1)*(not m[1]))
    if v>a:a=v;cb=m
   bm,bs=cb,a
  except:break
 return bm,bs,ND
mstr=lambda m:"".join(chr(97+RC[x][1])+str(x//4+1)for x in m[0])
def parse(t,sd):
 B=W=K=0
 for i,ch in enumerate(t):B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
 return(B,W,K,sd!="b")
def run_env(u):
 SP=0;g=json.load(U(u+"/game",b"{}",10))
 while g["status"][0]=="y":
  s=parse(*g["position"].split()[:2])
  mv=[m for m in gen(s)if mstr(m)in g["legal_moves"]]
  if mv[1:]:
   m,_,nd=best_move(s,int(min((3e4,6e4)[(s[0]|s[1]).bit_count()<13],max(3e3,(7e6-SP)/(740-g["game"]*30)))),mv,g["no_capture_plies"]);SP+=nd;mv=mstr(m)
  elif mv:mv=mstr(mv[0])
  else:mv=g["legal_moves"][0]
  try:g=json.load(U(u+"/move",json.dumps({"game":g["game"],"move":mv}).encode(),10))
  except:g={"status":"over"}
  if g["status"][0]=="o":g=json.load(U(u+"/game",b"{}",10))
if(u:=os.getenv("MAKEFUN_ENV_URL")):run_env(u)
