import sys;sys.argv=['x']
exec(open('moon.py').read().split("if __name__")[0])
N=int(round(TOT*FPS));s0=N//2;a,b=int(27.5*FPS),int(28.7*FPS)
c=cv2.VideoCapture('out/moon_1.mp4');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','medium','-crf','14','-vf','scale=out_color_matrix=bt709','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','out/moon_1b.mp4'],stdin=subprocess.PIPE);i=s0
while 1:
    ok,f=c.read()
    if not ok:break
    if a<=i<b:
        g=(np.clip(frame(i/FPS),0,1)*255+.5).astype(np.uint8)
        # same path as the first render: BT.601 numbers shown through a BT.709 tag
        r,q,v=[g[...,k].astype(np.float32) for k in(2,1,0)];Y=.299*r+.587*q+.114*v;U=(v-Y)/1.772;V=(r-Y)/1.402;g=np.clip(np.stack([Y+1.8556*U,Y-.18732*U-.46812*V,Y+1.5748*V],-1)+.5,0,255).astype(np.uint8)
        if i==a:print('colour check',np.abs(g.astype(int)-f).mean(),g.mean((0,1)),f.mean((0,1)))
        f=g
    p.stdin.write(f.tobytes());i+=1
p.stdin.close();p.wait();print(i,N)
