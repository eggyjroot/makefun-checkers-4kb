import os,json;from urllib.request import urlopen as U
RC=[(i//4,2*(i%4)+i//4%2)for i in range(32)]
IX={v:i for i,v in enumerate(RC)};DR=((2,3),(0,1),(0,1,2,3))
NB=[[(IX.get((r+dr,c+dc),-1),IX.get((r+2*dr,c+2*dc),-1))for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1))]for r,c in RC]
def bits(x):
 while x:b=x&-x;yield b.bit_length()-1;x^=b
def gen(s):
 B,W,K,sd=s;own=[B,W][sd];opp=B^W^own;occ=B|W;caps=[]
 def dfs(cur,op,oc,pa,cp,kg):
  ex=0
  for d in DR[kg*2 or sd]:
   nb,ld=NB[cur][d]
   if ld>=0 and op>>nb&1 and not oc>>ld&1:
    ex=1
    if not kg and RC[ld][0]==7-7*sd:caps.append((pa+[ld],cp|1<<nb))
    else:dfs(ld,op^(1<<nb),oc^(1<<cur|1<<nb|1<<ld),pa+[ld],cp|1<<nb,kg)
  if not ex and cp:caps.append((pa,cp))
 for sq in bits(own):dfs(sq,opp,occ,[sq],0,K>>sq&1)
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
 B,W,K,sd=s;oc=B|W;sc=mb=mw=0;x=oc
 while x:
  b=x&-x;q=b.bit_length()-1;x^=b;kg=K>>q&1;w=W>>q&1;sc+=(1-2*w)*(PK if kg else(PB,PW)[w])[q];mo=(NM[q][2*kg or w]&~oc).bit_count();mb+=mo*(1-w);mw+=mo*w
 return(sc+sc*(24-oc.bit_count())//48+3*(mb-mw))*(1-2*sd)
TT={};H={};KL={};ND=BG=0
class Ab(Exception):pass
def order(s,mv,tm,pl=0):return sorted(mv,key=lambda m:(m!=tm,-(c:=m[1]).bit_count()-2*(c&s[2]).bit_count()-(m[0][-1]<4 or m[0][-1]>27),-H.get((m[0][0],m[0][-1]),0)-50*(m==KL.get(pl))))
def srch(s,d,a,b,pl,nc,gen=gen,apply=apply,order=order,ev=ev):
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
 tm=(ent:=TT.get(s))and ent[3]
 if ent and ent[0]>=d:
  ed,evv,fl,tm=ent
  if not fl:return evv
  a,b=(max(a,evv),b)if fl<2 else(a,min(b,evv))
  if a>=b:return evv
 mv=gen(s)
 if not mv:return-99999+pl
 if d>2 and not mv[0][1] and (s[0]|s[1]).bit_count()>6 and s[s[3]]&~s[2]:
  if -srch((s[0],s[1],s[2],1-s[3]),d-3,-b,-b+1,pl+1,nc+1)>=b:return b
 a0=a;best=-1e9;bm=mv[0]
 for i,m in enumerate(order(s,mv,tm,pl)):
  cn=(nc+1)*(not m[1])
  if not i:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  else:
   v=-srch(apply(s,m),d-1-(i>2<d and not m[1]),-a-1,-a,pl+1,cn)
   if a<v<b:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:k=(m[0][0],m[0][-1]);H[k]=H.get(k,0)+d*d;KL[pl]=m;break
 TT[s]=(d,best,(best>=b)+(best<=a0)*2,bm);return best
def best_move(s,budget,mv=None,nc=0):
 global ND,BG;ND=0;BG=budget;TT.clear();H.clear();KL.clear()
 mv=mv or gen(s)
 if not mv:return None,0,0
 bm,bs=mv[0],0
 for d in range(1,41):
  try:
   a=-1e9;cb=bm
   for m in order(s,mv,bm):
    v=-srch(apply(s,m),d-1,-1e9,-a,1,(nc+1)*(not m[1]))
    if v>a:a=v;cb=m
   bm,bs=cb,a
  except Ab:break
 return bm,bs,ND
mstr=lambda m:"".join(chr(97+RC[x][1])+str(RC[x][0]+1)for x in m[0])
def parse(t,sd):
 B=W=K=0
 for i,ch in enumerate(t):B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
 return(B,W,K,sd!="b")
post=lambda u,p,b:json.load(U(u+p,json.dumps(b).encode(),10))
def run_env(u):
 SP=0;g=post(u,"/game",{})
 while g["status"]=="your_move":
  s=parse(*g["position"].split()[:2])
  L=g["legal_moves"];mv=[m for m in gen(s)if mstr(m)in L]
  if mv[1:]:
   m,_,nd=best_move(s,int(min((4e4,1e5)[(s[0]|s[1]).bit_count()<13],max(3e3,(17e6-SP)/((24-g["game"])*30+20)))),mv,g["no_capture_plies"]);SP+=nd;mv=mstr(m)
  elif mv:mv=mstr(mv[0])
  else:mv=L[0]
  try:g=post(u,"/move",{"game":g["game"],"move":mv})
  except:g={"status":"over"}
  if g["status"]=="over":g=post(u,"/game",{})
if(u:=os.getenv("MAKEFUN_ENV_URL")):run_env(u)
