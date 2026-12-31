import sys;out=sys.argv.pop();ts=[float(x) for x in sys.argv.pop().split(',')];sys.argv.append('none')
import base,cv2,numpy as np
base.main=lambda g:None
exec(open('code/shorts.py').read())
E.load_geo();SHOTS.sort(key=lambda q:q[0]);cv2.imwrite(out,np.hstack([cv2.resize(frame(t),(360,640),interpolation=cv2.INTER_AREA) for t in ts])[...,::-1])
