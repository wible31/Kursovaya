from zipfile import ZipFile
from xml.etree import ElementTree as ET
from pathlib import Path
import posixpath
def check(file):
 with ZipFile(file) as z:
  assert z.testzip() is None
  files=set(z.namelist())
  for n in files:
   if not n.endswith(('.xml','.rels')):continue
   tree=ET.fromstring(z.read(n))
   if n.endswith('.rels'):
    for el in tree:
     if el.get('TargetMode')=='External':continue
     target=posixpath.normpath(posixpath.join(posixpath.dirname(posixpath.dirname(n)),el.get('Target'))).lstrip('/')
     assert target in files,(n,target)
  sys=ET.fromstring(z.read('simulink/systems/system_root.xml'))
  blocks={el.get('Name'):el for el in sys.findall('Block')}
  assert set(blocks)=={'Dynamics','Memory','Record'}
  links={(a.findtext("P[@Name='Src']"),a.findtext("P[@Name='Dst']")) for a in sys.findall('Line')}
  d,m,r=[blocks[n].get('SID') for n in ('Dynamics','Memory','Record')]
  assert links=={(d+'#out:1',m+'#in:1'),(m+'#out:1',d+'#in:1'),(d+'#out:2',r+'#in:1')}
  j=int(file.stem[-1])
  cfg=ET.fromstring(z.read('simulink/configSet0.xml'))
  assert float(cfg.findtext(".//P[@Name='FixedStep']"))==.001
  assert float(cfg.findtext(".//P[@Name='StopTime']"))==[8,6,12,6,9,16,42,18][j-1]
  assert 'cart_step' in ET.tostring(blocks['Dynamics'],encoding='unicode')
  print(file.name,'OK')
if __name__=='__main__':
 for i in range(1,9):check(Path('KR19/Cart19_case%d.slx'%i))
