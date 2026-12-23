from pathlib import Path
from docx import Document
from docx.shared import Mm,Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_TAB_ALIGNMENT as TA,WD_TAB_LEADER as TL
import re
root=Path('Variant19');out=Path('format19')
d=Document(next(root.glob('03*/*19.docx')))
ps=d.paragraphs
d.sections[0].left_margin=Mm(30)
def node(tag,*kids):
 x=OxmlElement('m:'+tag)
 for y in kids:x.append(y)
 return x
def run(s):
 t=node('t');t.text=s;t.set(qn('xml:space'),'preserve')
 return node('r',t)
def parse(s):
 a=[]
 while s:
  if s[0]=='}':return a,s[1:]
  if s[0]=='(' and s.startswith('(μ'):
   b,tail=s[1:].split(')',1)
   a.append(node('d',node('dPr'),node('e',*parse(b)[0])));s=tail;continue
  if s[0]=='|':
   a1=node('begChr');a2=node('endChr')
   for x in (a1,a2):x.set(qn('m:val'),'|')
   a.append(node('d',node('dPr',a1,a2),node('e',run(s[1]))));s=s[3:];continue
  if s[0] in '#_^@':
   k=s[0];assert s[1]=='{',s
   b,s=parse(s[2:])
   if k=='#':
    assert s[0]=='{';c,s=parse(s[1:]);a.append(node('f',node('num',*b),node('den',*c)))
   elif k=='@':
    h=node('degHide');h.set(qn('m:val'),'1')
    a.append(node('rad',node('radPr',h),node('deg'),node('e',*b)))
   else:a.append(node('sSub' if k=='_' else 'sSup',node('e',a.pop()),node('sub' if k=='_' else 'sup',*b)))
  else:
   v=re.match(r'(?:sin|cos|max|tanh|atan2|arctan|sat|exp|[0-9]+(?:,[0-9]+)?|.)',s)[0]
   a.append(run(v));s=s[len(v):]
 return a,s
eqs=[
'#{dX}{dt}=u cos θ−v sin θ,    #{dY}{dt}=u sin θ+v cos θ',
'#{du}{dt}=#{F_{x}}{m}+wv,    #{dv}{dt}=#{F_{y}}{m}−wu',
'#{dθ}{dt}=w,    #{dw}{dt}=#{M_{z}}{J_{z}}',
'Q_{i}=#{mg}{4}−mH_{z}(#{a_{x}x_{i}}{L^{2}}+#{a_{y}y_{i}}{B^{2}})',
'l_{i}=u−wy_{i},    r_{i}=v+wx_{i}',
'p=l cos δ+r sin δ,    q=r cos δ−l sin δ',
'g_{s}=@{e^{2}+q^{2}},    S=#{g_{s}}{max(|U|, 2)}',
'μ_{0}=#{μ_{sx}μ_{sy}g_{s}}{@{(μ_{sx}q)^{2}+(μ_{sy}e)^{2}}}',
'μ=μ_{0}[1−exp(−S/S_{0})][1+exp(−S/S_{1})]',
'R_{1}=−#{μQe}{g_{s}},    R_{2}=−#{μQq}{g_{s}}',
'P=−#{fQp}{max(@{p^{2}+q^{2}}; 0,1)}',
'F_{возд}=−0,5ρc_{x}FV(u, v)',
'M_{i}=−0,375μ_{0}Q_{i}@{#{πl_{k}b_{k}}{4}} #{w}{|w|+V_{i}+ε}',
'J_{ki} #{dΩ_{i}}{dt}=M_{дi}−M_{сi},    i=1, 2, 3, 4',
'M_{дi}=sat[200(V_{з}−u)+51,65 tanh(V_{з}/0,1)+100e_{i}]',
'd=@{ΔX^{2}+ΔY^{2}},    α=atan2(ΔY, ΔX)−θ',
'δ=arctan[#{2L sin α}{max(d, 4)}]']
defs=['X и Y — координаты центра масс, θ — угол курса.',
'Fₓ и Fᵧ — проекции суммы сил контакта, качения и сопротивления воздуха.',
'Mz — суммарный момент сил, Jz — момент инерции корпуса.',
'Qᵢ — нагрузка на колесо, xᵢ и yᵢ — его координаты.',
'lᵢ и rᵢ — продольная и поперечная скорости центра колеса.',
'δ — угол поворота колеса, p и q — скорости в его осях.',
'gₛ — скорость скольжения, S — безразмерный коэффициент.',
'μ₀ — коэффициент полного скольжения в данном направлении.',
'S₀ и S₁ — параметры характеристики скольжения.',
'R₁ и R₂ — продольная и поперечная составляющие реакции.',
'f — коэффициент сопротивления качению, Q — нагрузка на колесо.',
'ρ — плотность воздуха, cₓ — коэффициент обтекаемости, F — лобовая площадь.',
'Vᵢ — модуль переносной скорости колеса. Коэффициент при Vᵢ равен 1 м⁻¹, ε = 0,01 с⁻¹.',
'Jₖᵢ — момент инерции колеса, Ωᵢ — его угловая скорость, Mдᵢ — движущий момент, Mсᵢ — момент нагрузки.',
'Vз — заданная скорость, u — продольная скорость корпуса.',
'd — расстояние до цели, α — угловая ошибка.',
'L — колёсная база, δ — расчётный угол поворота колёс.']
for j,i in enumerate([107,110,113,118,124,127,129,134,137,140,144,147,150,154,157,174,177]):
 p=ps[i];p.clear();pf=p.paragraph_format;pf.tab_stops.clear_all()
 pf.tab_stops.add_tab_stop(Mm(82.5),TA.CENTER);pf.tab_stops.add_tab_stop(Mm(164),TA.RIGHT)
 pf.line_spacing=1.;pf.space_before=Pt(4);pf.space_after=Pt(4);pf.keep_with_next=True
 p.add_run('\t');p._p.append(node('oMath',*parse(eqs[j]+',')[0]));r=p.add_run('\t('+str(j+1)+')');r.font.name='Times New Roman';r.font.size=Pt(14)
 q=ps[i+1];v=q.text
 if i in (110,150):v=v.split('. ',1)[1]
 if i==154:v=v.replace('Момент нагрузки Mсᵢ','Момент Mсᵢ')
 q.runs[0].text='где '+defs[j]+' '+v;q.paragraph_format.first_line_indent=Mm(0)
