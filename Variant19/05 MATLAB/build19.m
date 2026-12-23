function mdl=build19(j)
% Generate a self-contained fixed-step SLX. No external callbacks.
if nargin==0, j=7; end
assert(ismember(j,1:8))
[z,T,P]=initial19(j);
mdl=sprintf('Cart19_case%d',j);
assert(~bdIsLoaded(mdl) && ~isfile([mdl '.slx']),'Close and archive previous model first')
load_system('simulink'); new_system(mdl);
set_param(mdl,'SolverType','Fixed-step','Solver','FixedStepDiscrete',...
 'FixedStep','0.001','StopTime',num2str(T),'ReturnWorkspaceOutputs','on');
a=mdl;
add_block('simulink/Sources/Digital Clock',[a '/Clock'],'SampleTime','0.001')
blk(a,'State','UnitDelay','SampleTime','0.001','InitialCondition',mat2str(z(1:9)))
% Embed only the command law. Body, tire and drive are Simulink diagrams.
source=fileread(which('motion19'));
cmd=extractBefore(extractAfter(source,'V=4; D=0;'),' case 9');

script=sprintf(['function y=command(t,z)\nX=z(1);Y=z(2);a=z(3);k=z(9);\n' ...
 'P=%s; j=%d; V=4; D=0;\n%s\nend\ny=[V;max(-40,min(40,D));k];\nend'],mat2str(P),j,cmd);
chart(a,'Guidance',script)
wire(a,'Clock','Guidance',1);wire(a,'State','Guidance',2)
sub(a,'Loads',{'StateIn'});
xy=[1.4 .9;1.4 -.9;-1.4 -.9;-1.4 .9];
for i=1:4
 n=num2str(i); b=[a '/Loads'];
 fn(b,['Q' n],sprintf('4414.5-1170*(u(7)*(%g)/7.84+u(8)*(%g)/3.24)',xy(i,:)),{'StateIn'})
 port(b,['Load' n],['Q' n])
end
finish(b);wire(a,'State','Loads',1)
for i=1:4
 name=['Wheel' num2str(i)];
 wheel(a,name,xy(i,1),xy(i,2),z(9+i))
 wire(a,'State',name,1);wire(a,'Guidance',name,2);wire(a,['Loads/' num2str(i)],name,3)
end
op(a,'Road','Sum','++++',{'Wheel1','Wheel2','Wheel3','Wheel4'})
body(a)
wire(a,'State','Body',1);wire(a,'Road','Body',2);wire(a,'Guidance','Body',3)
wire(a,'Body','State',1)
chart(a,'Measurements',sprintf(['function y=record(t,z,c,f)\n' ...
 'v=hypot(z(4),z(5));R=Inf; if abs(z(6))>1e-6,R=v/abs(z(6));end\n' ...
 'y=[t;z(1);z(2);z(3)*180/pi;z(4);z(5);z(6);c(2);c(1);v;f(1);f(2);R;c(3);f(3);f(4)];\nend']))
inputs(a,'Measurements',{'Clock','State','Guidance','Body/2'})
mux(a,'History',{'Measurements','Wheel1/2','Wheel2/2','Wheel3/2','Wheel4/2'})
blk(a,'Record','ToWorkspace','VariableName','history19','SaveFormat','Array','MaxDataPoints','inf','SampleTime','-1')
blk(a,'Vector','Reshape','OutputDimensionality','1-D array')
wire(a,'History','Vector',1);wire(a,'Vector','Record',1)
mux(a,'Forces',{'Wheel1/3','Wheel2/3','Wheel3/3','Wheel4/3'})
blk(a,'ContactLog','ToWorkspace','VariableName','forces19','SaveFormat','Array','MaxDataPoints','inf')
wire(a,'Forces','ContactLog',1)
set_param(a,'SimulationCommand','update')
layout19(a)
save_system(a)
end

