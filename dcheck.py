import pypdf,pypdfium2 as pdf
from PIL import Image
f='Defense19.pdf';d=pdf.PdfDocument(f);out=Image.new('RGB',(8*124,176*((len(d)+7)//8)),'#aaaaaa')
for i,p in enumerate(pypdf.PdfReader(f).pages):
 t=p.extract_text().strip();print(i+1,t.splitlines()[1][:25],len(t))
 out.paste(d[i].render(scale=.203).to_pil(),(124*(i%8),176*(i//8)))
out.save('dcheck.png')
