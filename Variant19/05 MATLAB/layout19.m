function layout19(a)
% Reconnect the top level only, keeping port order and all signal paths.
names={'Clock','State','Guidance','Loads','Wheel1','Wheel2','Wheel3','Wheel4','Road','Body','Measurements','History','Vector','Record','Forces','ContactLog'};
pos=[40 50 105 85;40 200 105 250;175 45 300 130;185 320 295 535;...
 395 150 550 240;395 285 550 375;395 420 550 510;395 555 550 645; ...
 680 195 710 535;790 150 955 285;1025 40 1170 150;1040 325 1048 520;...
 1100 390 1140 435;1195 386 1320 439;785 555 793 675;850 585 995 645];
colors={'[0.78 0.87 1]','[0.78 0.87 1]','[1 0.91 0.67]','[0.78 0.87 1]','[0.72 0.91 0.90]','[0.72 0.91 0.90]','[0.72 0.91 0.90]','[0.72 0.91 0.90]','[1 0.91 0.67]','[0.79 0.93 0.76]','[1 0.91 0.67]','black','white','[1 0.82 0.67]','black','[1 0.82 0.67]'};
set_param([a '/Road'],'IconShape','rectangular')
list={};
for k=1:numel(names)
 p=[a '/' names{k}];conn=get_param(p,'PortConnectivity');id=0;
 for b=1:length(conn)
  if isempty(conn(b).SrcBlock)||conn(b).SrcBlock<0, continue,end
  id=id+1;
  list(end+1,:)={sprintf('%s/%d',get_param(conn(b).SrcBlock,'Name'),conn(b).SrcPort+1),sprintf('%s/%d',names{k},id)};
 end
end
assert(size(list,1)==39,'Connection count mismatch')
for k=1:size(list,1),delete_line(a,list{k,1},list{k,2});end
for k=1:numel(names)
 p=[a '/' names{k}];set_param(p,'Position',pos(k,:),'BackgroundColor',colors{k})
 if any(k==[4:8 10]),set_param(p,'ContentPreviewEnabled','off');end
end
for k=1:size(list,1),add_line(a,list{k,1},list{k,2},'autorouting','smart');end
set_param(a,'ZoomFactor','FitSystem')
end

