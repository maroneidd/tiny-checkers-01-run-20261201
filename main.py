import json as j,os,random,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=random.Random(int(os.environ.get("MAKEFUN_TRIAL_SEED","0")))
def P(p,b):
 r=u.Request(U+p,data=j.dumps(b).encode(),headers={"content-type":"application/json"})
 return j.load(u.urlopen(r))
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1)
 for d,(a,b)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+a,f+b
  if 0<=r1<8 and 0<=f1<8:S[s][d]=r1*4+(f1-(r1&1))//2
  r2,f2=r1+a,f1+b
  if 0<=r2<8 and 0<=f2<8:J[s][d]=r2*4+(f2-(r2&1))//2
MP=b'/848000/5996<??;DHHEQTTP_```000/'
KP=b'*03-063-06936<9339<63960-360-30*'
C=[0xF0000000,15]
def parse(p):
 q=p.split();B=W=K=0
 for i,ch in enumerate(q[0]):
  if ch!='.':
   v=1<<i
   if ch in'bB':B|=v
   else:W|=v
   if ch.isupper():K|=v
 return B,W,K,0 if q[1]=='b'else 1,int(q[2])
def jmp(s0,s,kg,d0,d1,oc,th,tk,pa,ms,sd):
 an=False
 for d in range(d0,d1):
  l=J[s][d];m=S[s][d]
  if l<0 or(oc>>l)&1 or not(th>>m)&1:continue
  an=True;t=tk|(1<<m)
  if not kg and(C[sd]>>l)&1:ms.append((s0,l,t,pa+(l,)))
  else:jmp(s0,l,kg,d0,d1,oc&~(1<<m),th&~(1<<m),t,pa+(l,),ms,sd)
 if not an and tk:ms.append((s0,s,tk,pa))
def gen(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;oc=B|W;ms=[];m=us;ps=[]
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l;ps.append(s)
 for s in ps:
  kg=(K>>s)&1;d0,d1=(0,4)if kg else((0,2)if sd==0 else(2,4))
  jmp(s,s,kg,d0,d1,oc&~(1<<s),th,0,(s,),ms,sd)
 if ms:return ms
 for s in ps:
  kg=(K>>s)&1
  d0,d1=(0,4)if kg else((0,2)if sd==0 else(2,4))
  for d in range(d0,d1):
   t=S[s][d]
   if t>=0 and not(oc>>t)&1:ms.append((s,t,0,(s,t)))
 return ms
def make(B,W,K,sd,mv):
 f,t,tk,_=mv;bf,bt=1<<f,1<<t;wk=(K>>f)&1;cr=(not wk)and(C[sd]>>t)&1
 if sd==0:B=(B&~bf)|bt;W&=~tk
 else:W=(W&~bf)|bt;B&=~tk
 K=K&~tk&~bf
 if wk or cr:K|=bt
 return B,W,K
KV=300;MT=100000;D=7;TT={}
def ev(B,W,K,sd):
 mt=ps=0;m=B
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  if(K>>s)&1:mt+=KV;ps+=KP[s]-48
  else:mt+=100;ps+=MP[s]-48
 m=W
 while m:
  l=m&-m;s=l.bit_length()-1;m^=l
  if(K>>s)&1:mt-=KV;ps-=KP[31-s]-48
  else:mt-=100;ps-=MP[31-s]-48
 n=(B|W).bit_count();sc=mt+ps+mt*(24-n)//96
 return sc if sd==0 else-sc
def sr(B,W,K,sd,qu,dp,al,be,pl,gp):
 if qu>=40:return 0
 ms=gen(B,W,K,sd)
 if not ms:return-MT+pl
 if gp>=400:return 0
 if pl>=128 or(dp<=0 and ms[0][2]==0):return ev(B,W,K,sd)
 kk=B|(W<<32)|(K<<64)|(sd<<96)|(qu<<97)|(gp<<103);e=TT.get(kk);tm=None
 if e is not None:
  if e[0]>=dp:
   if e[2]==1:return e[1]
   if e[2]==2 and e[1]>=be:return e[1]
   if e[2]==3 and e[1]<=al:return e[1]
  tm=e[3]
 def ky(mv):
  f,t,tk,_=mv
  if mv==tm:return 1<<30
  if tk:
   c=(tk&K).bit_count();return(1<<28)+c*KV+(tk.bit_count()-c)*100
  return(1<<26)if(not((K>>f)&1))and(C[sd]>>t)&1 else 0
 ms.sort(key=ky,reverse=True);a0=al;bs=-MT-1;bm=ms[0]
 for mv in ms:
  B2,W2,K2=make(B,W,K,sd,mv);q2=0 if mv[2]else qu+1
  sc=-sr(B2,W2,K2,sd^1,q2,dp-1,-be,-al,pl+1,gp+1)
  if sc>bs:bs=sc;bm=mv
  if sc>al:al=sc
  if al>=be:break
 fl=3 if bs<=a0 else(2 if bs>=be else 1)
 if abs(bs)<MT-1000:TT[kk]=(dp,bs,fl,bm)
 if len(TT)>250000:TT.clear()
 return bs
def choose(pos,legal,pl):
 B,W,K,sd,qu=parse(pos)
 ms=gen(B,W,K,sd)
 if len(ms)<2:mv=ms[0]
 else:
  dp=D-1
  bs=-MT-1;cs=[]
  for mv in ms:
   B2,W2,K2=make(B,W,K,sd,mv);q2=0 if mv[2]else qu+1
   sc=-sr(B2,W2,K2,sd^1,q2,dp,-MT-1,MT+1,1,pl+1)
   if sc>bs:bs=sc;cs=[mv]
   elif sc==bs:cs.append(mv)
  mv=R.choice(cs)
 s=''.join("abcdefgh"[(x%4)*2+((x//4)&1)]+str(x//4+1)for x in mv[3])
 return s if s in legal else legal[0]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
