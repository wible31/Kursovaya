from pathlib import Path
src=Path('V2/graphs.py').read_text().split('fig,ax=')[0]
def export(fig,j):
 for ax in fig.axes:
  for axis in (ax.xaxis,ax.yaxis):
   axis.set_major_formatter(lambda x,pos:('%g'%x).replace('.',',').replace('-','−'))
 fig.savefig('format19/plot%d.png'%j,dpi=210)
exec(src.replace("fig.savefig('plot%d.png'%j,dpi=210)","export(fig,j)"))
a=np.loadtxt('KR19/test5.csv',delimiter=',',skiprows=1).T
fig,(l,r)=plt.subplots(2,1,figsize=(8,5.1),layout='constrained')
for n in range(4):l.plot(a[0],a[13+4*n],label='Колесо %d'%(n+1))
l.set(xlabel='Время, с',ylabel='Скорость, рад/с');l.legend(fontsize=9,ncol=2)
r.plot(a[0],a[14],label='Двигатель');r.plot(a[0],a[15],'--',label='Нагрузка')
r.set(xlim=(1.98,2.45),xlabel='Время, с',ylabel='Момент, Н·м');r.legend(fontsize=10)
export(fig,9)
