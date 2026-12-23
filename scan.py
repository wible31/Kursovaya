from pathlib import Path
from zipfile import ZipFile
root=Path('E:/MATLAB/R2026a/toolbox')
def models():
 for p in sorted(root.rglob('*.slx'),key=lambda f:f.stat().st_size):
  try:
   with ZipFile(p) as z:
    if b'<Model>' in z.read('simulink/blockdiagram.xml'):yield p
  except:pass
if __name__=='__main__':
 import itertools
 for p in itertools.islice(models(),8):print(p)
