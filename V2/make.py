from read import *
from docx.shared import Cm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_TAB_ALIGNMENT,WD_TAB_LEADER
d=Document(ref)
body=d._element.body
for el in list(body)[38:]:
 if not el.tag.endswith('sectPr'):body.remove(el)
s=d.sections[0];s._sectPr.find(qn("w:pgNumType")).set(qn("w:start"),"1");s.different_first_page_header_footer=True
for f in [s.header,s.footer,s.first_page_footer,s.first_page_header]:
 for el in list(f._element):f._element.remove(el)
def style(p,al=3,space=1.5,indent=0):
 p.alignment=al;f=p.paragraph_format;f.first_line_indent=Cm(indent);f.space_after=Pt(0);f.space_before=Pt(0);f.line_spacing=space;f.left_indent=f.right_indent=Cm(0);f.keep_with_next=False;f.keep_together=False
def run(p,t,size=14,bold=False,font='Times New Roman'):
 r=p.add_run(t);r.font.name=font;r.font.size=Pt(size);r.bold=bold;r.font.color.rgb=RGBColor(0,0,0);return r
p=s.footer.add_paragraph();style(p,1,1);el=OxmlElement('w:fldSimple');el.set(qn('w:instr'),'PAGE');p._p.append(el);d.styles['Footer'].font.size=Pt(14);d.styles['Footer'].font.name='Times New Roman'
for i,p in enumerate(d.paragraphs):
 if i in [16,17,18,25,29,31]:p.text={16:'«Информационные технологии»',17:'на тему',18:'«Исследование подвижного объекта в среде имитационного моделирования»\nВариант 19',25:'Выполнил студент гр. М3О-226Б-24',29:'Принял ______________________',31:'_____________________________'}[i]
 style(p,2 if 25<=i<=31 else 1,1)
 for r in p.runs:r.font.name='Times New Roman';r.font.size=Pt(14 if p.text.strip() else 12)
def par(t,al=3,sp=1.5,sz=14,bold=False):
 p=d.add_paragraph();style(p,al,sp,1.25 if al==3 else 0);run(p,t,sz,bold);return p
def head(t):
 p=par(t,1,1.5,14,True);p.paragraph_format.page_break_before=True;p.paragraph_format.space_after=Pt(9)
 e=OxmlElement('w:outlineLvl');e.set(qn('w:val'),'0');p._p.get_or_add_pPr().append(e)
def table(rows):
 tab=d.add_table(rows=0,cols=len(rows[0].split('|')));tab.alignment=1
 edges=OxmlElement('w:tblBorders')
 for key in ['top','bottom','left','right','insideH','insideV']:
  e=OxmlElement('w:'+key);e.set(qn('w:val'),'single');e.set(qn('w:sz'),'5');edges.append(e)
 tab._tbl.tblPr.append(edges)
 for i,line in enumerate(rows):
  for cell,v in zip(tab.add_row().cells,line.split('|')):
   p=cell.paragraphs[0];style(p,1,1.15);run(p,v,13,i==0)
pages=Path('body.txt').read_text(encoding='utf-8-sig').strip().split('\n#')
head('СОДЕРЖАНИЕ')
for i,page in enumerate(pages,3):
 t=page.splitlines()[0]
 if t.startswith('~'):continue
 p=par(t+'\t'+str(i),0,1.03);p.paragraph_format.tab_stops.add_tab_stop(Cm(17.7),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
for page in pages:
 title,*lines=page.splitlines();head(title.lstrip('~'))
 for line in lines:
  if not line:continue
  if line.startswith('@'):
   name,width,cap=line[1:].split('|');p=par('',1,1);p.add_run().add_picture(name+'.png',width=Cm(float(width)));par(cap,1)
  elif line.startswith('!'):par(line[1:],0); 
  elif line.startswith('|'):table(line[1:].split('/'))
  elif line.startswith('='):
   p=par('',0);ts=p.paragraph_format.tab_stops;ts.clear_all();ts.add_tab_stop(Cm(9),WD_TAB_ALIGNMENT.CENTER);ts.add_tab_stop(Cm(17.8),WD_TAB_ALIGNMENT.RIGHT);run(p,'\t'+line[1:].replace('|','\t'))
  elif line.startswith('$'):
   file,start,end=line[1:].split();ls=Path(('' if file=='answer' else 'KR19/')+file+'.m').read_text(encoding='utf-8-sig').splitlines()[int(start):int(end)]
   p=par('',0,1);run(p,'\n'.join(ls),10,False,'Consolas')
  else:par(line)
d.core_properties.title='Исследование подвижного объекта. Вариант 19';d.core_properties.author='Щетинкин Иван Дмитриевич'
d.save('KR19/KR19.docx')


for rid,rel in list(d.part.rels.items()):
 if (rel.reltype.endswith('/image') or rel.is_external) and ('"'+rid+'"') not in d._element.xml:
  d.part.drop_rel(rid)
d.save('KR19/KR19.docx')
