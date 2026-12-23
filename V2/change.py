from pathlib import Path
r=Path('KR19')
def edit(n,*pairs):
 p=r/(n+'.m');s=p.read_text()
 for a,b in pairs:
  assert a in s,a
  s=s.replace(a,b)
 p.write_text(s)
edit('initial19',('zeros(9,1)','zeros(13,1)'),('z(9)=1;','z(9)=1; z(10:13)=z(4)/.39;'))
edit('motion19',('ayPrev target','ayPrev target Omega1..4'),('.9*d','.6*d'),('b=max(-.022,min(.016,.006*(V-u)+.0015*tanh(V/.1)));','O=z(10:13); drive=zeros(4,4); Jk=8;'),('omega=(p+b*max(abs(p),.5))/.39;','omega=z(9+i);'),('abs(U),.5','abs(U),2'),('hypot(l,r)+1e-9','hypot(l,r)+.01'),(' rot=[',' Md=max(-650,min(500,200*(V-u)+51.65*tanh(V/.1)+100*e));\n Mc=-.39*R*e;\n O(i)=omega+.001*(Md-Mc)/Jk;\n drive(:,i)=[omega;Md;Mc;Q];\n rot=['),('acc(:);k]','acc(:);k;O]'),('radius k air]','radius k air drive(:)\']'))
edit('run19',('1000+1,16','1000+1,32'))
edit('compare19',('size(A,2)==16','size(A,2)==32'),('14:16','14:32'),('stats=[j',"""W=A(:,17:4:29); Md=A(:,18:4:30); Mc=A(:,19:4:31); Q=A(:,20:4:32);
balance=max(abs(8*diff(W)/.001-(Md(1:end-1,:)-Mc(1:end-1,:))),[],'all');
assert(balance<1e-7 && min(Q,[],'all')>0 && max(abs(sum(Q,2)-17658))<1e-6)
assert(all(Md>=-650 & Md<=500,'all'))
wheelError=max(abs(C(:,17:32)-B(:,14:29)),[],1);
assert(max(wheelError(1:4:16))<.001 && max(wheelError)<.1,'Drive mismatch')
stats=[j"""),('A(end,14)];','A(end,14) balance max(wheelError(1:4:16)) min(Q,[],\'all\')];'))
edit('verify19',("'Target'","'Target','Eq26_Nm','OmegaError','Qmin_N'"),('zeros(8,9)','zeros(8,12)'),(' S(j,:)=compare19(out.history19,j);',""" S(j,:)=compare19(out.history19,j);
 assert(max(abs(A(:,[1:12 14:32])-out.history19(:,[1:12 14:32])),[],'all')<.1)
 assert(all(isfinite(A(:,13))==isfinite(out.history19(:,13))))
 ok=isfinite(A(:,13));
 assert(all(abs(A(ok,13)-out.history19(ok,13))<1e-4*(1+A(ok,13))))
 fprintf('Verified case %d, Eq26 residual %g Nm\\n',j,S(j,10));"""),("  print(['-s' mdl],'-dpng','-r160','route_model.png')","""  for path={'','/Wheel1','/Wheel1/Drive26','/Wheel1/Contact','/Body','/Loads'}
   print(['-s' mdl path{1}],'-dpng','-r150',['route_model' strrep(path{1},'/','_') '.png'])
  end"""))
