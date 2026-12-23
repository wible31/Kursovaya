from pathlib import Path
from docx import Document
b=Path.home()/'Downloads/Telegram Desktop'
ref=next((Path.home()/'OneDrive/Desktop').glob('Курсовая Инфа Щетинкин И Д.docx'))
if __name__=='__main__':
 for f in [*b.glob('ТЗ на КР-2.docx'),*b.glob('Варианты КР ИТ*26.docx'),ref]:
  d=Document(f)
  print('\n'.join(str(i)+' '+p.text for i,p in enumerate(d.paragraphs) if i<40 or 'Heading' in p.style.name)[:2700])
  for t in d.tables[:3]:
   for i,r in enumerate(t.rows):
    if i<3 or i in [18,19,20]:print('|'.join(c.text for c in r.cells)[:300])
 import fitz
 pdf=fitz.open(next(b.glob('Описание мат модели 4.pdf')))
 print(len(pdf),pdf[0].get_text()[:400])
