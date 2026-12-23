from scan import *
import re
for p in (root/'simulink').rglob('*.slx'):
 try:
  with ZipFile(p) as z:
   for n in z.namelist():
    if not n.startswith('simulink/systems/') or not n.endswith('xml'):continue
    s=z.read(n).decode()
    for block in re.findall(r'<Block .*?</Block>',s,re.S):
     if 'Level-2 MATLAB' in block or 'msfuntmpl' in block:
      print(p,n,block[:1350]);raise SystemExit
 except Exception:pass
