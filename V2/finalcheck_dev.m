for j=1:8
 a=sprintf('Cart19_case%d',j);load_system(a)
 layout19(a)
 save_system(a);close_system(a,0);
end
verify19
audit19
check_manual19
for j=1:8
 H=demo19(j);
 if j==7 || j==5
 set(gcf,'Position',[50 50 1100 650]);exportgraphics(gcf,sprintf('../demo%d.png',j),'Resolution',135);
 end
 close(gcf)
end
motor19;exportgraphics(gcf,'motor.png','Resolution',150)
[~,~,P]=initial19(7);P(4,:)=[60 19];A=run19(7,P);disp(A(end,[2 3 10 14]));disp(norm(A(end,2:3)-P(end,:)))
disp('ALL TESTS COMPLETE')
