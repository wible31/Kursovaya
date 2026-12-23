from pathlib import Path
from docx import Document
from PIL import Image
root=Path('Variant19');out=Path('matlab_print19')
d=Document(next(root.glob('03*/*19.docx')))
for i,name in zip([2,3,4,5,6,7,8,9,13],['03','04','05','06','07','08','09','10','G4']):
 k=d.inline_shapes[i];path=out/'Figures19'/('Fig_'+name+'.png')
 im=Image.open(path);print(name,im.size,im.info.get('dpi'))
 d.part.related_parts[k._inline.graphic.graphicData.pic.blipFill.blip.embed]._blob=path.read_bytes()
 k.height=round(k.width*im.height/im.width)
p=d.paragraphs[189]
p.runs[0].text='Графики построены в MATLAB функцией figures19 по данным history19 из Simulink. Для независимой проверки программа check.py на Python сохраняет отсчёты через 0,01 с. В таблице 3 приведены условия опытов. Начальные координаты, курс, поперечная и угловая скорости равны нулю.'
d.save(out/'course.docx')
