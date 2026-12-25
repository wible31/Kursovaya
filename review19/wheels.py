import matplotlib.pyplot as plt,numpy as np
from matplotlib.patches import FancyBboxPatch
from matplotlib.transforms import Affine2D
a=np.deg2rad(20);c,s=np.cos(a),np.sin(a)
p=4.55*c+.7*s;q=.7*c-4.55*s;e=p-4.68;g=np.hypot(e,q);print(p,q,e,g,g/4.68)
fig=plt.figure(figsize=(13,6.1));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,1300),ylim=(0,610));ax.axis('off')
n='#162f47';b='#155ec0';o='#bc4900';t='#00755e';gray='#587186'
def text(x,y,m,col=n,size=14):ax.text(x,y,m,color=col,ha='center',va='center',fontsize=size,weight='bold',zorder=10)
def arrow(A,B,col=b,lw=3):ax.annotate('',B,A,arrowprops=dict(arrowstyle='-|>',mutation_scale=17,color=col,lw=lw,shrinkA=0,shrinkB=0),zorder=5)
def line(A,B,col=gray):ax.plot(*zip(A,B),'--',color=col,lw=1.4)
def box(x,y,w,h,ang,col):
 ax.add_patch(FancyBboxPatch((-w/2,-h/2),w,h,boxstyle='round,pad=0,rounding_size=11',transform=Affine2D().rotate_deg(ang).translate(x,y)+ax.transData,fc=col,ec=n))
text(320,569,'Левый поворот • вид сверху',n,19)
text(320,522,'u = 5 м/с     v = 0     w = +0,5 рад/с',gray,14)
box(320,256,216,306,0,'#e5eff5')
for i,(x,y) in enumerate([(212,403),(428,403),(428,109),(212,109)],1):
 left=x<320;front=y>250
 box(x,y,40,78,20 if front else 0,n);text(x,y,str(i),'white')
 X=x+(-1 if front else 1)*12;Y=y+(4.55 if left else 5.45)*17
 arrow((x,y+14),(X,Y))
 text(110 if left else 530,y+55,'4,55 м/с' if left else '5,45 м/с',b,14)
arrow((320,255),(320,390),t);text(347,355,'u',t,17)
ax.scatter(320,255,s=85,c=n,zorder=6)
ang=np.deg2rad(np.arange(115,236));xx=320+70*np.cos(ang);yy=255+70*np.sin(ang);ax.plot(xx,yy,color=o,lw=2.5);arrow((xx[-9],yy[-9]),(xx[-1],yy[-1]),o,2);text(276,253,'w',o,16)
text(320,147,'ЗАД',gray,11);text(320,435,'ПЕРЕД',gray,11)
text(320,36,'Числа — скорость вдоль корпуса',b,14)
ax.plot([635,635],[30,580],color='#cbdae5')
text(959,569,'Колесо 1 • одна скорость, две оси',n,18)
text(960,522,'Колесо повёрнуто на 20° влево',gray,14)
A=np.array([1030,129]);P=A+p*76*np.array([-s,c]);V=A+76*np.array([-.7,4.55])
line(A,[1030,487]);line(A,[730,129]);text(1130,454,'Вперёд',gray,13);text(1130,430,'по корпусу',gray,13)
box(1030,129,58,136,20,'#dfe9f1')
arrow(A,P,t,3);arrow(P,V,o,3);arrow(A,V,b,3)
text(813,498,'q = −0,90 м/с',o);text(791,329,'p = 4,52 м/с',t)
text(1137,339,'Скорость',b);text(1137,313,'центра колеса',b)
th=np.linspace(0,a,30);ax.plot(1030-127*np.sin(th),129+127*np.cos(th),color=gray,lw=1.5)
text(928,235,'δ = 20°',gray,13)
text(805,94,'Влево по корпусу',gray,12)
text(959,36,'p — вдоль колеса, q — поперёк',n,14)
fig.savefig('review19/wheels19.png',dpi=155);fig.savefig('review19/wheels19s.png',dpi=78)