function wheel(a,name,x,y,o)
b=sub(a,name,{'Chassis','Command','Normal'});
c=sub(b,'Contact',{'Vehicle','Cmd','Q','Omega'});
fn(c,'Longitudinal',sprintf('u(4)-u(6)*(%g)',y),{'Vehicle'})
fn(c,'Lateral',sprintf('u(5)+u(6)*(%g)',x),{'Vehicle'})
fn(c,'Steering',sprintf('u(2)*%.17g',(x>0)*pi/180),{'Cmd'})
fn(c,'Along','u(1)*cos(u(3))+u(2)*sin(u(3))',{'Longitudinal','Lateral','Steering'})
fn(c,'Across','u(2)*cos(u(3))-u(1)*sin(u(3))',{'Longitudinal','Lateral','Steering'})
gain(c,'RimSpeed',.39,'Omega')
op(c,'SlipX','Sum','+-',{'Along','RimSpeed'})
fn(c,'SlipSpeed','sqrt(u(1)^2+u(2)^2)',{'SlipX','Across'})
fn(c,'Ratio','2*u(1)/(abs(u(2))+2+abs(abs(u(2))-2))',{'SlipSpeed','RimSpeed'})
fn(c,'Ellipse','sqrt(u(1)^2+0.81*u(2)^2)',{'Across','SlipX'})
fn(c,'MuLimit','1.8*u(1)/(u(2)+1e-14+abs(u(2)-1e-14))',{'SlipSpeed','Ellipse'})
fn(c,'Friction','u(1)*(1-exp(-10*u(2)))*(1+exp(-5*u(2)))',{'MuLimit','Ratio'})
fn(c,'TractionScale','-2*u(1)*u(2)/(u(3)+1e-14+abs(u(3)-1e-14))',{'Friction','Q','SlipSpeed'})
op(c,'TireX','Product','**',{'TractionScale','SlipX'})
op(c,'TireY','Product','**',{'TractionScale','Across'})
fn(c,'Velocity','sqrt(u(1)^2+u(2)^2)',{'Longitudinal','Lateral'})
fn(c,'Rolling','-0.06*u(1)*u(2)/(u(3)+0.1+abs(u(3)-0.1))',{'Q','Along','Velocity'})
fn(c,'VehicleRate','u(6)',{'Vehicle'})
fn(c,'SpinLoss','-0.375*u(1)*u(2)*0.15349900619197326*u(3)/(abs(u(3))+u(4)+0.01)',{'MuLimit','Q','VehicleRate','Velocity'})
port(c,'Error','SlipX');port(c,'ContactForce','TireX')
mux(c,'Local',{'TireX','TireY','Rolling','SpinLoss','Steering'})
port(c,'TireData','Local');finish(c)
d=sub(b,'Drive26',{'Vehicle','Cmd','Slip','TireX'});
fn(d,'SpeedError','u(10)-u(4)',{'Vehicle','Cmd'})
gain(d,'Feedback',200,'SpeedError')
fn(d,'Compensation','51.65*tanh(10*u(1))',{'Cmd'})
gain(d,'SlipGain',100,'Slip')
op(d,'Demand','Sum','+++',{'Feedback','Compensation','SlipGain'})
blk(d,'Md','Saturate','UpperLimit','500','LowerLimit','-650')
wire(d,'Demand','Md',1)
gain(d,'Mc',.39,'TireX')
op(d,'TorqueBalance','Sum','+-',{'Md','Mc'})
gain(d,'InverseInertia',1/8,'TorqueBalance')
gain(d,'TimeStep',.001,'InverseInertia')

blk(d,'OmegaMemory','UnitDelay','SampleTime','0.001','InitialCondition',num2str(o,17))
op(d,'Euler','Sum','++',{'TimeStep','OmegaMemory'})
wire(d,'Euler','OmegaMemory',1)
port(d,'Omega','OmegaMemory');port(d,'MotorTorque','Md');port(d,'LoadTorque','Mc');finish(d)
e=sub(b,'Resolve',{'Local'});
fn(e,'GripX','u(1)*cos(u(5))-u(2)*sin(u(5))',{'Local'})
fn(e,'GripY','u(1)*sin(u(5))+u(2)*cos(u(5))',{'Local'})
fn(e,'RollX','u(3)*cos(u(5))',{'Local'})
fn(e,'RollY','u(3)*sin(u(5))',{'Local'})
fn(e,'Spin','u(4)',{'Local'})
op(e,'Fx','Sum','++',{'GripX','RollX'})
op(e,'Fy','Sum','++',{'GripY','RollY'})
gain(e,'ArmX',x,'Fy');gain(e,'ArmY',y,'Fx')
op(e,'Yaw','Sum','+-+',{'ArmX','ArmY','Spin'})
mux(e,'Wrench',{'Fx','Fy','Yaw'});port(e,'Result','Wrench')
mux(e,'Components',{'GripX','GripY','RollX','RollY','Spin'});port(e,'Details','Components');finish(e)
inputs(b,'Contact',{'Chassis','Command','Normal','Drive26'})
inputs(b,'Drive26',{'Chassis','Command','Contact','Contact/2'})
wire(b,'Contact/3','Resolve',1)
mux(b,'DriveLog',{'Drive26','Drive26/2','Drive26/3','Normal'})
port(b,'Wrench','Resolve');port(b,'DriveData','DriveLog');port(b,'Forces','Resolve/2');finish(b)
end

