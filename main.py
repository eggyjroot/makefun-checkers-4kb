import os,sys,json;from urllib.request import urlopen,Request
RC=[(r,2*o+r%2)for r in range(8)for o in range(4)]
IX={v:i for i,v in enumerate(RC)};DR=((2,3),(0,1),(0,1,2,3))
NB=[[(IX.get((r+dr,c+dc),-1),IX.get((r+2*dr,c+2*dc),-1))for dr,dc in((-1,-1),(-1,1),(1,-1),(1,1))]for r,c in RC]
def bits(x):
 while x:b=x&-x;yield b.bit_length()-1;x^=b
def gen(s):
 B,W,K,sd=s;own,opp=(B,W)if sd==0 else(W,B);occ=B|W;kr=7-7*sd;caps=[]
 for sq in bits(own):
  kg=K>>sq&1;ds=DR[2]if kg else DR[sd];st=[(sq,opp,occ,[sq],[])]
  while st:
   cur,op,oc,pa,cp=st.pop();ex=0
   for d in ds:
    nb,ld=NB[cur][d]
    if nb>=0 and ld>=0 and op>>nb&1 and not oc>>ld&1:
     ex=1;npa=pa+[ld];ncp=cp+[nb]
     if not kg and RC[ld][0]==kr:caps.append((npa,ncp))
     else:st.append((ld,op&~(1<<nb),oc&~(1<<cur)&~(1<<nb)|(1<<ld),npa,ncp))
   if not ex and cp:caps.append((pa,cp))
 if caps:return caps
 return[([sq,NB[sq][d][0]],[])for sq in bits(own)for d in(DR[2]if K>>sq&1 else DR[sd])if NB[sq][d][0]>=0 and not occ>>NB[sq][d][0]&1]
def apply(s,m):
 B,W,K,sd=s;pa,cp=m;a=pa[0];z=pa[-1];cm=0
 cm=sum(1<<x for x in cp)
 kg=K>>a&1;K&=~(1<<a)|cm
 if sd==0:B=B&~(1<<a)|(1<<z);W&=~cm
 else:W=W&~(1<<a)|(1<<z);B&=~cm
 if kg or RC[z][0]==7-7*sd:K|=1<<z
 return(B,W,K,1-sd)
PB,PW,PK=[0]*32,[0]*32,[0]*32
for i,(r,c)in enumerate(RC):
 ce=6*(1<c<6 and 2<r<5);ed=-2*(c%7==0)
 PB[i]=100+r*6+ce+ed+(5 if r==0 else 0);PW[i]=100+(7-r)*6+ce+ed+(5 if r==7 else 0)
 PK[i]=318-3*(abs(c-3.5)+abs(r-3.5))
def ev(s):
 B,W,K,sd=s;sc=0;oc=B|W;mb=mw=0
 for q in bits(B):
  kg=K>>q&1;sc+=PK[q]if kg else PB[q];mb+=sum(NB[q][d][0]>=0 and not oc>>NB[q][d][0]&1 for d in(DR[2]if kg else DR[0]))
 for q in bits(W):
  kg=K>>q&1;sc-=PK[q]if kg else PW[q];mw+=sum(NB[q][d][0]>=0 and not oc>>NB[q][d][0]&1 for d in(DR[2]if kg else DR[1]))
 sc+=2*(mb-mw);return sc if sd<1 else-sc
MATE=100000;TT={};ND=0;BG=0
class Ab(Exception):pass
def order(s,mv,tm):K=s[2];return sorted(mv,key=lambda m:(m!=tm,-sum(100+200*(K>>x&1)for x in m[1])))
def qs(s,a,b,pl):
 global ND;ND+=1
 if ND>BG:raise Ab
 st=ev(s)
 if st>=b:return b
 a=max(a,st)
 mv=gen(s)
 if not mv:return-MATE+pl
 if not mv[0][1]:return a
 for m in order(s,mv,None):
  v=-qs(apply(s,m),-b,-a,pl+1)
  if v>=b:return b
  if v>a:a=v
 return a
def srch(s,d,a,b,pl):
 global ND;ND+=1
 if ND>BG:raise Ab
 if d<=0:return qs(s,a,b,pl)
 ent=TT.get(s);tm=None
 if ent:
  ed,evv,fl,tm=ent
  if ed>=d:
   if fl==0:return evv
   if fl==1:a=max(a,evv)
   else:b=min(b,evv)
   if a>=b:return evv
 mv=gen(s)
 if not mv:return-MATE+pl
 a0=a;best=-1e9;bm=mv[0];fs=1
 for m in order(s,mv,tm):
  if fs:v=-srch(apply(s,m),d-1,-b,-a,pl+1);fs=0
  else:
   v=-srch(apply(s,m),d-1,-a-1,-a,pl+1)
   if a<v<b:v=-srch(apply(s,m),d-1,-b,-a,pl+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=b:break
 TT[s]=(d,best,0 if a0<best<b else(1 if best>=b else 2),bm);return best
def best_move(s,budget=2e4,mv=None):
 global ND,BG;ND=0;BG=budget;TT.clear()
 mv=mv or gen(s)
 if not mv:return None,0,0
 bm=mv[0];bs=0;d=1
 while d<=40:
  try:
   a=-1e9;cb=bm;cs=bs
   for m in order(s,mv,bm):
    v=-srch(apply(s,m),d-1,-1e9,-a,1)
    if v>a:a=v;cb=m;cs=v
   bm,bs=cb,cs;d+=1
  except Ab:break
 return bm,bs,ND
def sname(q):r,c=RC[q];return chr(97+c)+str(r+1)
def mstr(m):return"".join(sname(x)for x in m[0])
def parse(t,sd):
 B=W=K=0
 for i,ch in enumerate(t[:32]):B|=(ch in"bB")<<i;W|=(ch in"wW")<<i;K|=(ch in"BW")<<i
 return(B,W,K,sd!="b")
def post(u,p,b):return json.load(urlopen(Request(u+p,json.dumps(b).encode(),{"Content-Type":"application/json"})))
def run_env(u):
 while 1:
  g=post(u,"/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   s=parse(*g["position"].split()[:2])
   L=g["legal_moves"];mv=[m for m in gen(s)if mstr(m)in L]
   if mv:m,_,_=best_move(s,2e4+4e4*((s[0]|s[1]).bit_count()<=12),mv);mv=mstr(m)
   else:mv=L[0]
   g=post(u,"/move",{"game":g["game"],"move":mv})
def main():
 u=os.getenv("MAKEFUN_ENV_URL")
 if u:run_env(u);return
 for ln in sys.stdin:
  p=ln.split()
  if len(p)>=2:
   m,_,_=best_move(parse(p[0],p[1]));print(mstr(m)if m else"none")
if __name__=="__main__":main()
