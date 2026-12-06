import os,json;from urllib.request import urlopen as U
RC=[(i//4,2*(i%4)+i//4%2)for i in range(32)]
DR=((2,3),(0,1),(0,1,2,3));G={v:i for i,v in enumerate(RC)}.get
NB=[[(G((r+dr,c+dc),-1),G((r+2*dr,c+2*dc),-1))for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1))]for r,c in RC]
def dfs(cur,op,oc,pa,cp,kg,sd,cp2):
 n0=len(cp2)
 for d in DR[kg*2 or sd]:
  nb,ld=NB[cur][d]
  if ld>=0<op>>nb&1 and not oc>>ld&1:
   if not kg and ld//4==7-7*sd:cp2.append((pa+[ld],cp|1<<nb))
   else:dfs(ld,op^(1<<nb),oc^(1<<cur|1<<nb|1<<ld),pa+[ld],cp|1<<nb,kg,sd,cp2)
 if len(cp2)==n0 and cp:cp2.append((pa,cp))
def gen(s):
 B,W,K,sd=s;own=(B,W)[sd];opp=B^W^own;occ=B|W;caps=[];r=[];o=own
 while o:
  sq=(o&-o).bit_length()-1;o&=o-1;dfs(sq,opp,occ,[sq],0,K>>sq&1,sd,caps)
  if not caps:
   for d in DR[2*(K>>sq&1)or sd]:
    if(x:=NB[sq][d][0])>=0 and not occ>>x&1:r.append(([sq,x],0))
 return caps or r
def apply(s,m):
 B,W,K,sd=s;pa,cp=m;a,z=pa[0],pa[-1];kg=K>>a&1;K&=~((1<<a)|cp);t=1<<a|1<<z;B,W=(B^t,W&~cp)if sd<1 else(B&~cp,W^t)
 if kg or z//4==7-7*sd:K|=1<<z
 return(B,W,K,1-sd)
PB=list(b'`bff_abc\\`ccacddceedggffjiigeedc');PK=list(b'uwyy{y~{{\x7f\x83\x80\x80\x87\x81~~\x81\x87\x80\x80\x83\x7f{{~y{yywu');PW=PB[::-1]
def psc(s):B,W,K,sd=s;return sum((1-2*(w:=W>>q&1))*(PK if K>>q&1 else(PB,PW)[w])[q]for q in range(32)if(B|W)>>q&1)
def dsc(s,m,sc):
 pa,cp=m;a,z=pa[0],pa[-1];sd=s[3];sg=1-2*sd;K=s[2];T=(PB,PW)[sd];O=(PB,PW)[1-sd]
 x=sc+sg*((PK[z]if K>>a&1 or z//4==7-7*sd else T[z])-(PK[a]if K>>a&1 else T[a]))
 while cp:q=(cp&-cp).bit_length()-1;cp&=cp-1;x+=sg*(PK[q]if K>>q&1 else O[q])
 return x
def ev(s,sc):B,W,K,sd=s;bc=int.bit_count;return(sc-8*(bc(B&417792)-bc(W&417792))+18*(bc((B&~K)&15)-bc((W&~K)&15<<28)))*(1-2*sd)+5
TT={};H={};ND=BG=0
def order(s,mv,tm):
 if mv[0][1]:mv.sort(key=lambda m:(m!=tm,-(c:=m[1]).bit_count()-2*(c&s[2]).bit_count()))
 else:Hg=H.get;mv.sort(key=lambda m:(m!=tm,-Hg((m[0][0],z:=m[0][-1]),0)-(z//4 in(0,7))*8))
 return mv
def srch(s,d,a,b,pl,nc,sc):
 global ND;ND+=1
 if ND>BG:raise Exception
 if nc>=40:return 0
 if d<1:
  mv=gen(s)
  if not mv:return-99999+pl
  if not mv[0][1]:return min(b,max(a,ev(s,sc)))
  for m in order(s,mv,0):
   v=-srch(apply(s,m),-1,-b,-a,pl+1,0,dsc(s,m,sc))
   if v>=b:return b
   if v>a:a=v
  return a
 if(ent:=TT.get(s))and ent[0]>=d:
  a,b=(max(a,ent[1]),b)if ent[2]<2 else(a,min(b,ent[1]))
  if a>=b or not ent[2]:return ent[1]
 mv=gen(s)
 if not mv:return-99999+pl
 d+=not mv[1:]
 if d>2 and not mv[0][1]and(s[0]|s[1]).bit_count()>12 and-srch(s[:3]+(1-s[3],),d-3,-b,-b+1,pl+1,nc+1,sc)>=b:return b
 bm=mv[0];a0=best=a
 for i,m in enumerate(order(s,mv,ent and ent[3])):
  cn=(nc+1)*(not m[1]);ns=dsc(s,m,sc)
  v=-srch(apply(s,m),d-1-((i>2)+(i>6)*(d>4))*(i>0)*(not m[1]),(-b,-a-1)[i>0],-a,pl+1,cn,ns)
  if i and a<v<b:v=-srch(apply(s,m),d-1,-b,-a,pl+1,cn,ns)
  if v>best:best=a=v;bm=m
  if a>=b:k=(m[0][0],m[0][-1]);H[k]=H.get(k,0)+d*d;break
 TT[s]=(d,best,(best>=b)+(best<=a0)*2,bm);return best
def best_move(s,budget,mv=None,nc=0):
 global ND,BG;ND=0;BG=budget;TT.clear();H.clear()
 mv=mv or gen(s);bm,bs=mv[0],0;sc=psc(s)
 for d in range(41):
  try:
   a=-1e9;cb=bm
   for m in order(s,mv,bm):
    v=-srch(apply(s,m),d-1,-1e9,-a,1,(nc+1)*(not m[1]),dsc(s,m,sc));a,cb=(v,m)if v>a else(a,cb)
   bm,bs=cb,a
  except:break
 return bm,bs,ND
mstr=lambda m:"".join(chr(97+2*(x%4)+x//4%2)+str(x//4+1)for x in m[0])
def parse(t,sd):
 B=W=K=0
 for i,ch in enumerate(t):B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
 return(B,W,K,sd!="b")
def run_env(u):
 J=lambda p,d:json.load(U(u+p,d,10));SP=0;g=J("/game",b"{}")
 while g["status"][0]=="y":
  s=parse(*g["position"].split()[:2]);mv=[m for m in gen(s)if mstr(m)in g["legal_moves"]]
  if mv[1:]:
   m,_,nd=best_move(s,int(min((3e4,6e4)[(s[0]|s[1]).bit_count()<13],max(3e3,(6e6-SP)/(740-g["game"]*30)))) ,mv,g["no_capture_plies"]);SP+=nd;mv=mstr(m)
  elif mv:mv=mstr(mv[0])
  else:mv=g["legal_moves"][0]
  try:g=J("/move",json.dumps({"game":g["game"],"move":mv}).encode())
  except:g={"status":"over"}
  if g["status"][0]=="o":g=J("/game",b"{}")
if(u:=os.getenv("MAKEFUN_ENV_URL")):run_env(u)