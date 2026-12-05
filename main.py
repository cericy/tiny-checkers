import http.client,json,os
h,p=os.environ['MAKEFUN_ENV_URL'].split('://')[1].split(':')
C=http.client.HTTPConnection(h,int(p),60)
def post(a,b):
 try:
  C.request('POST',a,json.dumps(b));return json.load(C.getresponse())
 except Exception:return {}
F='abcdefgh'
T=[[-1]*4 for _ in range(64)];MD,JU=T[:32],T[32:]
MP=[0]*32;MW=[0]*32;KP=[0]*32
AV=[0,1,3,5,8,12,17,0]
for s in range(32):
 r,f=s>>2,(s&3)*2+(s>>2&1)
 for d in range(4):
  dr=1 if d<2 else -1;df=1 if d%2 else -1
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8:MD[s][d]=a*4+b//2
  a,b=r+2*dr,f+2*df
  if 0<=a<8 and 0<=b<8:JU[s][d]=a*4+b//2
 c=4*(2<=r<=5)*(2<=f<=5);e=-2*(f in(0,7));k=6*(f in(2,6))+3*(f==4)
 MP[s]=AV[r]+c+e+k*(r==0);MW[s]=AV[7-r]+c+e+k*(r==7)
 q=min(f,7-f)+min(r,7-r);KP[s]=2*q-3
def J(s,kg,path,caps,occ,th,out,side):
 any=0
 for d in range(4):
  if not kg and d//2^side:continue
  m=MD[s][d];l=JU[s][d]
  if m<0 or l<0 or not th>>m&1 or occ>>l&1:continue
  any=1;nc=caps|1<<m;np=path+(l,)
  if not kg and l>>2==7-side*7:out.append((np,nc))
  else:J(l,kg,np,nc,occ^1<<s^1<<l^1<<m,th^1<<m,out,side)
 if not any and caps:out.append((path,caps))
def gen(B,W,K,side):
 us=(B,W)[side];occ=B|W;th=occ^us;out=[];st=[]
 p=us
 while p:
  b=p&-p;p^=b;s=b.bit_length()-1;kg=(K>>s)&1;J(s,kg,(s,),0,occ,th,out,side)
  for d in range(4):
   if not kg and d//2^side:continue
   t=MD[s][d]
   if t>=0 and not occ>>t&1:st.append(((s,t),0))
 return out or st
def make(B,W,K,side,m):
 f,t=m[0][0],m[0][-1];caps=m[1];wk=(K>>f)&1;x=1<<f|1<<t
 if side==0:B^=x;W&=~caps
 else:W^=x;B&=~caps
 K&=~caps
 if wk:K^=x
 elif t>>2==7-side*7:K|=1<<t
 return B,W,K
def ev(B,W,K,side):
 a=0;p=0
 for M,P,g in((B,MP,1),(W,MW,-1)):
  m=M
  while m:
   b=m&-m;m^=b;s=b.bit_length()-1
   if K>>s&1:a+=g*130;p+=g*KP[s]
   else:a+=g*100;p+=g*P[s]
 n=(B|W).bit_count();s=a+p+a*(24-n)//96
 return s*(1,-1)[side]
TT={};KIL=[[0,0] for _ in range(128)]
N=LIM=AB=0;BUD=17000;MATE=100000
def ok(m,tt,ply,K,side):
 if m==tt:return 1<<28
 p,c=m;s=0
 if c:s=1<<17+c.bit_count()*1000+(c&K).bit_count()*2000
 f,t=p[0],p[-1]
 if not K>>f&1 and t>>2==7-side*7:s+=20000
 k=KIL[ply];s+=15000*(m==k[0])+10000*(m==k[1])
 return s
def neg(B,W,K,side,quiet,gply,depth,alpha,beta,ply):
 global N,AB
 N+=1
 if LIM and N>=LIM:AB=True;return 0
 if quiet>=40:return 0
 mv=gen(B,W,K,side)
 if not mv:return -MATE+ply
 if gply>=400:return 0
 if depth<=0 and not mv[0][1] or ply>=120:return ev(B,W,K,side)
 key=(B,W,K,side,quiet)
 e=TT.get(key);tt=None
 if e and e[0]>=depth:
  s=e[2]
  if e[1]==1 or e[1]==2 and s>=beta or e[1]==3 and s<=alpha:return s
  tt=e[3]
 mv.sort(key=lambda m:-ok(m,tt,ply,K,side))
 a0=alpha;best=-MATE-1;bm=mv[0]
 for m in mv:
  p,c=m;B2,W2,K2=make(B,W,K,side,m)
  s=-neg(B2,W2,K2,side^1,0 if c else quiet+1,gply+1,depth-1,-beta,-alpha,ply+1)
  if AB:return 0
  if s>best:best=s;bm=m
  if s>alpha:alpha=s
  if alpha>=beta:
   if not c:
    k=KIL[ply];k[1]=k[0];k[0]=m
   break
 fl=3 if best<=a0 else 2 if best>=beta else 1
 TT[key]=(depth,fl,best,bm)
 if len(TT)>400000:TT.clear()
 return best
def root(B,W,K,side,quiet,gply,moves):
 global N,LIM,AB
 if len(moves)==1:return moves[0]
 N=0;LIM=BUD;order=moves[:];best=moves[0];D={}
 for d in range(1,13):
  AB=False;alpha=-MATE-1
  for m in order:
   B2,W2,K2=make(B,W,K,side,m)
   s=-neg(B2,W2,K2,side^1,0 if m[1] else quiet+1,gply+1,d-1,-MATE-1,-alpha,1)
   if AB:break
   D[m]=s;alpha=max(alpha,s)
  if AB:break
  order.sort(key=lambda m:-D[m]);best=order[0]
  if D[best]>=MATE-120:break
 return best
def parse(pos):
 f=pos.split();s=f[0];B=W=K=0
 for i,c in enumerate(s):
  if c>'.':
   x=1<<i
   if c in'bB':B|=x
   else:W|=x
   if c<'a':K|=x
 return B,W,K,f[1]!='b',int(f[2])
while True:
 g=post('/game',{})
 if not g or g.get('status')=='done':break
 while g.get('status')=='your_move':
  B,W,K,side,quiet=parse(g['position'])
  mv=root(B,W,K,side,quiet,g['plies'],gen(B,W,K,side))
  t=''.join(F[(s&3)*2+(s>>2&1)]+str(s//4+1) for s in mv[0])
  lm=g['legal_moves']
  if t not in lm:t=lm[0]
  r=post('/move',{'game':g['game'],'move':t})
  if 'status' not in r:post('/resign',{'game':g['game']});break
  g=r
