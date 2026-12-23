function A=run19(j,P)
if nargin==0
 for i=1:8, run19(i); end
 A=[]; return
end
[z,T,points]=initial19(j);
if nargin<2, P=points; end
manual=j==9;
if manual
 f=figure('Name','Up/down: speed | Left/right: steering | Space: stop',...
 'CloseRequestFcn',@(src,evt) setappdata(src,'quit19',true),'KeyPressFcn',@steer,'UserData',[0 0]);
end
A=zeros(T*1000+1,32);
for n=0:T*1000
 if manual && mod(n,50)==0
  if ~ishandle(f), A=A(1:n,:); return; end
  if isequal(getappdata(f,'quit19'),true), delete(f); A=A(1:n,:); return; end
  P=get(f,'UserData'); setappdata(f,'frame19',n);
  plot(A(1:n,2),A(1:n,3),'b-',z(1),z(2),'ro'); axis equal; grid on
  title(sprintf('Vref %.1f m/s | delta %.0f deg | u %.2f',P,z(4)));
  drawnow; pause(.05)
 end
 [z,A(n+1,:)]=motion19(n/1000,z,j,P);
end
if manual && ishandle(f), set(f,'CloseRequestFcn','closereq'); end
if ~manual
 figure; subplot(211); plot(A(:,2),A(:,3)); axis equal; grid on
 if j==7, hold on; plot(P(:,1),P(:,2),'ro'); end
 xlabel('X, m'); ylabel('Y, m')
 subplot(212); plot(A(:,1),A(:,[9 10])); grid on
 xlabel('t, s'); ylabel('m/s'); legend('reference','speed')
 if nargin<2, compare19(A,j); end
end
end
function steer(f,e)
p=get(f,'UserData');
switch e.Key
 case 'uparrow', p(1)=min(6,p(1)+.5);
 case 'downarrow', p(1)=max(0,p(1)-.5);
 case 'leftarrow', p(2)=min(40,p(2)+2);
 case 'rightarrow', p(2)=max(-40,p(2)-2);
 case 'space', p=[0 0];
end
set(f,'UserData',p)
end


