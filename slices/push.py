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
   d=z-c
   a=angle((d*d).sum())/2-[1.3865,-1.571,1.0145,-1.571][j]
   a+=pi*(((d**3).sum()*exp(-1j*(3*a+[-1.316,3.14,.427,-1.571][j]))).real<0)
   e=exp(1j*a)
   return c-e*[5.2-3.2j,-5.45,-4.12+8.85j,-2.63j][j],angle(e),e
  def m(t,p,h,a,w=25):
   v=p+345-690*i+285j
   d=(1-2*i)*arccos(v.__abs__()/740)
   b=angle(v)+d
   x(i,t,b,-2*d,h,a-b+2*d,w)
  for j in [target]:
   i=j//(1+l)
   if k==4:
    for r in range(20):
     m(r and .14 or .9,see(j)[0],90,0)
     f=im()
   if l:
    p,a,e=see(j)
    g=[18,3,-19-18j,-19.6-24j][j]
    p+=e*g
    q=-165+110*j+124j+g
    b=[0,1.571,0,-.326][j]
    a+=b;z=10
   w=15.8-8.8*l
   h=z+78
   m(1,p,h,a);m(.44,p,z,a);m(.24,p,z,a,w);m(.45,p,h,a,w)
   u=q
   m(1.35,u,h,b,w);m(.08,u,h,b,w);f=im()
   q+=u-(g+see(j)[0])
   m(.6,q,h,b,w);m(.54,q,z+.6,b,w);m(.24,q,z+1,b);m(.42,q,h,b)
   m(.85,620*i-310-40j,150,0)
 return agent
