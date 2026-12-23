function [next,row,forces]=motion19(t,z,j,P)
% SI units. z = X Y heading u v yawRate axPrev ayPrev target Omega1..4
X=z(1); Y=z(2); a=z(3); u=z(4); v=z(5); w=z(6); k=z(9);
V=4; D=0;
switch j
 case 1, V=12;
 case 2, V=0;
 case 3, V=10*(t<6);
 case 4, D=24;
 case 5, V=5; D=16*(t>=2);
 case 6, V=5; D=12*cos(pi*t/2);
 case 7
  if k<=size(P,1) && norm(P(k,:)-[X Y])<=1
   k=k+1;
  end
  if k>size(P,1)
   V=0;
  else
   r=P(k,:)-[X Y]; d=norm(r);
   D=atan(5.6*sin(atan2(r(2),r(1))-a)/max(d,4))*180/pi;
   if k==size(P,1), V=min(4,.6*d); end
  end
 case 8, D=15*sin(.55*t);
 case 9, V=P(1); D=P(2);
 otherwise, error('Unknown scenario')
end
D=max(-40,min(40,D)); speed=hypot(u,v);
air=-.5*1.225*.35*.35*1.8*1.6*speed*[u v];
F=air; M=0; forces=zeros(4,7);
O=z(10:13); drive=zeros(4,4); Jk=8;
xy=[1.4 .9;1.4 -.9;-1.4 -.9;-1.4 .9];
for i=1:4
 x=xy(i,1); y=xy(i,2); delta=(x>0)*D*pi/180;
 c=cos(delta); s=sin(delta);
 Q=4414.5-1800*.65*(z(7)*x/2.8^2+z(8)*y/1.8^2);
 assert(Q>0,'Wheel lift');
 l=u-w*y; r=v+w*x; p=l*c+r*s; q=r*c-l*s;
 omega=z(9+i);
 U=omega*.39; e=p-U; g=hypot(e,q); S=g/max(abs(U),2);
 mu=.9*g/max(hypot(q,.9*e),1e-14);
 R=mu*(1-exp(-S/.1))*(1+exp(-S/.2))*Q/max(g,1e-14);
 Md=max(-650,min(500,200*(V-u)+51.65*tanh(V/.1)+100*e));
 Mc=-.39*R*e;
 O(i)=omega+.001*(Md-Mc)/Jk;
 drive(:,i)=[omega;Md;Mc;Q];
 rot=[c s;-s c];
 grip=-R*[e q]*rot;
 roll=-.03*Q*p/max(hypot(p,q),.1)*[c s];
 m=-.375*mu*Q*sqrt(pi*.2*.15/4)*w/(abs(w)+hypot(l,r)+.01);
 f=grip+roll; F=F+f; M=M+x*f(2)-y*f(1)+m;
 forces(i,:)=[Q omega grip roll m];
end
acc=F/1800;
dz=[u*cos(a)-v*sin(a);u*sin(a)+v*cos(a);w; ...
    acc(1)+w*v;acc(2)-w*u;M/2000];
next=[z(1:6)+.001*dz;acc(:);k;O];
radius=Inf;
if abs(w)>1e-6, radius=speed/abs(w); end
row=[t X Y a*180/pi u v w D V speed acc radius k air drive(:)'];
end
