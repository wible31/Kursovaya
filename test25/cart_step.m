function cart_step(block)
block.NumDialogPrms=1;
block.NumInputPorts=1; block.NumOutputPorts=2;
block.SetPreCompPortInfoToDefaults;
block.InputPort(1).Dimensions=9;
block.InputPort(1).DirectFeedthrough=true;
block.OutputPort(1).Dimensions=9;
block.OutputPort(2).Dimensions=16;
block.SampleTimes=[.001 0];
block.RegBlockMethod('Outputs',@outputs);
end
function outputs(b)
j=b.DialogPrm(1).Data;
[~,~,P]=initial19(j);
[n,r]=motion19(b.CurrentTime,b.InputPort(1).Data(:),j,P);
b.OutputPort(1).Data=n;
b.OutputPort(2).Data=r(:);
end
