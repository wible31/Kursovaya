% Измени числа вверху и нажми F5. Исходные модели остаются без изменений.
V0 = 5;          % начальная скорость, м/с
Vref = 5;        % заданная скорость, м/с
angleDeg = 16;    % угол передних колёс, градусы. Плюс влево, минус вправо
turnTime = 2;    % с какой секунды повернуть колёса
durationSec = 8; % длительность опыта, с
useSim = true;   % true — также проверить в Simulink, false — только MATLAB

base19 = fileparts(mfilename('fullpath'));
if ~isfile(fullfile(base19,'motion19.m'))
    base19 = fullfile(base19,'..','Variant19','05 MATLAB');
end
cd(base19)
which demo19 -all
assert(all(isfinite([V0 Vref angleDeg turnTime durationSec])) && V0>=0 && Vref>=0 && abs(angleDeg)<=40 && turnTime>=0 && durationSec>=.001,'Проверь параметры. Угол от -40 до 40 градусов.')
z = initial19(1);
z(4) = V0;
z(10:13) = V0/.39;
start19 = z;
N = round(durationSec*1000);
A19 = zeros(N+1,32);
for n = 0:N
    t = n/1000;
    [z,A19(n+1,:)] = motion19(t,z,9,[Vref angleDeg*(t>=turnTime)]);
end
fprintf('MATLAB: X = %.3f м, Y = %.3f м, скорость = %.3f м/с\n',A19(end,[2 3 10]))
figure('Name','Вариант 19. Новый опыт','Color','w');
tiledlayout(2,1)
nexttile
plot(A19(:,2),A19(:,3),'LineWidth',2); axis equal; grid on
xlabel('X, м'); ylabel('Y, м'); title('Траектория центра масс')
nexttile
plot(A19(:,1),A19(:,[9 10]),'LineWidth',2); grid on
xlabel('Время, с'); ylabel('Скорость, м/с'); legend('Заданная','Фактическая','Location','best')
if useSim
    H19 = simulateCopy19(start19,Vref,angleDeg,turnTime,N);
    fprintf('Simulink: X = %.3f м, Y = %.3f м, скорость = %.3f м/с\n',H19(end,[2 3 10]))
    fprintf('Максимальная разница скоростей = %.4g м/с\n',max(abs(A19(:,10)-H19(:,10))))
end

function H = simulateCopy19(z,V,D,t0,N)
% Для каждого запуска создаём отдельную копию первого опыта во временной папке.
file = [tempname '.slx'];
[~,mdl] = fileparts(file);
copyfile('Cart19_case1.slx',file);
load_system(file)
chart = find(sfroot,'-isa','Stateflow.EMChart','Path',[mdl '/Guidance']);
chart.Script = sprintf(['function y=command(t,z)\n' ...
    'V=%.17g; D=%.17g*(t>=%.17g);\ny=[V;D;z(9)];\nend'],V,D,t0);
set_param([mdl '/State'],'InitialCondition',mat2str(z(1:9),17))
for i=1:4
    set_param(sprintf('%s/Wheel%d/Drive26/OmegaMemory',mdl,i),'InitialCondition',num2str(z(9+i),17))
end
set_param(mdl,'StopTime',num2str(N/1000,17))
save_system(mdl)
open_system(mdl)
out = sim(mdl,'ReturnWorkspaceOutputs','on');
H = out.history19;
fprintf('Копия Simulink: %s\n',file)
end