function body(a)
b=sub(a,'Body',{'StateIn','RoadIn','Cmd'});
fn(b,'Speed','sqrt(u(4)^2+u(5)^2)',{'StateIn'})
fn(b,'AirX','-0.21609*u(1)*u(5)',{'Speed','StateIn'})
fn(b,'AirY','-0.21609*u(1)*u(6)',{'Speed','StateIn'})
fn(b,'Ax','(u(1)+u(4))/1800',{'RoadIn','AirX'})
fn(b,'Ay','(u(2)+u(4))/1800',{'RoadIn','AirY'})
fn(b,'YawAcceleration','u(3)/2000',{'RoadIn'})
fn(b,'WorldX','u(4)*cos(u(3))-u(5)*sin(u(3))',{'StateIn'})
fn(b,'WorldY','u(4)*sin(u(3))+u(5)*cos(u(3))',{'StateIn'})
fn(b,'CourseRate','u(6)',{'StateIn'})
fn(b,'Du','u(10)+u(6)*u(5)',{'StateIn','Ax'})
fn(b,'Dv','u(10)-u(6)*u(4)',{'StateIn','Ay'})
mux(b,'Derivative',{'WorldX','WorldY','CourseRate','Du','Dv','YawAcceleration'})
gain(b,'TimeStep',.001,'Derivative')
blk(b,'Split','Demux','Outputs','[6 3]');wire(b,'StateIn','Split',1)
blk(b,'Past','Terminator');wire(b,'Split/2','Past',1)
op(b,'Euler','Sum','++',{'Split','TimeStep'})
fn(b,'Index','u(3)',{'Cmd'})
mux(b,'Next',{'Euler','Ax','Ay','Index'});port(b,'StateOut','Next')
mux(b,'Data',{'Ax','Ay','AirX','AirY'});port(b,'Measured','Data');finish(b)
end

function b=sub(a,n,ins)
blk(a,n,'SubSystem');b=[a '/' n];
for k=1:numel(ins), blk(b,ins{k},'Inport','Port',num2str(k));end
end
function port(a,n,s)
blk(a,n,'Outport');wire(a,s,n,1)
end
function chart(a,n,code)
add_block('simulink/User-Defined Functions/MATLAB Function',[a '/' n])
rt=sfroot; c=rt.find('-isa','Stateflow.EMChart','Path',[a '/' n]);c.Script=code;
end
function fn(a,n,expr,src)
if numel(src)>1
 mux(a,[n 'In'],src);src={[n 'In']};
end
blk(a,n,'Fcn','Expr',expr);wire(a,src{1},n,1)
end
function gain(a,n,v,s)
blk(a,n,'Gain','Gain',num2str(v,17));wire(a,s,n,1)
end
function op(a,n,kind,signs,src)
blk(a,n,kind,'Inputs',signs);inputs(a,n,src)
end
function mux(a,n,src)
blk(a,n,'Mux','Inputs',num2str(numel(src)),'ShowName','off');inputs(a,n,src)
end
function inputs(a,n,src)
for i=1:numel(src),wire(a,src{i},n,i);end
end
function wire(a,s,n,i)
if ~contains(s,'/'), s=[s '/1'];end
add_line(a,s,[n '/' num2str(i)])
end
function blk(a,n,kind,varargin)
add_block(['built-in/' kind],[a '/' n],varargin{:})
end
function finish(a)
Simulink.BlockDiagram.arrangeSystem(a,'FullLayout','true')
set_param(a,'ZoomFactor','FitSystem')
end