def clean(t):
 t=re.sub(r'(?<=\d) (?=(?:кг|рад|мс|мм|м|Н|с|%)(?![а-яА-Я]))','\xa0',t)
 t=re.sub(r'(?i)(рисунок|рисунке|таблица|таблице) (\d+(?:\.\d+)?)',r'\1'+'\xa0'+r'\2',t)
 return t.replace('17 658','17\xa0658')
for i,p in enumerate(ps):
 if 38<=i<70:
  ts=p.paragraph_format.tab_stops;ts.clear_all();ts.add_tab_stop(Mm(164),TA.RIGHT,TL.DOTS)
 if i<38:continue
 for r in p.runs:
  if not r.text or r.font.name=='Consolas':continue
  t=r.text
  if i>=286:t=re.sub(r'(?i)(рисун(?:ок|ке)) (1[1-6])',lambda m:m[1]+' Г.'+str(int(m[2])-10),t)
  if t.startswith('ПРИЛОЖЕНИЕ'):t=t.split('\t')[0].upper()+('\t'+t.split('\t')[1] if '\t' in t else '')
  if i>=70:t=clean(t).replace(' Г.','\xa0Г.') if i>=286 else clean(t)
  if t.startswith(('Рисунок','Таблица')):t=t.replace(' – ','\xa0–\xa0',1)
  if t!=r.text:r.text=t
for j,t in enumerate(d.tables):
 widths=[[82,82],[40,66,58],[67,40,57],[45,22,32,39,26],[28,25,25,37,49],[63,55,46]][j]
 t.autofit=False
 t._tbl.tblPr.find(qn('w:tblW')).set(qn('w:w'),str(Mm(164).twips))
 for c,w in zip(t.columns,widths):
  c.width=Mm(w)
  for cell in c.cells:
   cell.width=Mm(w)
   for p in cell.paragraphs:
    for r in p.runs:
     if clean(r.text)!=r.text:r.text=clean(r.text)
 if j:
  t.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:tblHeader'))
  blank=d.add_paragraph();blank.paragraph_format.line_spacing=1.;blank.paragraph_format.space_after=Pt(0);blank.add_run(' ').font.size=Pt(14);t._tbl.addnext(blank._p)
for i,n in zip([2,3,4,5,6,7,8,9,13],[1,2,3,4,5,6,8,7,9]):
 k=d.inline_shapes[i];d.part.related_parts[k._inline.graphic.graphicData.pic.blipFill.blip.embed]._blob=(out/f'plot{n}.png').read_bytes()
 k.height=int(k.width*5.1/8)
for i,v in {
241:'На рисунке 10 отмечены восемь целей. При входе в круг радиусом 1 м программа выбирает следующую цель. Время входа фиксируется с шагом 0,001 с, минимальная дальность в таблице 4 — с шагом 0,01 с.',
244:'Траектория дважды пересекает ось X после старта. Максимальный угол колёс равен 11,10° при допустимых 40°.',
246:'Снижение коэффициента с 0,9 до 0,6 с⁻¹ позволило раньше начать торможение и сократить промах с 1,16 до 0,457 м при допуске 1 м. К 42 с координаты центра масс составили X = 124,4005 м, Y = 4,2198 м.',
287:'На рисунке Г.1 показана схема из Simulink R2025b. Блок Guidance задаёт направление, State хранит состояние корпуса.',
290:'Блок Loads передаёт нагрузки четырём колёсам. Road суммирует силы и моменты, Body обновляет состояние. Record и ContactLog записывают результаты.',
291:'На рисунке Г.2 показан канал первого колеса. Остальные каналы учитывают положение колеса и тип оси.',
294:'Из Drive26 скорость вращения поступает в Contact. Блок Resolve вычисляет вклад колеса в движение корпуса.'
}.items():ps[i].runs[0].text=clean(v).replace(' Г.','\xa0Г.')
for i,w in [(9,115),(10,145),(11,86),(14,163)]:
 k=d.inline_shapes[i];k.height=int(k.height*Mm(w)/k.width);k.width=Mm(w)
d.sections[0].footer.paragraphs[0].paragraph_format.right_indent=Mm(15)
for i in [153,181,185,190]:
 for r in ps[i].runs:r.text=r.text.replace('приложении Г','приложении\xa0Г')
for x in ps[6]._p.iter():
 if x.get('cx')=='6264275':x.set('cx',str(Mm(164)))
for p in ps[260:266]:
 pf=p.paragraph_format;pf.left_indent=Mm(19);pf.first_line_indent=Mm(-6.5)
 pf.tab_stops.clear_all();pf.tab_stops.add_tab_stop(Mm(19))
 r=p.runs[0];r.text=r.text.replace('. ','.\t',1).replace('Адрес https','https')
d.save(out/'course.docx')
