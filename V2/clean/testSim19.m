function testSim19
for j=1:8
 mdl=sprintf('Cart19_case%d',j);
 if ~isfile([mdl '.slx']), build19(j); end
 out=sim(mdl,'ReturnWorkspaceOutputs','on');
 compare19(out.history19,j);
end
end
