function audit19
% Reconstruct all four contact wrenches at every time step.
results=zeros(8,4);
for j=1:8
 mdl=sprintf('Cart19_case%d',j);
 load_system(mdl)
 out=sim(mdl,'ReturnWorkspaceOutputs','on');
 H=out.history19; C=out.forces19;
 [z,T,P]=initial19(j); E=zeros(size(C));
 for n=1:size(H,1)
  [z,~,F]=motion19((n-1)/1000,z,j,P);
  E(n,:)=reshape(F(:,3:7).',1,20);
 end
 err=max(abs(C-E),[],1);
 torque=0;
 for i=1:4
  delta=(i<=2)*H(:,8)*pi/180;
  Fx=C(:,5*i-4).*cos(delta)+C(:,5*i-3).*sin(delta);
  torque=max(torque,max(abs(.39*Fx-H(:,19+4*(i-1)))));
 end
 assert(max(err)<1e-5 && torque<1e-7)
 results(j,:)=[j size(C,1) max(err) torque];
 fprintf('Contact check %d: %g, torque %g\n',j,max(err),torque)
end
writetable(array2table(results,'VariableNames',{'CaseID','Rows','MaxComponentDiff','McErrorNm'}),'contact_checks.csv')
end
