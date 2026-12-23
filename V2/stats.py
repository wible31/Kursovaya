import numpy as np
from KR19.check import P
for j in range(1,9):
 a=np.loadtxt('KR19/test%d.csv'%j,delimiter=',',skiprows=1)
 print(j,'end',a[-1,:13].round(5),'extremes',a[:,[2,6,7,10,11]].min(0).round(4),a[:,[2,6,7,10,11]].max(0).round(4),'stop',a[(a[:,0]>2)&(a[:,9]<.05),0][:1])
 print('t2,4,6',a[[200,400,600]][:,[1,2,3,9]].round(4))
 if j==7: print('min', [round(float(min(np.hypot(a[:,1]-x,a[:,2]-y))),4) for x,y in P],np.linalg.norm(a[-1,1:3]-P[-1]))
 if j==5: print('omega',a[-1,13::4],a[-1,14::4],a[-1,15::4])
