import json as j,os as o
import urllib.request as u
def fl(q):return(q&3)*2+((q>>2)&1)
def ls(m):return(m&-m).bit_length()-1
def v(x,y):return x*4+(y>>1)if 0<=x<8 and 0<=y<8 else-1
S=[];P=[]
for q in range(32):
 r=q>>2;f=fl(q);s=[];p=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):s+=[v(r+a,f+b)];p+=[v(r+2*a,f+2*b)]
 S+=[s];P+=[p]
M=[ord(c)-48 for c in'/848000/155247736::7;>>:?@@@000/']
K=[ord(c)-54 for c in'06936<936<?9<B?99?B<9?<639<63960']
T=100000;N=8000
class C:
 def __init__(s,b,w,k,d,q,p):
  s.b,s.w,s.k,s.s,s.q,s.p=b,w,k,d,q,p;s.n=s.l=s.a=0;s.t,s.v={},[]
 def g(s):
  u,t=(s.b,s.w)if s.s==0 else(s.w,s.b);k=s.k;c=15<<28*(1-s.s);f=2*s.s;o=u|t;mv=[];cp=[];sv=[];sc=[]
  m=u
  while m:
   q=ls(m);m&=m-1;kg=(k>>q)&1;lo,hi=(0,3)if kg else(f,f+1);s.j(q,q,kg,lo,hi,o&~(1<<q),t,0,c,mv,cp)
   for d in range(lo,hi+1):
    v=S[q][d]
    if v>=0 and not(o>>v)&1:sv.append(q|(v<<5)|((1<<10)if not kg and(c>>v)&1 else 0));sc.append(0)
  return(mv,cp)if mv else(sv,sc)
 def j(s,a,q,kg,lo,hi,o,t,tk,c,mv,cp):
  an=0
  for d in range(lo,hi+1):
   l=P[q][d]
   if l<0 or(o>>l)&1:continue
   md=S[q][d]
   if not(t>>md)&1:continue
   an=1;nt=tk|(1<<md)
   if not kg and(c>>l)&1:mv.append(a|(l<<5)|(1<<10));cp.append(nt)
   else:s.j(a,l,kg,lo,hi,o&~(1<<md),t&~(1<<md),nt,c,mv,cp)
  if not an and tk:mv.append(a|(q<<5));cp.append(tk)
 def y(s,v,c):
  f=v&31;e=(v>>5)&31;u=s.s;t=u^1;wk=(s.k>>f)&1;s.v.append((s.b,s.w,s.k,s.s,s.q))
  if u==0:s.b=(s.b^(1<<f))|(1<<e);s.w&=~c
  else:s.w=(s.w^(1<<f))|(1<<e);s.b&=~c
  k=s.k&~c
  if wk:k^=(1<<f)|(1<<e)
  elif(v>>10)&1:k|=1<<e
  s.k=k;s.q=0 if c else s.q+1;s.s=t;s.p+=1
 def u(s):s.b,s.w,s.k,s.s,s.q=s.v.pop();s.p-=1
 def e(s):
  a=0;g=0;m=s.b
  while m:
   q=ls(m);m&=m-1
   if(s.k>>q)&1:a+=130;g+=K[q]
   else:a+=100;g+=M[q]
  m=s.w
  while m:
   q=ls(m);m&=m-1
   if(s.k>>q)&1:a-=130;g-=K[31-q]
   else:a-=100;g-=M[31-q]
  r=a+g
  return r if s.s==0 else-r
 def o(s,mv,cp,pl,tm,tc):
  def k(i):
   m,c=mv[i],cp[i]
   if m==tm and c==tc:return-600
   if c:return-500-c.bit_count()*4-(c&s.k).bit_count()*2-((m>>10)&1)
   return-400 if(m>>10)&1 else 0
  return[(mv[i],cp[i])for i in sorted(range(len(mv)),key=k)]
 def f(s,d,a,b,pl):
  s.n+=1
  if s.l and s.n>=s.l:s.a=1;return 0
  if s.q>=40:return 0
  if d<0:d=0
  y=(s.b,s.w,s.k,s.s,s.q,s.p);tm=-1;tc=0;z=s.t.get(y)
  if z and z[0]>=d:
   v=z[1]
   if v>T-128:v-=pl
   elif v<-T+128:v+=pl
   if z[2]==1 or(z[2]==2 and v>=b)or(z[2]==3 and v<=a):return v
   tm,tc=z[3],z[4]
  mv,cp=s.g()
  if not mv:return-T+pl
  if s.p>=400:return 0
  ca=cp[0]!=0
  if pl>=128 or(d<=0 and not ca):return s.e()
  w=s.o(mv,cp,pl,tm,tc);a0=a;be=-T-1;bm,bc=w[0]
  for m,c in w:
   s.y(m,c);v=-s.f(d-1,-b,-a,pl+1);s.u()
   if s.a:return 0
   if v>be:be=v;bm,bc=m,c
   if v>a:a=v
   if a>=b:break
  v=be
  if v>T-128:v+=pl
  elif v<-T+128:v-=pl
  s.t[y]=(d,v,3 if be<=a0 else 2 if be>=b else 1,bm,bc)
  return be
 def rt(s):
  mv,cp=s.g()
  if not mv:raise ValueError
  if len(mv)==1:return mv[0],cp[0],0,0
  w=list(zip(mv,cp));bm,bc=w[0];bs=0;bd=0
  for d in range(1,65):
   s.l=0 if d==1 else N;a=-T-1;sc=[]
   for m,c in w:
    s.y(m,c);v=-s.f(d-1,-T-1,-a,1);s.u()
    if s.a:break
    sc.append((v,m,c))
    if v>a:a=v
   if s.a:break
   sc.sort(key=lambda x:-x[0]);w=[(m,c)for _,m,c in sc];bs,bm,bc=sc[0];bd=d
   if bs>=T-128:break
  return bm,bc,bs,bd
def cm(t,lg,pl):
 q,sd,qu=t.split();qu=int(qu);b=w=k=0
 for i,ch in enumerate(q):
  if ch in'bB':b|=1<<i
  if ch in'wW':w|=1<<i
  if ch.isupper():k|=1<<i
 s=C(b,w,k,0 if sd=='b' else 1,qu,pl);m,c,v,d=s.rt();f=m&31;e=(m>>5)&31
 for x in lg:
  pa=[(ord(x[i+1])-49)*4+((ord(x[i])-97)>>1)for i in range(0,len(x),2)];cp=0
  for a2,b2 in zip(pa,pa[1:]):
   if abs((b2>>2)-(a2>>2))==2:cp|=1<<((a2+b2)//8*4+(fl(a2)+fl(b2))//4)
  if pa[0]==f and pa[-1]==e and cp==c:return x
 raise ValueError
def pt(pa,bo):return j.load(u.urlopen(u.Request(pa,data=j.dumps(bo).encode())))
E=o.environ['MAKEFUN_ENV_URL']
while 1:
 g=pt(E+'/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':g=pt(E+'/move',{'game':g['game'],'move':cm(g['position'],g['legal_moves'],g['plies'])})
