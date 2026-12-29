from numpy import *
def build(t):
 I=arange(54)
 T=array([[*t(bytes(range(54)),i)]for i in range(18)])
 L=[];D=set()
 def a(p,w):
  if(z:=bytes(p))not in D:D.add(z);L.append((p,w))
 for w in b'AECNAECN EKHKEKHK PKRDBFPKRDBF NPCJMHBHOLARNB'.split():
  p=I
  for i in w:p=p[T[i-65]]
  a(p,[i-65 for i in w])
 for p,w in L:
  for i,u in enumerate(T):j=i+2-i%3*2;a(u[p][T[j]],[i]+w+[j])
 M,W=zip(*L);M=array(M)
 H=2**arange(6)@(T[::3]!=I)
 F=lambda x:(H[:,None]==H)@2**x*6+x
 def agent(k,x,target=0):
  if not k:
   q=(F(I//9)==F(array([*map(x[4::9].index,x)]))[:,None]).argmax(1)
   r=[]
   if triu(q<q[:,None]).sum()%2:r=[0];q=q[T[0]]
   while(q-I).any()and len(r)<200:
    a=q[M];i=((H[a]==H)*54+(a==I)).sum(1).argmax()
    q=a[i];r+=W[i]
   return r
 return agent
