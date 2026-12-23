function mdl=build19(j)
if nargin<1, j=7; end
[z,T]=initial19(j);
mdl=sprintf('Cart19_case%d',j);
if bdIsLoaded(mdl), error('Close the model before rebuilding'); end
if isfile([mdl '.slx']), error('Generated file exists. Open or rename it first.'); end
load_system('simulink'); new_system(mdl);
set_param(mdl,'SolverType','Fixed-step','Solver','FixedStepDiscrete',...
 'FixedStep','0.001','StopTime',num2str(T));
add_block('built-in/M-S-Function',[mdl '/Dynamics'],'FunctionName','cart_step',...
 'Parameters',num2str(j),'Position',[225 90 395 180]);
add_block('simulink/Discrete/Unit Delay',[mdl '/Memory'],...
 'InitialCondition',mat2str(z),'SampleTime','0.001',...
 'Orientation','left','Position',[260 240 340 290]);
add_block('simulink/Sinks/To Workspace',[mdl '/Record'],...
 'VariableName','history19','SaveFormat','Array','MaxDataPoints','inf',...
 'Position',[495 145 615 185]);
add_line(mdl,'Dynamics/1','Memory/1','autorouting','on');
add_line(mdl,'Memory/1','Dynamics/1','autorouting','on');
add_line(mdl,'Dynamics/2','Record/1','autorouting','on');
set_param(mdl,'SimulationCommand','update');
save_system(mdl);
end


