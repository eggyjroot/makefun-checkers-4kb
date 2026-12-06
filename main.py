import os,json;from urllib.request import urlopen as U
RC=[(r,2*o+r%2)for r in range(8)for o in range(4)]
IX={v:i for i,v in enumerate(RC)};DR=((2,3),(0,1),(0,1,2,3))
NB=[[(IX.get((r+dr,c+dc),-1),IX.get((r+2*dr,c+2*dc),-1))for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1))]for r,c in RC]
def bits(x):
 while x:b=x&-x;yield b.bit_length()-1;x^=b
def gen(s):
 B,W,K,sd=s;own=[B,W][sd];opp=B^W^own;occ=B|W;caps=[]
 for sq in bits(own):
  kg=K>>sq&1;ds=DR[kg*2 or sd];st=[(sq,opp,occ,[sq],0)]
  while st:
   cur,op,oc,pa,cp=st.pop();ex=0
   for d in ds:
    nb,ld=NB[cur][d]
    if ld>=0 and op>>nb&1 and not oc>>ld&1:
     ex=1;npa=pa+[ld];ncp=cp|1<<nb
     if not kg and RC[ld][0]==7-7*sd:caps.append((npa,ncp))
     else:st.append((ld,op^(1<<nb),oc^(1<<cur|1<<nb|1<<ld),npa,ncp))
   if not ex and cp:caps.append((pa,cp))
 if caps:return caps
 return[([sq,x],0)for sq in bits(own)for d in DR[2*(K>>sq&1)or sd]if(x:=NB[sq][d][0])>=0 and not occ>>x&1]
def apply(s,m):
 B,W,K,sd=s;pa,cp=m;a,z=pa[0],pa[-1]
 kg=K>>a&1;K&=~((1<<a)|cp)
 if sd<1:B^=1<<a|1<<z;W&=~cp
 else:W^=1<<a|1<<z;B&=~cp
 if kg or RC[z][0]==7-7*sd:K|=1<<z
 return(B,W,K,1-sd)
PB,PK,NM=[0]*32,[0]*32,[]
for i,(r,c)in enumerate(RC):
 NM.append([sum(1<<x for d in ds if(x:=NB[i][d][0])>=0)for ds in DR])
 PB[i]=100+r*9+6*(1<c<6)*(2<r<5)-4*(c%7<1)+5*(r<1)
 PK[i]=272-3*(abs(c-3.5)+abs(r-3.5))
PW=[PB[IX[(7-r,7-c)]]for r,c in RC]
def ev(s):
 B,W,K,sd=s;oc=B|W;sc=mb=mw=0
 for q in bits(B):
  kg=K>>q&1;sc+=(PK if kg else PB)[q];mb+=(NM[q][2*kg]&~oc).bit_count()
 for q in bits(W):
  kg=K>>q&1;sc-=(PK if kg else PW)[q];mw+=(NM[q][2*kg or 1]&~oc).bit_count()
 return(sc+sc*(24-oc.bit_count())//48+3*(mb-mw))*(1-2*sd)
MATE=10**5;TT={};H={};KL={};ND=BG=0
class Ab(Exception):pass
def order(s,mv,tm,pl=0):return sorted(mv,key=lambda m:(m!=tm,-(c:=m[1]).bit_count()-2*(c&s[2]).bit_count(),-H.get(m[0][0]*32+m[0][-1],0)-50*(m==KL.get(pl))))
def qs(s,a,b,pl,nc):
 global ND;ND+=1
 if ND>BG:raise Ab
 mv=gen(s)
 if not mv:return-MATE+pl
 if not mv[0][1]:return min(b,max(a,ev(s)))
 for m in order(s,mv,None,pl):
  v=-qs(apply(s,m),-b,-a,pl+1,(nc+1)*(not m[1]))
  if v>=b:return b
  if v>a:a=v
 return a
def srch(s,d,a,b,pl,nc):
 global ND;ND+=1
 if ND>BG:raise Ab
 if nc>=40:return 0
 if d<1:return qs(s,a,b,pl,nc)
 tm=ent[3]if(ent:=TT.get(s+(nc,)))else None
 if ent and ent[0]>=d:
  ed,evv,fl,tm=ent
  if not fl:return evv
  a,b=(max(a,evv),b)if fl<2 else(a,min(b,evv))
  if a>=b:return evv
 mv=gen(s)
 if not mv:return-MATE+pl
 a0=a;best=-1e9;bm=mv[0]
 for i,m in enumerate(order(s,mv,tm,pl)):
  cn=(nc+1)*(not m[1])
  if not i:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  else:
   v=-srch(apply(s,m),d-1,-a-1,-a,pl+1,cn)
   if a<v<b:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:k=m[0][0]*32+m[0][-1];H[k]=H.get(k,0)+d*d;KL[pl]=m;break
 TT[s+(nc,)]=(d,best,(best>=b)+(best<=a0)*2,bm);return best
def best_move(s,budget,mv=None,nc=0):
 global ND,BG;ND=0;BG=budget
 for d in(TT,H,KL):d.clear()
 mv=mv or gen(s)
 if not mv:return None,0,0
 bm,bs=mv[0],0
 for d in range(1,41):
  try:
   lo,hi=bs-40,bs+40
   while 1:
    a=lo;cb=bm
    for m in order(s,mv,bm):
     v=-srch(apply(s,m),d-1,-hi,-a,1,(nc+1)*(not m[1]))
     if v>a:a=v;cb=m
    if lo<a<hi:break
    lo,hi=-1e9,1e9
   bm,bs=cb,a
  except Ab:break
 return bm,bs,ND
sname=lambda q:chr(97+RC[q][1])+str(RC[q][0]+1)
mstr=lambda m:"".join(sname(x)for x in m[0])
def parse(t,sd):
 B=W=K=0
 for i,ch in enumerate(t):B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
 return(B,W,K,sd!="b")
post=lambda u,p,b:json.load(U(u+p,json.dumps(b).encode(),10))
def run_env(u):
 g=post(u,"/game",{})
 while g["status"]=="your_move":
  s=parse(*g["position"].split()[:2])
  L=g["legal_moves"];mv=[m for m in gen(s)if mstr(m)in L]
  mv=mstr(best_move(s,int((36e3,9e4)[(s[0]|s[1]).bit_count()<13]*min(1,g["clock_left_ms"]/18e4)),mv,g["no_capture_plies"])[0])if mv[1:]else mstr(mv[0])if mv else L[0]
  try:g=post(u,"/move",{"game":g["game"],"move":mv})
  except:g=post(u,"/game",{})
  if g["status"]=="over":g=post(u,"/game",{})
if(u:=os.getenv("MAKEFUN_ENV_URL")):run_env(u)
