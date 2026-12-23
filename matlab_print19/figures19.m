function figures19(cases)
if nargin==0, cases=[1:6 8 7]; end
% Reproduce figures 3-10 and G.4 from the saved Simulink models.
base=fileparts(mfilename('fullpath'));
old=pwd; restore=onCleanup(@()cd(old)); cd(base)
folder=fullfile(base,'Figures19');
if ~isfolder(folder), mkdir(folder); end
for j=cases
 mdl=sprintf('Cart19_case%d',j);
 wasOpen=bdIsLoaded(mdl);
 out=sim(mdl,'ReturnWorkspaceOutputs','on');
 H=out.history19;
 if ~wasOpen && bdIsLoaded(mdl), close_system(mdl,0); end
 compare19(H,j);
 names={'03','04','05','06','07','08','10','09'};
 draw19(H,j,fullfile(folder,['Fig_' names{j}]));
 if j==5,draw19(H,9,fullfile(folder,'Fig_G4'));end
end
disp('PASS: requested figures exported and reopened')
end

function draw19(H,j,file)
t=H(:,1);
f=figure('Visible','off','Color','w','Units','inches','Position',[1 1 7 4.46],'NumberTitle','off','Name',file(end-5:end));
cleanup=onCleanup(@()close(f));
theme(f,'light')
tl=tiledlayout(f,2,1,'Padding','compact','TileSpacing','compact');
a=nexttile(tl);b=nexttile(tl);
blue=[0 .32 .65]; orange=[.82 .26 .04];
for ax=[a b]
 hold(ax,'on');grid(ax,'on');box(ax,'on')
 set(ax,'FontName','Arial','FontSize',12,'LabelFontSizeMultiplier',1,'GridAlpha',.16,'LineWidth',.7,'XColor',[.12 .12 .12],'YColor',[.12 .12 .12])
 xlabel(ax,'Время, с')
end
if j<=3
 plot(a,t,H(:,10),'Color',blue,'LineWidth',1.9)
 stairs(a,t,H(:,9),'--','Color',orange,'LineWidth',1.5)
 ylabel(a,'Скорость, м/с');ylim(a,[-.5 max(H(:,10))+1.8])
 legend(a,{'Скорость','Задание'},'Location','best','Orientation','horizontal','FontSize',10)
 plot(b,t,H(:,2),'Color',blue,'LineWidth',1.9);ylabel(b,'Путь, м')
 xlim(a,[0 t(end)]);xlim(b,[0 t(end)])
elseif j<9
 plot(a,H(:,2),H(:,3),'Color',blue,'LineWidth',1.9)
 xlabel(a,'X, м');ylabel(a,'Y, м')
 if j==7
  [~,~,P]=initial19(7);plot(a,P(:,1),P(:,2),'o','MarkerSize',6,'Color',orange,'LineWidth',1.3)
 end
 axis(a,'padded')
 if j<=5, col=4;ylabel(b,'Курс, °');else,col=8;ylabel(b,'Угол колёс, °');end
 plot(b,t,H(:,col),'Color',orange,'LineWidth',1.7)
 xlim(b,[0 t(end)])
else
 plot(a,t,H(:,17:4:29),'LineWidth',1.6);xlim(a,[0 9]);ylabel(a,'Скорость, рад/с')
 legend(a,{'Колесо 1','Колесо 2','Колесо 3','Колесо 4'},'NumColumns',4,'FontSize',10,'Location','south')
 ylim(a,[9.8 14.6])
 plot(b,t,H(:,18),'Color',blue,'LineWidth',1.8)
 plot(b,t,H(:,19),'--','Color',orange,'LineWidth',1.5)
 ylabel(b,'Момент, Н·м');xlim(b,[1.98 2.45]);xticks(b,2:.1:2.4)
 legend(b,{'Двигатель','Нагрузка'},'Location','northeast','FontSize',10)
end
drawnow
for ax=[a b]
 xticks(ax,xticks(ax));yticks(ax,yticks(ax))
 xticklabels(ax,replace(compose('%g',xticks(ax)),'.',','))
 yticklabels(ax,replace(compose('%g',yticks(ax)),'.',','))
end
exportgraphics(f,[file '.png'],'Resolution',600,'BackgroundColor','white','Padding','figure')
savefig(f,[file '.fig'])
g=openfig([file '.fig'],'new','invisible');
assert(numel(findobj(g,'Type','axes'))==2)
close(g)
disp(file)
end
