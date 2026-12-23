from docx import Document
from docx.shared import Cm,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_TAB_ALIGNMENT,WD_TAB_LEADER
from pathlib import Path
import math
d=Document();s=d.sections[0];s.page_width=Cm(21);s.page_height=Cm(29.7);s.left_margin=Cm(2.1);s.right_margin=Cm(1.8);s.top_margin=Cm(2);s.bottom_margin=Cm(1.9)
ink='162E48';accent='006C6A';base='253748';amber='874407'
def run(p,t,sz=13,c=base,b=False,f='Calibri'):
 r=p.add_run(t);r.font.name=f;r.bold=b;r.font.size=Pt(sz);r.font.color.rgb=RGBColor.from_string(c)
def para(t='',sz=13,c=base,b=False,f='Calibri',bg='',space=6,top=0,al=0,p=None):
 if p is None:p=d.add_paragraph()
 p.alignment=al;pf=p.paragraph_format;pf.space_after=Pt(space);pf.space_before=Pt(top);pf.line_spacing=1.12
 if bg:
  e=OxmlElement('w:shd');e.set(qn('w:fill'),bg);p._p.get_or_add_pPr().append(e);pf.left_indent=Cm(.15);pf.right_indent=Cm(.1)
 run(p,t,sz,c,b,f);return p
para('МАИ     /     ИНФОРМАЦИОННЫЕ ТЕХНОЛОГИИ                                          ВАРИАНТ  19',10,accent,True,p=s.header.paragraphs[0])
p=para('И. Д. Щетинкин     •     Подготовка к защите                                         М3О-226Б-24      /      ',10,ink,p=s.footer.paragraphs[0])
e=OxmlElement('w:fldSimple');e.set(qn('w:instr'),'PAGE');p._p.append(e)
def page(t,cat):
 p=para(cat.upper(),10,accent,True,space=5);p.paragraph_format.page_break_before=True
 p=para(t,21,ink,True,space=12)
 e=OxmlElement('w:outlineLvl');e.set(qn('w:val'),'0');p._p.get_or_add_pPr().append(e)
def code(t):para(t,10.4,ink,False,'Consolas','EDF3F7',7)
def h(t):para(t,14,accent,True,top=3,space=3)
def box(t):para(t,12.5,amber,True,'Calibri','FFF2DE',6,4)
def pic(t,w):para('',space=5,al=1).add_run().add_picture(t+'.png',width=Cm(w))
def lines(ls):
 for v in ls:
  if not v:continue
  if v.startswith('+'):h(v[1:])
  elif v.startswith('!'):box(v[1:])
  elif v.startswith('>'):code(v[1:].replace('~n','\n'))
  elif v.startswith('='):para(v[1:],13,ink,False,'Cambria Math','E6F3F0',7,2,1)
  elif v.startswith('@'):n,w=v[1:].split();pic(n,float(w))
  elif v.startswith('$'):
   n,i,k=v[1:].split();a=Path('KR19/'+n+'.m').read_text().splitlines();code('\n'.join(f'{j:2}  {r}' for j,r in enumerate(a,1) if int(i)<=j<=int(k)))
  else:para(v)
pages=[]
for section in Path('guide.txt').read_text(encoding='utf-8-sig').strip().split('\n#'):
 title,*ls=section.splitlines()
 if title.startswith('%'):cat=title[1:];continue
 pages.append((title,cat,ls))
para('ЗАЩИТА КУРСОВОЙ РАБОТЫ',13,accent,True,top=24)
para('Как движется\nчетырёхколёсная тележка',29,ink,True)
para('От первого запуска MATLAB до объяснения сил, кода и результатов Simulink',16,accent)
pic('demo7',16.6)
para('Щетинкин Иван Дмитриевич   •   М3О-226Б-24',14,ink,True)
para('На графиках показан реальный запуск Cart19_case7 в Simulink R2025b. Синяя линия слева сверху показывает путь центра масс. Красные кружки обозначают цели. Справа внизу индекс доходит до 9 после восьмой точки.')
box('Если до защиты осталось десять минут, открой страницы 4–8 и последнюю страницу. Для полноценной подготовки повтори вычисления на бумаге и запусти демонстрацию самостоятельно.')
for n in range(2):
 page(['С чего начать и как считать','Код, опыты и вопросы'][n],'Навигация  /  '+str(n+1)+' из 2')
 half=math.ceil(len(pages)/2)
 for j,(t,c,ls) in enumerate(pages,4):
  if (j-4)//half!=n:continue
  p=para(t+'\t'+str(j),12,ink,space=5)
  p.paragraph_format.tab_stops.add_tab_stop(Cm(16.8),WD_TAB_ALIGNMENT.RIGHT,WD_TAB_LEADER.DOTS)
for j,(t,c,ls) in enumerate(pages,4):
 page(t,c+'   /   '+str(j).zfill(2));lines(ls)
d.core_properties.title='Защита курсовой работы • Вариант 19';d.core_properties.author='И. Д. Щетинкин'
d.save('Defense19.docx')
print(len(pages)+3)
