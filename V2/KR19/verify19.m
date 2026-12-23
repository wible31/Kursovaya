function verify19
assert(license('test','Simulink'),'Simulink license required')
previous=get(groot,'DefaultFigureVisible');
restore=onCleanup(@() set(groot,'DefaultFigureVisible',previous));
set(groot,'DefaultFigureVisible','off')
names={'CaseID','Position_m','Speed_m_s','Heading_deg','X_m','Y_m','Course_deg','EndSpeed','Target','Eq26_Nm','OmegaError','Qmin_N'};
M=zeros(8,12); S=M;
for j=1:8
 A=run19(j);
 M(j,:)=compare19(A,j);
 mdl=sprintf('Cart19_case%d',j);
 if ~isfile([mdl '.slx']), build19(j); end
 load_system(mdl);
 out=sim(mdl,'ReturnWorkspaceOutputs','on');
 disp(size(out.history19));disp(size(out.forces19));
 S(j,:)=compare19(out.history19,j);
 assert(max(abs(A(:,[1:12 14:32])-out.history19(:,[1:12 14:32])),[],'all')<.1)
 assert(all(isfinite(A(:,13))==isfinite(out.history19(:,13))))
 ok=isfinite(A(:,13));
 assert(all(abs(A(ok,13)-out.history19(ok,13))<1e-4*(1+A(ok,13))))
 fprintf('Verified case %d, Eq26 residual %g Nm\n',j,S(j,10));
 if j==7
  writematrix(out.history19(1:10:end,:),'route_simulink.csv')
  for path={'','/Wheel1','/Wheel1/Drive26','/Wheel1/Contact','/Body','/Loads'}
   print(['-s' mdl path{1}],'-dpng','-r150',['route_model' strrep(path{1},'/','_') '.png'])
  end
 end
end
writetable(array2table(M,'VariableNames',names),'results_matlab.csv')
writetable(array2table(S,'VariableNames',names),'results_simulink.csv')
disp('PASS: 8 MATLAB + 8 Simulink runs')
end

