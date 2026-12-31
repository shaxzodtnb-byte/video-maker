import numpy as np,cv2
z=np.load('pics/rosbw.npz');a=z['im'].astype(np.float32);h,w=a.shape[:2];g=cv2.GaussianBlur(a.max(2),(0,0),9);m=((g<200)*255).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(m);k=1+np.argmax(st[1:,4]);s=((l==k)*255).astype(np.uint8);c,_=cv2.findContours(s,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);s[:]=0;cv2.drawContours(s,c,-1,255,-1);s=cv2.erode(s,np.ones((15,15)));s=cv2.GaussianBlur(s,(0,0),2)[...,None]/255.
o=np.clip(a*s*1.15+np.array([34,46,72])*(1-s),0,255).astype(np.uint8);np.savez('pics/rosbw.npz',im=o,d=z['d'])
