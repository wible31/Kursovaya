from slx import *
import re
need=['ToWorkspace','UnitDelay','M-S-Function']
for p in (root/'simulink').rglob('*.slx'):
 if not need:break
 try:
  with ZipFile(p) as g:
   for n in g.namelist():
    if not n.startswith('simulink/systems/') or not n.endswith('xml'):continue
    for b in re.findall(r'<Block .*?</Block>',g.read(n).decode(),re.S):
     for k in need[:]:
      if 'BlockType="'+k+'"' in b[:70] and (k!='M-S-Function' or 'Name="Parameters"' in b):
       print(b[:850]);need.remove(k)
 except Exception:pass
