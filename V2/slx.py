from scan import *
from io import BytesIO
z=ZipFile(BytesIO(ZipFile(root/'simulink/simulink/templates/core/factory_default_model.sltx').read('fsroot/factory_default_model.slx')))
def read(n):return z.read(n).decode()
import re,uuid
from check_slx import check
from zipfile import ZIP_STORED
for j,T in enumerate([8,6,12,6,9,16,42,18],1):
 u=[0,10,0,0,5,5,0,0][j-1]
 sys=read('simulink/systems/system_root.xml').replace('</System>',f'''
  <P Name="SIDHighWatermark">3</P>
  <Block BlockType="M-S-Function" Name="Dynamics" SID="1">
    <PortCounts in="1" out="2"/>
    <P Name="Position">[225, 90, 395, 180]</P>
    <P Name="ZOrder">1</P>
    <P Name="FunctionName">cart_step</P>
    <P Name="Parameters">{j}</P>
  </Block>
  <Block BlockType="UnitDelay" Name="Memory" SID="2">
    <P Name="Position">[260, 240, 340, 290]</P>
    <P Name="ZOrder">2</P>
    <P Name="BlockMirror">on</P>
    <P Name="InitialCondition">[0;0;0;{u};0;0;0;0;1]</P>
    <P Name="SampleTime">0.001</P>
  </Block>
  <Block BlockType="ToWorkspace" Name="Record" SID="3">
    <PortCounts in="1"/>
    <P Name="Position">[495, 145, 615, 185]</P>
    <P Name="ZOrder">3</P>
    <P Name="VariableName">history19</P>
    <P Name="MaxDataPoints">inf</P>
    <P Name="SaveFormat">Array</P>
    <P Name="SampleTime">-1</P>
  </Block>
  <Line>
    <P Name="Src">1#out:1</P>
    <P Name="Points">[45, 0; 0, 155]</P>
    <P Name="Dst">2#in:1</P>
  </Line>
  <Line>
    <P Name="Src">2#out:1</P>
    <P Name="Points">[-110, 0; 0, -130]</P>
    <P Name="Dst">1#in:1</P>
  </Line>
  <Line>
    <P Name="Src">1#out:2</P>
    <P Name="Points">[75, 0; 0, 5]</P>
    <P Name="Dst">3#in:1</P>
  </Line>
</System>''')
 cfg=read('simulink/configSet0.xml').replace('<P Name="SolverName" Class="char">VariableStepAuto</P>',f'''<P Name="StopTime" Class="char">{T}</P>
        <P Name="FixedStep" Class="char">0.001</P>
        <P Name="SolverName" Class="char">FixedStepDiscrete</P>''')
 bd=read('simulink/blockdiagram.xml').replace('4ff793a1-69e8-4fae-b569-176db7ecb3a0',str(uuid.uuid4()))
 changes={'simulink/graphicalInterface.json':read('simulink/graphicalInterface.json').replace('VariableStepAuto','FixedStepDiscrete'),'simulink/systems/system_root.xml':sys,'simulink/configSet0.xml':cfg,'simulink/blockdiagram.xml':bd}
 file=Path('KR19/Cart19_case%d.slx'%j)
 with ZipFile(file,'w',ZIP_STORED) as out:
  for n in z.namelist():out.writestr(n,changes.get(n,z.read(n)))
 check(file)

