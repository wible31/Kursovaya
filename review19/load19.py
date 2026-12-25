import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle
fig=plt.figure(figsize=(13,5.6),facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,1300),ylim=(0,560));ax.axis('off')
navy='#183249';muted='#526b7a';dark='#006857';hot='#bd420d';cold='#1966b1'
def t(x,y,s,c=navy,n=14,b=False):
 ax.text(x,y,s,ha='center',va='center',fontsize=n,color=c,weight='bold' if b else 'normal')
def box(x,y,w,h,r,fill,edge):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={r}',fc=fill,ec=edge,lw=1.6))
def arrow(x,y,X,Y):
 ax.annotate('',(X,Y),(x,y),arrowprops=dict(arrowstyle='-|>',mutation_scale=21,color=dark,lw=3))
t(650,526,'Нагрузка на колёса при разгоне и повороте',navy,23,True)
t(650,484,'Вид сверху   •   Перед тележки вверху   •   Числа рядом с колёсами — силы в ньютонах',muted,14)
for i,(title,sub,a,b) in enumerate([('Покой','Ускорения равны нулю',0,0),('Разгон','Вперёд, 2 м/с²',2,0),('Левый поворот','Влево, 2 м/с²',0,2)]):
 x=220+430*i
 box(x,267,410,365,19,'#f8fafc','#dae4ea')
 t(x,414,title,navy,18,True);t(x,380,sub,muted,13)
 box(x,241,140,196,22,'#e1eaf0','#89a3b6')
 t(x,319,'ПЕРЕД',muted,10,True)
 ax.plot([x-70,x+70],[241,241],ls='--',color='#90aabb')
 ax.plot([x,x],[164,307],ls='--',color='#90aabb')
 if i==1:arrow(x,253,x,304)
 if i==2:arrow(x-11,241,x-130,241)
 ax.add_patch(Circle((x,241),8,color=navy))
 for k,(u,v) in enumerate([(-1,1),(1,1),(1,-1),(-1,-1)],1):
  delta=-1800*.65*(a*v/5.6-b*u/3.6)
  col=navy if not delta else hot if delta>0 else cold
  y=241+v*74
  box(x+u*70,y,37,62,9,col,col)
  t(x+u*70,y,str(k),'white',14,True)
  t(x+u*144,y,('%.2f'%(4414.5+delta)).replace('.',','),col,13,True)
 t(x,112,['На всех колёсах поровну','Задние колёса нагружены сильнее','Правые колёса нагружены сильнее'][i],navy,12,True)
t(200,40,'●  Проекция центра масс',navy,13,True);t(530,40,'↑  Ускорение',dark,13,True);t(800,40,'■  Нагрузка меньше',cold,13,True);t(1110,40,'■  Нагрузка больше',hot,13,True)
fig.savefig('review19/load19.png',dpi=145)
fig.savefig('review19/loadview.png',dpi=85)
