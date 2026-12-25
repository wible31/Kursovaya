import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.transforms import Affine2D
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(14,8),facecolor='white')
ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,1400),ylim=(0,800));ax.axis('off')
navy='#142F46';gray='#536d80';teal='#007765';blue='#195BC0';orange='#BB5004';purp='#8038B3'
def txt(x,y,s,c=navy,n=15,b=False,**kw):ax.text(x,y,s,color=c,fontsize=n,weight='bold' if b else 'normal',va='center',zorder=10,**kw)
def line(a,b,c=gray,w=1.4,d='-',z=1):ax.plot(*zip(a,b),color=c,lw=w,ls=d,zorder=z)
def arr(a,b,c,w=2.6):ax.annotate('',b,a,arrowprops=dict(arrowstyle='-|>',mutation_scale=19,color=c,lw=w,shrinkA=0,shrinkB=0),zorder=7)
def arc(o,r,a,b,c):
 t=np.deg2rad(np.linspace(a,b,90));p=np.array(o)+r*np.c_[np.cos(t),np.sin(t)]
 ax.plot(*p.T,color=c,lw=2.5,zorder=6);arr(p[-6],p[-1],c,2)
txt(55,750,'Как движется тележка',navy,27,True)
txt(57,704,'Вид сверху   /   Показаны положительные направления скоростей',gray,14)
o=np.array([431,343]);a=np.deg2rad(32);e=np.array([np.cos(a),np.sin(a)]);f=np.array([-np.sin(a),np.cos(a)])
def pos(x,y):return o+x*e+y*f
arr((92,100),(832,100),navy,2);arr((92,100),(92,659),navy,2)
txt(62,78,'O');txt(837,78,'X',navy,19,True);txt(58,657,'Y',navy,19,True)
line((92,343),o,gray,1.3,'--');line((431,100),o,gray,1.3,'--')
txt(54,343,'Y',navy,18,True);txt(423,75,'X',navy,18,True)
for x,y in [(92,343),(431,100)]:ax.scatter(x,y,s=47,c=navy,zorder=5)
def box(x,y,w,h,fc,ec,r=8,z=2):
 ax.add_patch(FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle=f'round,pad=0,rounding_size={r}',fc=fc,ec=ec,lw=1.6,transform=Affine2D().rotate(a).translate(*o)+ax.transData,zorder=z))
box(0,0,310,174,'#EFF5F9','#7593AA',22)
box(126,0,32,137,'#D6E4ED','#9AB2C3',9)
for i,(x,y) in enumerate([(126,81),(126,-81),(-126,-81),(-126,81)],1):
 box(x,y,64,29,navy,navy,7,4);txt(*pos(x,y),str(i),'white',11,True,ha='center')
txt(*pos(93,39),'ПЕРЕД',gray,10,True,rotation=32,ha='center')
line(o,(817,343),gray,1.6,'--',5)
txt(699,322,'параллельно X',gray,11)
arr(o,pos(366,0),teal,3.8);arr(o,pos(0,284),blue,3.8)
txt(720,573,'u',teal,24,True);txt(241,599,'v',blue,24,True)
arc(o,217,0,32,orange);txt(662,407,'θ',orange,23,True)
arc(o,218,155,224,purp);txt(169,269,'w',purp,24,True)
ax.scatter(*o,s=130,c=navy,edgecolors='white',linewidth=2,zorder=9)
line(o,(529,178),gray,1.1,'-',5);txt(537,174,'Центр масс (X, Y)',navy,14,True)
line((878,132),(878,682),'#d7e2ea')
for y,k,h,s,c in [(652,'X, Y','Положение, м','Координаты центра масс на площадке.',navy),(547,'θ','Курс, ° или рад','Угол от оси X до направления вперёд.',orange),(442,'u','Продольная скорость, м/с','Вдоль корпуса, к передним колёсам.',teal),(337,'v','Поперечная скорость, м/с','Поперёк корпуса, к левым колёсам.',blue),(232,'w','Угловая скорость, рад/с','Показывает, как быстро меняется курс.',purp)]:
 txt(911,y,k,c,18,True);txt(990,y,h,navy,14,True);txt(912,y-36,s,gray,13)
txt(913,130,'w = dθ/dt',purp,18,True)
txt(913,94,'При w > 0 корпус поворачивается против',gray,12)
txt(913,70,'часовой стрелки.',gray,12)
txt(56,28,'Вариант 19    /    Кинематика корпуса    /    Формула (1)',gray,11)
for ext in ['png','pdf']:fig.savefig('Тележка — координаты и скорости.'+ext,dpi=150)
fig.savefig('review19/scheme.png',dpi=82)

