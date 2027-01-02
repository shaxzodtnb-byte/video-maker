import numpy as np
def rho(r):
    x=r/6371
    for R,c in((1221.5,(13.0885,0,-8.8381)),(3480,(12.5815,-1.2638,-3.6426,-5.5281)),(5701,(7.9565,-6.4761,5.5283,-3.0807)),(5771,(5.3197,-1.4836)),(5971,(11.2494,-8.0298)),(6151,(7.1089,-3.8045)),(6346.6,(2.691,.6924)),(6356,(2.9,)),(6371.1,(2.6,))):
        if r<=R:return sum(a*x**i for i,a in enumerate(c))*1000
r=np.linspace(0,6371,20001);d=np.array([rho(q) for q in r]);R=r*1e3;M=np.cumsum(4*np.pi*R**2*d)*R[1];g=np.r_[0,6.674e-11*M[1:]/R[1:]**2];print('g',g[-1],'max',g.max(),r[g.argmax()])
x=6371e3;v=0;t=0;dt=.05;T=[]
while x>0:
    v+=np.interp(x,R,g)*dt;x-=v*dt;t+=dt;T.append((t,6371-x/1e3,v/1e3))
T=np.array(T);print('centre',t/60,v/1e3)
for z in(35,2891,5149.5,6370):k=np.searchsorted(T[:,1],z);print(z,T[k,0]/60,T[k,2])
np.save('fall.npy',T[::20])
