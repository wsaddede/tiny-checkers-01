import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.loads(U.urlopen(q).read())
NB=[];JP=[];MV=[];KP=[]
for i in range(32):
 r,f=i//4,(i%4)*2+(i//4&1);n=[];j=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:
   n.append(a*4+(b-(a&1))//2);a,b=r+2*dr,f+2*df
   j.append(a*4+(b-(a&1))//2 if 0<=a<8 and 0<=b<8 else -1)
  else:n.append(-1);j.append(-1)
 NB.append(n);JP.append(j)
 MV.append(100+(0,4,9,15,22,30,40,0)[r]+(6 if r==0 else 0)+(5 if 1<f<6 else 0))
 KP.append(288+3*(min(r,7-r)+min(f,7-f)))
NM=["abcdefgh"[(i%4)*2+(i//4&1)]+str(i//4+1) for i in range(32)]
def caps(B,W,K,s):
 R=[]
 def go(b,w,k,p,path,cv,ds,kg):
  fo=w if s<1 else b;ext=0
  for d in ds:
   m=NB[p][d];l=JP[p][d]
   if l>=0 and (fo>>m)&1 and not (b|w)>>l&1:
    ext=1;nk=k&~(1<<p)&~(1<<m)
    if s<1:nb=b&~(1<<p);nw=w&~(1<<m);nb|=1<<l
    else:nw=w&~(1<<p);nb=b&~(1<<m);nw|=1<<l
    if kg:nk|=1<<l
    v=cv+(290 if (k>>m)&1 else 100)
    if not kg and l//4==(7 if s<1 else 0):R.append((nb,nw,nk|(1<<l),path+(l,),v))
    else:go(nb,nw,nk,l,path+(l,),v,ds,kg)
  if not ext and len(path)>1:R.append((b,w,k,path,cv))
 x=B if s<1 else W
 while x:
  l=x&-x;i=l.bit_length()-1;x^=l
  kg=(K>>i)&1
  go(B,W,K,i,(i,),0,(0,1,2,3) if kg else (0,1) if s<1 else (2,3),kg)
 return R
def quiet(B,W,K,s):
 R=[];x=B if s<1 else W
 while x:
  l=x&-x;i=l.bit_length()-1;x^=l
  kg=(K>>i)&1;ds=(0,1,2,3) if kg else (0,1) if s<1 else (2,3)
  for d in ds:
   l=NB[i][d]
   if l>=0 and not (B|W)>>l&1:
    nb,nw,nk=B,W,K&~(1<<i)
    if s<1:nb=B&~(1<<i)|1<<l
    else:nw=W&~(1<<i)|1<<l
    if kg or l//4==(7 if s<1 else 0):nk|=1<<l
    R.append((nb,nw,nk,(i,l),0))
 return R
def gen(B,W,K,s):
 c=caps(B,W,K,s)
 return c if c else quiet(B,W,K,s)
def ev(B,W,K,ncp):
 t=0;x=B
 while x:
  l=x&-x;i=l.bit_length()-1;x^=l;t+=KP[i] if (K>>i)&1 else MV[i]
 x=W
 while x:
  l=x&-x;i=l.bit_length()-1;x^=l;t-=KP[31-i] if (K>>i)&1 else MV[31-i]
 n=(B|W).bit_count()
 if n<12:t+=t*(12-n)//50
 if ncp>27:t=t*(40-ncp)//13
 return t
TT={};ND=[0];BUD=[12000];M=1000000;KIL={}
class TO(Exception):pass
def S(B,W,K,s,ncp,d,a,b,ply):
 if ncp>=40:return 0
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 key=(B,W,K,s);ent=TT.get(key)
 if ent and d>0 and ent[0]>=d:
  v=ent[1]
  if ent[2]==0:return v
  if ent[2]==1:a=max(a,v)
  else:b=min(b,v)
  if a>=b:return v
 mv=gen(B,W,K,s)
 if not mv:return -99999+ply
 if d<=0 and not mv[0][4]:
  v=ev(B,W,K,ncp)
  return v if s<1 else -v
 if mv[0][4]:mv.sort(key=lambda x:-x[4])
 tm=ent[3] if ent else KIL.get(ply)
 if tm:
  for q in range(len(mv)):
   if mv[q][3]==tm:mv.insert(0,mv.pop(q));break
 best=-M;bm=None;aa=a;first=1
 for nb,nw,nk,path,cv in mv:
  nc=0 if cv else ncp+1
  if first:v=-S(nb,nw,nk,1-s,nc,d-1,-b,-a,ply+1);first=0
  else:
   v=-S(nb,nw,nk,1-s,nc,d-1,-a-1,-a,ply+1)
   if a<v<b:v=-S(nb,nw,nk,1-s,nc,d-1,-b,-a,ply+1)
  if v>best:best,bm=v,path
  if v>a:
   a=v
   if a>=b:
    if not cv:KIL[ply]=path
    break
 TT[key]=(max(d,0),best,0 if aa<best<b else 1 if best<=aa else 2,bm)
 return best
def choose(pos,legal):
 f=pos.split();bd=f[0];s=0 if f[1]=='b' else 1;ncp=int(f[2])
 B=W=K=0
 for i,c in enumerate(bd):
  if c in 'bB':B|=1<<i
  if c in 'wW':W|=1<<i
  if c in 'BW':K|=1<<i
 mv=gen(B,W,K,s);by={}
 for st in mv:by["".join(NM[x] for x in st[3])]=st
 cand=[m for m in legal if m in by] or legal
 if len(cand)==1:return cand[0]
 pc=(B|W).bit_count()
 BUD[0]=12000 if pc>10 else 20000 if pc>6 else 28000
 if len(TT)>300000:TT.clear()
 KIL.clear();ND[0]=0;best=cand[0];d=1;vals={}
 while d<60:
  try:
   bb=best;bv=-M
   for m in sorted(cand,key=lambda m:-vals.get(m,0)):
    st=by[m]
    v=-S(st[0],st[1],st[2],1-s,0 if st[4] else ncp+1,d-1,-M,M,1)
    vals[m]=v
    if v>bv:bv,bb=v,m
   best=bb;d+=1
  except TO:break
 return best
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
