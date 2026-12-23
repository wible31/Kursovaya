function verify19
assert(license('test','Simulink'),'Simulink license required')
previous=get(groot,'DefaultFigureVisible');
restore=onCleanup(@() set(groot,'DefaultFigureVisible',previous));
set(groot,'DefaultFigureVisible','off')
names={'CaseID','Position_m','Speed_m_s','Heading_deg','X_m','Y_m','Course_deg','EndSpeed','Target'};
M=zeros(8,9); S=M;
for j=1:8
 A=run19(j);
 M(j,:)=compare19(A,j);
 mdl=sprintf('Cart19_case%d',j);
 if ~isfile([mdl '.slx']), build19(j); end
 load_system(mdl);
 out=sim(mdl,'ReturnWorkspaceOutputs','on');
 S(j,:)=compare19(out.history19,j);
 if j==7
  writematrix(out.history19(1:10:end,:),'route_simulink.csv')
  print(['-s' mdl],'-dpng','-r160','route_model.png')
 end
end
writetable(array2table(M,'VariableNames',names),'results_matlab.csv')
writetable(array2table(S,'VariableNames',names),'results_simulink.csv')
disp('PASS: 8 MATLAB + 8 Simulink runs')
end
