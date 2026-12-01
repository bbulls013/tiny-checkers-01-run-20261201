import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL unset")
F="abcdefgh";N=20000;I=10**9
Q=[(i//4,(i%4)*2+(i//4)%2)for i in range(32)]
X={s:i for i,s in enumerate(Q)}
S=[];J=[]
for r,f in Q:
 s=[];j=[]
 for a,b in((1,1),(1,-1),(-1,1),(-1,-1)):
  s.append(X.get((r+a,f+b),-1));m=X.get((r+a,f+b),-1);l=X.get((r+2*a,f+2*b),-1)
  j.append((m,l)if m>=0<=l else(-1,-1))
 S.append(s);J.append(j)
M=[F[f]+str(r+1)for r,f in Q]
A=(0,2,5,9,14,21,30,0);V={}
for i,(r,f)in enumerate(Q):
 c=4-abs(2*f-7)//2;k=3-abs(2*r-7)//2
 V.setdefault("b",[]).append(100+A[r]+c+(r==0)*4)
 V.setdefault("B",[]).append(175+2*c+k)
 V.setdefault("w",[]).append(-100-A[7-r]-c-(r==7)*4)
 V.setdefault("W",[]).append(-175-2*c-k)
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q)as z:return json.load(z)
def K(b,i,c,e):
 o=[]
 for d in(range(4)if c.isupper()else(0,1)if c=="b"else(2,3)):
  m,l=J[i][d]
  if l<0 or b[l]!="."or b[m]not in e:continue
  n=list(b);n[i]=n[m]=".";n[l]=c;r=Q[l][0]
  if(c=="b"and r==7)or(c=="w"and r==0):o.append(([i,l],[m]))
  else:
   t=K(n,l,c,e)
   o+= [([i]+p,[m]+u)for p,u in t]if t else[([i,l],[m])]
 return o
def G(b,s):
 o="bB"if s=="b"else"wW";e="wW"if s=="b"else"bB";c=[]
 for i,p in enumerate(b):
  if p in o:c+=K(b,i,p,e)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p not in o:continue
  for d in(range(4)if p.isupper()else(0,1)if p=="b"else(2,3)):
   j=S[i][d]
   if j>=0 and b[j]==".":m.append(([i,j],[]))
 return m
def Y(b,v):
 p,t=v;n=list(b);c=n[p[0]];n[p[0]]="."
 for x in t:n[x]="."
 r=Q[p[-1]][0]
 if c=="b"and r==7:c="B"
 elif c=="w"and r==0:c="W"
 n[p[-1]]=c;return n
def E(b,s):
 v=sum(V[c][i]for i,c in enumerate(b)if c in V)
 return v if s=="b"else-v
n=0;T={};KL={};HT={}
def O(b,m,t,d=0):
 k=KL.get(d,())
 return sorted(m,key=lambda v:-(sum(175 if b[x].isupper()else 100 for x in v[1])+(v==t)*10000+(v in k)*5000+min(4000,HT.get((v[0][0],v[0][-1]),0))))
def H(b,s,d,a,z):
 global n;n+=1
 if n>N:raise StopIteration
 m=G(b,s)
 if not m:return-100000-d
 o="w"if s=="b"else"b"
 if d<=0:
  if not m[0][1]:return E(b,s)
  w=-I
  for v in m:
   u=-H(Y(b,v),o,0,-z,-a);w=max(w,u);a=max(a,w)
   if a>=z:break
  return w
 k=("".join(b),s);h=T.get(k);t=None
 if h and h[0]>=d:
  _,w,g,t=h
  if g==0:return w
  if g==1:a=max(a,w)
  else:z=min(z,w)
  if a>=z:return w
 elif h:t=h[3]
 a0=a;w=-I;bm=None
 for v in O(b,m,t,d):
  u=-H(Y(b,v),o,d-1,-z,-a)
  if u>w:w,bm=u,v
  a=max(a,w)
  if a>=z:
   if not v[1]:
    kk=KL.setdefault(d,[])
    if v not in kk:kk[:]=[v]+kk[:1]
    q=(v[0][0],v[0][-1]);HT[q]=HT.get(q,0)+d*d
   break
 T[k]=(d,w,2 if w<=a0 else 1 if w>=z else 0,bm)
 return w
def C(p,L):
 global n,T,KL,HT
 f=p.split();b=list(f[0]);s=f[1];o="w"if s=="b"else"b"
 m=G(b,s);d={"".join(M[i]for i in v[0]):v for v in m}
 c=[d[x]for x in L if x in d]
 if not c:return L[0]
 if len(c)==1:return"".join(M[i]for i in c[0][0])
 n=0;T={};KL={};HT={};bm=c[0]
 try:
  for dp in range(1,40):
   a=-I;cur=bm
   for v in O(b,c,bm):
    u=-H(Y(b,v),o,dp-1,-I,-a)
    if u>a:a,cur=u,v
   bm=cur
 except StopIteration:pass
 return"".join(M[i]for i in bm[0])
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L",file=sys.stderr)
