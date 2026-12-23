function H=demo19(j)
% Run one saved Simulink model and display the logged data.
if nargin==0, j=7; end
validateattributes(j,{'numeric'},{'integer','scalar','>=',1,'<=',8})
mdl=sprintf('Cart19_case%d',j);
load_system(mdl);
out=sim(mdl,'ReturnWorkspaceOutputs','on');
H=out.history19;
compare19(H,j);
fprintf('Rows %d, columns %d\n',size(H,1),size(H,2))
[~,~,P]=initial19(j);
figure('Name',mdl,'Color','w'); theme(gcf,'light');
tiledlayout(2,2);
nexttile; plot(H(:,2),H(:,3),'LineWidth',1.8); grid on
if j>3 && j~=6, axis equal; end
xlabel('X, m'); ylabel('Y, m'); title('Trajectory')
if j==7
 hold on; plot(P(:,1),P(:,2),'ro')
 idx=find(diff(H(:,14))>0)+1;
 disp(table((1:8)',H(idx,1),H(idx,2),H(idx,3),...
 'VariableNames',{'Point','Time_s','X_m','Y_m'}))
 fprintf('Final distance: %.6f m\n',norm(H(end,2:3)-P(end,:)))
end
nexttile; plot(H(:,1),H(:,[9 10]),'LineWidth',1.4); grid on
xlabel('t, s'); ylabel('m/s'); legend('Command','Speed','Location','best')
nexttile; plot(H(:,1),H(:,4),'LineWidth',1.4); grid on
xlabel('t, s'); ylabel('Course, deg')
nexttile
if j==7
 stairs(H(:,1),H(:,14),'LineWidth',1.5); ylabel('Target index')
elseif ismember(j,[4 5])
 R=H(:,13); R(~isfinite(R) | H(:,10)<.1 | abs(H(:,7))<.1)=NaN;
 plot(H(:,1),R,'LineWidth',1.5); ylabel('V / |w|, m'); title('Turning segment')
elseif j==6 || j==8
 plot(H(:,1),H(:,8),'LineWidth',1.5); ylabel('Steering, deg')
else
 plot(H(:,1),H(:,2),'LineWidth',1.5); ylabel('X, m')
end
grid on; xlabel('t, s')
end

