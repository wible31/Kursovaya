function [z,T,P]=initial19(j)
P=[15 0;30 6;44 18;60 20;76 12;90 0;107 -3;124 4];
times=[8 6 12 6 9 16 42 18 60];
speeds=[0 10 0 0 5 5 0 0 0];
T=times(j); z=zeros(13,1); z(4)=speeds(j); z(9)=1; z(10:13)=z(4)/.39;
end
