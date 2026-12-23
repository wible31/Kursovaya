import os
if __name__=='__main__': os.chdir(os.path.dirname(os.path.abspath(__file__)))
from math import *
import numpy as np
P=[(15,0),(30,6),(44,18),(60,20),(76,12),(90,0),(107,-3),(124,4)]
T=[8,6,12,6,9,16,42,18]
def run(j,h=.001):
 X=Y=a=v=w=ax=ay=0.;u=[0,10,0,0,5,5,0,0][j];k=0;hits=[];A=[];low=5000;O=[u/.39]*4
 for n in range(round(T[j]/h)+1):
  t=n*h
  V=[12,0,10*(t<6),4,5,5,4,4][j];D=[0,0,0,24,16*(t>=2),12*cos(pi*t/2),0,15*sin(t*.55)][j]
  if j==6:
   if k<8 and hypot(P[k][0]-X,P[k][1]-Y)<=1:
    hits.append((k+1,t,X,Y,hypot(P[k][0]-X,P[k][1]-Y)));k+=1
   if k==8:V=0
   else:
    x,y=P[k];d=hypot(x-X,y-Y);D=degrees(atan(5.6*sin(atan2(y-Y,x-X)-a)/max(d,4)))
    if k==7:V=min(4,.6*d)
  D=max(-40,min(40,D));c=cos(radians(D));s=sin(radians(D))
  z=hypot(u,v);fx=-.5*1.225*.35*.35*1.8*1.6*z*u;fy=-.21609*z*v;M=0
  extra=[]
  for idx,(x,y) in enumerate([(1.4,.9),(1.4,-.9),(-1.4,-.9),(-1.4,.9)]):
   if x<0:c=1;s=0
   Q=4414.5-1800*.65*(ax*x/2.8**2+ay*y/1.8**2);low=min(low,Q)
   l=u-w*y;r=v+w*x;p=l*c+r*s;q=r*c-l*s
   U=.39*O[idx];e=p-U;g=hypot(e,q);S=g/max(abs(U),2.)
   mu=.9*g/max(hypot(q,.9*e),1e-14)
   R=mu*(1-exp(-10*S))*(1+exp(-5*S))*Q/max(g,1e-14)
   Md=max(-650,min(500,200*(V-u)+51.65*tanh(V/.1)+100*e)); Mc=-.39*R*e
   extra.extend([O[idx],Md,Mc,Q]);O[idx]+=h*(Md-Mc)/8
   F=-R*e-.03*Q*p/max(hypot(p,q),.1);G=-R*q
   f=c*F-s*G;i=s*F+c*G
   fx+=f;fy+=i;M+=x*i-y*f-.375*mu*Q*sqrt(pi*.2*.15/4)*w/(abs(w)+hypot(l,r)+.01)
  ax=fx/1800;ay=fy/1800
  if n%round(.01/h)==0:A.append([t,X,Y,degrees(a),u,v,w,D,V,z,ax,ay,z/abs(w) if abs(w)>1e-6 else inf]+extra)
  X,Y,a,u,v,w=X+h*(u*cos(a)-v*sin(a)),Y+h*(u*sin(a)+v*cos(a)),a+h*w,u+h*(ax+w*v),v+h*(ay-w*u),w+h*M/2000
 return np.array(A),hits,low
if __name__=='__main__':
 for j in range(8):
  A,H,L=run(j);B,_,_=run(j,.0005)
  print(j,A[-1,:13].round(4),round(L),np.max(np.linalg.norm(A[:,1:3]-B[:,1:3],axis=1)),H)
  np.savetxt('test%d.csv'%(j+1),A,delimiter=',',header='t,X,Y,deg,u,v,w,delta,Vref,speed,ax,ay,R'+''.join(',omega%d,Md%d,Mc%d,Q%d'%(i,i,i,i) for i in range(1,5)),comments='',fmt='%.15g')


