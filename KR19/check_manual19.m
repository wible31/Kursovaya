function check_manual19
prev=get(groot,'DefaultFigureVisible'); restore=onCleanup(@() set(groot,'DefaultFigureVisible',prev)); set(groot,'DefaultFigureVisible','off')
step=0; last=-100;
tm=timer('ExecutionMode','fixedSpacing','Period',.3,'TimerFcn',@press);
guard=onCleanup(@() delete(tm));
start(tm)
A=run19(9);
stop(tm)
disp([step max(A(:,9)) max(A(:,8)) min(A(:,8)) A(end,9) A(end,8) max(A(:,10))]);assert(step>=9 && max(A(:,9))>=1 && max(A(:,8))==2 && min(A(:,8))==-2 && A(end,9)==0 && A(end,8)==0 && max(A(:,10))>0)
disp('PASS: manual mode, speed, steering, stop, exit')
 function press(~,~)
  f=findall(groot,'Type','figure','Name','Up/down: speed | Left/right: steering | Space: stop');
  if isempty(f) || isempty(get(f(1),'KeyPressFcn')),return,end
  n=getappdata(f(1),'frame19'); if isempty(n) || n-last<100, return, end; last=n; step=step+1;
  keys={'uparrow','uparrow','leftarrow','rightarrow','rightarrow','downarrow','space','space'};
  if step>numel(keys),close(f(1));return,end
  feval(get(f(1),'KeyPressFcn'),f(1),struct('Key',keys{step}));
 end
end


