import pypdf,pypdfium2 as pdf
from PIL import Image
f='KR19/KR19.pdf';d=pdf.PdfDocument(f);out=Image.new('RGB',(6*155,220*((len(d)+5)//6)),'#aaaaaa')
for i,p in enumerate(pypdf.PdfReader(f).pages):
 t=p.extract_text().strip();print(i+1,t[:30],len(t),t[-4:])
 out.paste(d[i].render(scale=.255).to_pil(),(155*(i%6),220*(i//6)))
out.save('sheet.png')
