import json,os,sys,urllib.request
M=100000
N=[0]
T={}
L=10000
def R(s):
 r,j=s//4,s%4
 return r,2*j+(r&1)
def Q(r,c):
 return r*4+(c-(r&1))//2 if 0<=r<8 and 0<=c<8 and (r+c)%2==0 else -1
J=[];S=[];D={}
for s in range(32):
 r,c=R(s);a=[];b=[]
 for u,v in((1,1),(1,-1),(-1,1),(-1,-1)):
  x=Q(r+2*u,c+2*v)
  if x>=0:a.append((x,Q(r+u,c+v)));D[s*32+x]=Q(r+u,c+v)
  y=Q(r+u,c+v)
  if y>=0:b.append(y)
 J.append(a);S.append(b)
A=[0]*32;K=[0]*32
for i in range(32):
 r,c=R(i);A[i]=6*r+(3 if 2<=c<=5 else 0);K[i]=int((4-max(abs(c-3.5),abs(r-3.5)))*2)
def C(b,s,d,p,o):
 r=s//4;g=abs(b[s])==2;m=False
 for x,y in J[s]:
  if not g and x//4-r!=2*d:continue
  if b[y]*d<0 and b[x]==0:
   m=True;w=b[s];z=b[y];b[y]=0;b[s]=0;b[x]=w;p.append(x)
   if(d>0 and x>=28)or(d<0 and x<4):
    b[x]=d*2;o.append(list(p));b[x]=w
   else:C(b,x,d,p,o)
   p.pop();b[y]=z;b[s]=w;b[x]=0
 if not m and len(p)>1:o.append(list(p))
def G(b,d):
 o=[]
 for s in range(32):
  if b[s]*d>0:C(b,s,d,[s],o)
 if o:return o
 for s in range(32):
  v=b[s]
  if v*d<=0:continue
  r=s//4;g=abs(v)==2
  for x in S[s]:
   if not g and x//4-r!=d:continue
   if b[x]==0:o.append([s,x])
 return o
def V(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+A[i]
  elif p==2:s+=175+K[i]
  elif p==-1:s-=100+A[31-i]
  elif p==-2:s-=175+K[31-i]
 return s
class X(Exception):pass
def O(b,d,m,t):
 def k(v):
  s=0
  for a,c in zip(v,v[1:]):
   if abs(c//4-a//4)==2:s+=100+abs(b[D[a*32+c]])*40
  return-(s+(10000 if v==t else 0))
 return sorted(m,key=k)
def P(b,v,d):
 p=b[v[0]];c=[];b[v[0]]=0
 for a,e in zip(v,v[1:]):
  if abs(e//4-a//4)==2:
   j=D[a*32+e];c.append((j,b[j]));b[j]=0
 w=abs(p)==1 and((d>0 and v[-1]>=28)or(d<0 and v[-1]<4))
 b[v[-1]]=d*2 if w else p
 return p,c
def U(b,v,p,c):
 b[v[-1]]=0
 for j,w in c:b[j]=w
 b[v[0]]=p
def F(b,d,a,e,y):
 N[0]+=1
 if N[0]>L:raise X()
 m=G(b,d)
 if not m:return-M+y
 t=d*V(b)
 if t>=e:return e
 if t>a:a=t
 c=[v for v in m if abs(v[1]//4-v[0]//4)==2]
 if not c:return a
 for v in O(b,d,c,None):
  p,z=P(b,v,d)
  try:s=-F(b,-d,-e,-a,y+1)
  finally:U(b,v,p,z)
  if s>=e:return e
  if s>a:a=s
 return a
def H(b,d,h,a,e,y):
 N[0]+=1
 if N[0]>L:raise X()
 if len(T)>120000:T.clear()
 k=(tuple(b),d);n=T.get(k);t=None
 if n and n[0]>=h:
  t=n[3]
  if n[2]==0:return n[1]
  if n[2]==1 and n[1]>=e:return e
  if n[2]==2 and n[1]<=a:return a
 m=G(b,d)
 if not m:return-M+y
 if h<=0:return F(b,d,a,e,y)
 z=-M-1;w=None;a0=a
 for v in O(b,d,m,t):
  p,c=P(b,v,d)
  try:s=-H(b,-d,h-1,-e,-a,y+1)
  finally:U(b,v,p,c)
  if s>z:z=s;w=v
  if s>a:a=s
  if a>=e:break
 T[k]=(h,z,1 if z>=e else 2 if z<=a0 else 0,w)
 return z
def B(b,d):
 m=G(b,d)
 if len(m)==1:return m[0]
 z=m[0];N[0]=0
 try:
  for h in range(1,13):
   a=-M-1;w=z
   for v in O(b,d,m,z):
    p,c=P(b,v,d)
    try:s=-H(b,-d,h-1,-M-1,-a,1)
    finally:U(b,v,p,c)
    if s>a:a=s;w=v
   z=w
 except X:pass
 return z
W="abcdefgh"
def Y(i):
 r,c=R(i)
 return W[c]+str(r+1)
def main():
 u=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
 def p(t,y):
  q=urllib.request.Request(u+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
  try:
   with urllib.request.urlopen(q) as r:return json.load(r)
  except urllib.error.HTTPError as e:sys.exit(f"{t}: HTTP {e.code} {e.read().decode(errors='replace')}")
 z={'b':1,'B':2,'w':-1,'W':-2,'.':0}
 while True:
  g=p("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b=[z[x] for x in g["position"].split()[0]]
   d=1 if g["colour"]=="black" else -1
   g=p("/move",{"game":g["game"],"move":"".join(Y(s) for s in B(b,d))})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
