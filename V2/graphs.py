import matplotlib.pyplot as plt,numpy as np
from matplotlib.patches import FancyBboxPatch,Polygon
from KR19.check import P
plt.rcParams.update({'font.size':12,'axes.spines.top':False,'axes.spines.right':False,'axes.grid':True,'grid.alpha':.25,'lines.linewidth':2.2,'lines.color':'#114573'})
for j in range(1,9):
 a=np.loadtxt('KR19/test%d.csv'%j,delimiter=',',skiprows=1).T
 fig,(l,r)=plt.subplots(2,1,figsize=(8,5.1),layout='constrained')
 if j<4:
  l.plot(a[0],a[9],label='Скорость');l.plot(a[0],a[8],'--',label='Задание');l.legend(loc='best',ncol=2,fontsize=10);l.set(xlabel='Время, с',ylabel='Скорость, м/с')
  r.plot(a[0],a[1],color='#a54a21');r.set(xlabel='Время, с',ylabel='Путь, м')
 else:
  l.plot(a[1],a[2]);l.set(xlabel='X, м',ylabel='Y, м')
  if j==7:l.scatter(*zip(*P),s=40,facecolors='none',edgecolors='r')
  r.plot(a[0],a[3 if j in [4,5] else 7],color='#a54a21');r.set(xlabel='Время, с',ylabel='Курс, °' if j in [4,5] else 'Угол колёс, °')
 fig.savefig('plot%d.png'%j,dpi=210)
fig,ax=plt.subplots(figsize=(8,6));ax.set(xlim=(0,10),ylim=(0,10));ax.axis('off')
def box(x,y,t,k=0):
 ax.add_patch(Polygon([(x-2,y),(x,y+.83),(x+2,y),(x,y-.83)],fc='#fdebd2',ec='#904900') if k==1 else FancyBboxPatch((x-1.85,y-.47),3.7,.94,boxstyle='round,pad=0.03,rounding_size='+str(.46 if k==2 else .02),fc='#edf5fa',ec='#194661'))
 ax.text(x,y,t,ha='center',va='center',fontsize=11)
def line(*pts):
 ax.plot(*zip(*pts),color='#23455e',lw=1.3);ax.annotate('',xy=pts[-1],xytext=pts[-2],arrowprops=dict(arrowstyle='->',color='#23455e',shrinkB=0))
box(5,9.4,'Начало, ввод параметров',2);box(5,7.7,'Ручной режим?',1);line((5,8.9),(5,8.53))
for x,t,s,u in [(2.1,'Считать клавиши','Да',3),(7.9,'Закон времени или\nнаведение на цель','Нет',7)]:
 box(x,6,t);line((u,7.7),(x,7.7),(x,6.5));ax.text(x,7.9,s);line((x,5.5),(x,4.5),(3.12 if x<5 else 6.88,4.5))
box(5,4.5,'Ограничить угол,\nрассчитать силы и шаг');box(5,2.7,'Время истекло?',1);line((5,4),(5,3.53));line((3,2.7),(.7,2.7),(.7,6.95),(4,6.95),(4,7.285));ax.text(1,2.9,'Нет');box(5,.9,'Запись результата, конец',2);line((5,1.87),(5,1.4));ax.text(5.2,1.6,'Да')
fig.savefig('flow.png',bbox_inches='tight',dpi=215)
from PIL import Image
Image.open('1.png').crop((110,50,590,466)).save('cart.png')
