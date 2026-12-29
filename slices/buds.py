from numpy import *
def build(t):
 def agent(k,x,target=0):
  l=k in(1,4)
  im=lambda:(x()>125)@[1,2,4]
  f=im()
  def see(j):
   y,u=where(f==j+1)
   z=(u-449.5+1j*(329.5-y))/1.5
   z=z[abs(z-median(z.real)-1j*median(z.imag))<(19+43*l)]
   c=z.mean()
   if not l:return c
  def m(t,p,h,a,w=25):
   v=p+345-690*i+285j
   d=(1-2*i)*arccos(v.__abs__()/740)
   b=angle(v)+d
   x(i,t,b,-2*d,h,a-b+2*d,w)
  for j in range(k-1 or 4):
   i=j//(1+l)
   p=see(j);q=see(j+4);a=b=0;z=215-62*k
   w=15.8-8.8*l
   h=z+78
   m(1,p,h,a);m(.44,p,z,a);m(.24,p,z,a,w);m(.45,p,h,a,w)
   u=q-1j*(see(5)-see(4))
   m(1.35,u,h,b,w);m(.08,u,h,b,w);f=im()
   q+=u-(see(j))
   m(.6,q,h,b,w);m(.54,q,z+.6,b,w);m(.24,q,z+1,b);m(.42,q,h,b)
   m(.85,620*i-310-40j,150,0)
 return agent
