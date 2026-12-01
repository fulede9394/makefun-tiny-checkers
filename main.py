import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
Q=[]
for i in range(32):
 r=i//4;Q.append((r,(i%4)*2+r%2))
def I(r,f):return r*4+f//2
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i,(r,f) in enumerate(Q):
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  if 0<=r+a<8 and 0<=f+b<8:S[i].append((I(r+a,f+b),a))
  if 0<=r+2*a<8 and 0<=f+2*b<8:J[i].append((I(r+2*a,f+2*b),I(r+a,f+b),a))
M=[0]*32;K=[0]*32
for i,(r,f) in enumerate(Q):M[i]=r*6+6-abs(2*f-7);K[i]=12-abs(2*f-7)-abs(2*r-7)
def C(b,d,i,p,t,c):
 o=[]
 for x,m,a in J[i]:
  if b[x] or not b[m]or(b[m]>2)==(d==1)or(p in(1,3)and a!=(1 if d==0 else -1)):continue
  q=b[i];b[i]=0;v=b[m];b[m]=0;b[x]=p
  if p in(1,3)and x//4==(7 if d==0 else 0):o.append((t+(x,),c+(m,)))
  else:
   z=C(b,d,x,p,t+(x,),c+(m,));o+=z or[(t+(x,),c+(m,))]
  b[i]=q;b[m]=v;b[x]=0
 return o
def G(b,d):
 o=[]
 for i,p in enumerate(b):
  if p and(p<3)==(d==0):o+=C(b,d,i,p,(i,),())
 if o:return o
 for i,p in enumerate(b):
  if p and(p<3)==(d==0):
   for x,a in S[i]:
    if not b[x]and(p not in(1,3)or a==(1 if d==0 else -1)):o.append(((i,x),()))
 return o
def A(b,m):
 c=b[:];q=c[m[0][0]];c[m[0][0]]=0
 for x in m[1]:c[x]=0
 e=m[0][-1];c[e]=2 if q==1 and e//4==7 else 4 if q==3 and e//4==0 else q
 return c
def E(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=100+M[i];n+=1
  elif p==2:s+=130+K[i];n+=1
  elif p==3:s-=100+M[31-i];n+=1
  elif p==4:s-=130+K[31-i];n+=1
 return s+s*(24-n)//64
T={};N=[0];L=9000
class Z(Exception):pass
def O(b,m):
 v=0
 for x in m[1]:v+=130 if b[x]in(2,4)else 100
 q=b[m[0][0]];e=m[0][-1]//4
 if(q==1 and e==7)or(q==3 and e==0):v+=40
 return-v
def R(b,d,dp,a,be):
 N[0]+=1
 if N[0]>L:raise Z
 ms=G(b,d)
 if not ms:return-9999-dp
 if dp<=0:
  s=E(b)if d==0 else-E(b)
  if not ms[0][1]:return s
  for m in sorted(ms,key=lambda m:O(b,m)):
   s=max(s,-R(A(b,m),1-d,0,-be,-a))
   if s>=be:break
  return s
 k=(tuple(b),d,dp)
 if k in T:return T[k]
 bs=-99999
 for m in sorted(ms,key=lambda m:O(b,m)):
  s=-R(A(b,m),1-d,dp-1,-be,-a)
  if s>bs:bs=s
  if s>a:a=s
  if a>=be:return bs
 T[k]=bs
 return bs
def nm(t):return''.join(chr(97+Q[i][1])+str(Q[i][0]+1)for i in t)
def pick(pos,legal):
 b=[0]*32;mp={'.':0,'b':1,'B':2,'w':3,'W':4}
 for i,ch in enumerate(pos.split()[0]):b[i]=mp[ch]
 d=0 if pos.split()[1]=='b' else 1
 ms=G(b,d)
 if len(ms)==1:return nm(ms[0][0])
 N[0]=0;T.clear();best=ms[0]
 for dp in range(2,9):
  try:
   bb=None;ba=-99999
   for m in sorted(ms,key=lambda m:O(b,m)):
    s=-R(A(b,m),1-d,dp-1,-99999,99999)
    if s>ba:ba=s;bb=m
   best=bb
  except Z:break
 return nm(best[0])
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  try:m=pick(g["position"],g["legal_moves"])
  except Exception:m=g["legal_moves"][0]
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  try:g=P("/move",{"game":g["game"],"move":m})
  except Exception:
   try:g=P("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   except Exception:g=P("/resign",{"game":g["game"]})
