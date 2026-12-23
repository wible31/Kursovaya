import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig,ax=plt.subplots(figsize=(9,3.8))
ax.set(xlim=(0,10),ylim=(0,4));ax.axis('off')
for x,y,t,v in [(3.5,2.95,'Dynamics','cart_step'),(3.5,.85,'Memory','z⁻¹'),(8.35,2.65,'Record','history19')]:
 ax.add_patch(Rectangle((x-1.35,y-.56),2.7,1.12,fc='#eff5fa',ec='#173956',lw=1.6))
 ax.text(x,y+.18,t,ha='center',va='center',size=14,weight='bold',color='#173956')
 ax.text(x,y-.23,v,ha='center',va='center',size=13)
def arrow(*p):
 ax.plot(*zip(*p),lw=1.55,color='#173956')
 ax.annotate('',xy=p[-1],xytext=p[-2],arrowprops=dict(arrowstyle='-|>',mutation_scale=16,color='#173956',shrinkB=0))
arrow((4.85,3.25),(6,3.25),(6,.85),(4.85,.85))
arrow((2.15,.85),(.6,.85),(.6,2.95),(2.15,2.95))
arrow((4.85,2.65),(7,2.65))
ax.plot(6,2.65,marker='o',ms=7,color='white',zorder=4)
ax.plot([5.75,6.25],[2.65,2.65],lw=1.55,color='#173956',zorder=5)
ax.text(.78,1.9,'z(k)',size=13);ax.text(6.14,1.45,'z(k + 1)',size=13)
ax.text(7.05,1.9,'16 полей записи',fontsize=12)
fig.savefig('structure.png',dpi=180,bbox_inches='tight',pad_inches=.05)
