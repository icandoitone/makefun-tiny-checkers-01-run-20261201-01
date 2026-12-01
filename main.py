import json,os,urllib.request as R
U=os.environ["MAKEFUN_ENV_URL"]
A=0x0101010101010101
H=0x8080808080808080
K7=(7,9,-7,-9)
B7=(7,9)
W7=(-7,-9)
M=10**5
N=[0]
B=12000
TT={}
KL={}
class X(Exception):pass
def P(p,b):
 return json.load(R.urlopen(R.Request(U+p,data=json.dumps(b).encode())))
def nm(s):return chr(97+(s&7))+str(s//8+1)
def hz(bm,bk,wm,wk,bl):
 o,en=(bm|bk,wm|wk) if bl else(wm|wk,bm|bk)
 c=0
 for s,E in((7,A),(9,H)):
  F=A^H^E
  c|=((o&~E)<<s&en&~E)<<s|((o&~F)>>s&en&~F)>>s
 return c&~(bm|bk|wm|wk)&(1<<64)-1!=0
def jp(s,kg,pa,cp,om,ok,em,ek,ms,bl):
 f=False
 for d in(K7 if kg else B7 if bl else W7):
  x=s&7;r=s>>3
  if(d>0 and r>5)or(d<0 and r<2)or(d in(7,-9)and x<2)or(d in(9,-7)and x>5):continue
  m=s+d;t=s+d*2;g=1<<m
  if not(em|ek)&g:continue
  if(om|ok|em|ek)&(1<<t):continue
  f=True
  a=om;b=ok
  if kg:b^=1<<s|1<<t
  else:a^=1<<s|1<<t
  c=em^g if g&em else em
  e2=ek if g&em else ek^g
  pr=not kg and(t>55 if bl else t<8)
  if pr:ms.append((pa+(t,),cp|g,1,kg))
  else:jp(t,kg,pa+(t,),cp|g,a,b,c,e2,ms,bl)
 if not f and len(pa)>1:ms.append((pa,cp,0,kg))
def gen(bm,bk,wm,wk,bl):
 om,ok,em,ek=(bm,bk,wm,wk) if bl else(wm,wk,bm,bk)
 ms=[]
 if hz(bm,bk,wm,wk,bl):
  b=om|ok
  while b:
   l=b&-b;b^=l;s=l.bit_length()-1
   jp(s,bool(ok&l),(s,),0,om,ok,em,ek,ms,bl)
  if ms:return ms
 oc=om|ok|em|ek;b=om|ok
 while b:
  l=b&-b;b^=l;s=l.bit_length()-1;kg=bool(ok&l);x=s&7;r=s>>3
  for d in(K7 if kg else B7 if bl else W7):
   if(d>0 and r>6)or(d<0 and r<1)or(d in(7,-9)and x<1)or(d in(9,-7)and x>6):continue
   t=s+d
   if not(oc>>t)&1:ms.append(((s,t),0,not kg and(t>55 if bl else t<8),kg))
 return ms
def ev(bm,bk,wm,wk):
 s=0;p=0
 for m,sg,kr in((bm,1,0),(wm,-1,0),(bk,1,1),(wk,-1,1)):
  while m:
   l=m&-m;m^=l;q=l.bit_length()-1;r=q>>3;f=q&7;c=min(f,7-f);p+=1
   s+=sg*(200+2*c if kr else 100+5*(7*(1-sg)//2+sg*r)+2*c)
 if p<24:s+=s*(24-p)//24
 return s
def ap(m,bm,bk,wm,wk,bl):
 pa,cp,pr,kg=m;F=1<<pa[0];T=1<<pa[-1]
 if bl:
  if kg:bk^=F|T
  else:
   bm^=F|T
   if pr:bm^=T;bk|=T
  wm&=~cp;wk&=~cp
 else:
  if kg:wk^=F|T
  else:
   wm^=F|T
   if pr:wm^=T;wk|=T
  bm&=~cp;bk&=~cp
 return bm,bk,wm,wk
def sc(m,tm,pl):
 if m==tm:return 999999
 if m[1]:return 10000+100*m[1].bit_count()
 if KL.get(pl)==m:return 5000
 return 0
def qs(bm,bk,wm,wk,bl,a,b,q,pl):
 N[0]+=1
 if N[0]>B:raise X
 if q>=40:return 0
 ms=gen(bm,bk,wm,wk,bl)
 if not ms:return -M+pl
 cp=[m for m in ms if m[1]]
 if not cp:
  v=ev(bm,bk,wm,wk)
  return v if bl else -v
 for m in cp:
  v=-qs(*ap(m,bm,bk,wm,wk,bl),not bl,-b,-a,0,pl+1)
  if v>=b:return b
  if v>a:a=v
 return a
def sr(bm,bk,wm,wk,bl,d,a,b,q,pl):
 N[0]+=1
 if N[0]>B:raise X
 if q>=40:return 0
 k=(bm,bk,wm,wk,bl,q);e=TT.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:a=max(a,e[2])
  elif e[1]==2:b=min(b,e[2])
  if a>=b:return e[2]
 if d<=0:return qs(bm,bk,wm,wk,bl,a,b,q,pl)
 ms=gen(bm,bk,wm,wk,bl)
 if not ms:return -M+pl
 tm=e[3] if e else None
 a0=a;bv=-M;be=None
 ms.sort(key=lambda m:-sc(m,tm,pl))
 for m in ms:
  v=-sr(*ap(m,bm,bk,wm,wk,bl),not bl,d-1,-b,-a,0 if m[1] else q+1,pl+1)
  if v>bv:bv=v;be=m
  if v>a:a=v
  if a>=b:
   if not m[1]:KL[pl]=m
   break
 if len(TT)>6e4:TT.clear()
 TT[k]=(d,1 if bv>=b else 2 if bv<=a0 else 0,bv,be)
 return bv
def rt(bm,bk,wm,wk,bl,q):
 ms=gen(bm,bk,wm,wk,bl)
 if len(ms)==1:return ms[0]
 N[0]=0;be=ms[0];d=1
 while d<64:
  try:
   e=TT.get((bm,bk,wm,wk,bl,q));tm=e[3] if e else None
   ms.sort(key=lambda m:-sc(m,tm,0))
   bv=-M
   for m in ms:
    v=-sr(*ap(m,bm,bk,wm,wk,bl),not bl,d-1,-M,M,0 if m[1] else q+1,1)
    if v>bv:bv=v;be=m
   d+=1
  except X:break
 return be
def ps(t):
 z=[0,0,0,0]
 for i,c in enumerate(t):
  if c!='.':
   r=i//4;s=(r<<3)+((i&3)<<1)+(r&1);z['bBwW'.index(c)]|=1<<s
 return z
def ch(g):
 t=g['position'].split()
 bm,bk,wm,wk=ps(t[0])
 bl=t[1]=='b';q=int(t[2])
 mv=rt(bm,bk,wm,wk,bl,q)
 s=''.join(map(nm,mv[0]))
 if s not in g['legal_moves']:return g['legal_moves'][0]
 return s
while True:
 g=P('/game',{})
 if g['status']=='done':break
 TT.clear();KL.clear()
 while g['status']=='your_move':
  g=P('/move',{'game':g['game'],'move':ch(g)})
