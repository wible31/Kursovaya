function motor19
H=demo19(5);
figure('Name','Motor wheels - equation 26','Position',[60 60 1120 655]);theme(gcf,'light')
tiledlayout(2,1)
nexttile;plot(H(:,1),H(:,17:4:29),'LineWidth',1.5);grid on
ylabel('rad/s');title('Wheel angular velocities');legend('1 FL','2 FR','3 RR','4 RL','Location','best')
nexttile;plot(H(:,1),H(:,[18 19]),'LineWidth',1.5);grid on
ylabel('N m');xlabel('t, s');title('Front left wheel');legend('Motor','Road','Location','best');xlim([1.98 2.45])
disp(H(end,17:4:29))
end
