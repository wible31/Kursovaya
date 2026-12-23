function stats=compare19(A,j)
B=readmatrix(sprintf('test%d.csv',j),'NumHeaderLines',1);
assert(ismatrix(A) && size(A,2)==16 && size(A,1)==10*(size(B,1)-1)+1,'Unexpected output dimensions')
assert(all(isfinite(A(:,[1:12 14:16])),'all'),'Non-finite states')
assert(all(abs(A(:,8))<=40+1e-10),'Steering limit exceeded')
assert(all(diff(A(:,14))>=0 & diff(A(:,14))<=1),'Invalid waypoint sequence')
C=A(1:10:end,:);
assert(max(abs(C(:,1)-B(:,1)))<1e-7,'Sample time mismatch')
pos=max(hypot(C(:,2)-B(:,2),C(:,3)-B(:,3)));
speed=max(abs(C(:,10)-B(:,10)));
heading=max(abs(C(:,4)-B(:,4)));
stats=[j pos speed heading A(end,2:4) A(end,10) A(end,14)];
fprintf('Case %d: position %.7g m, speed %.7g m/s, heading %.7g deg\n',j,pos,speed,heading)
assert(pos<.02 && speed<.02 && heading<.1,'Reference mismatch')
if j==7
 [~,~,P]=initial19(7);
 for i=1:size(P,1)
  n=find(A(:,14)==i+1,1);
  assert(~isempty(n) && norm(A(n,2:3)-P(i,:))<=1+1e-8,'Missed waypoint')
 end
 assert(A(end,14)==9 && A(end,10)<.05 && norm(A(end,2:3)-P(end,:))<=1)
end
end
