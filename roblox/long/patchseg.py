"""python3 patchseg.py k n : for segments k, k+n, ..: put the re-rendered frames of patches.txt in and encode -> out/ps/segNN.mp4 (replaces the overlay chain of join.sh, which silently skipped most ranges)"""
import subprocess,sys,os,glob
k,n=map(int,sys.argv[1:]);W,H,N=1920,1080,11990;SZ=W*H*3//2;os.makedirs('out/ps',exist_ok=True)
P={}
for l in open('patches.txt'):
    d,a=l.split()
    for f in range(len(glob.glob(f'out/{d}/*.jpg'))):P[int(a)+f]=(d,f)
def load(d,f,cnt):
    r=subprocess.run(['ffmpeg','-v','error','-start_number',str(f),'-i',f'out/{d}/%05d.jpg','-frames:v',str(cnt),'-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p','-f','rawvideo','-'],stdout=subprocess.PIPE).stdout;return[r[i*SZ:(i+1)*SZ] for i in range(cnt)]
for s in range(k,18,n):
    A,B=N*s//18,N*(s+1)//18
    D=subprocess.Popen(['ffmpeg','-v','error','-i',f'out/segs/seg{s:02d}.mp4','-f','rawvideo','-pix_fmt','yuv420p','-'],stdout=subprocess.PIPE)
    E=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt yuv420p -s {W}x{H} -r 30 -i - -threads 2 -c:v libx264 -preset faster -crf 19 -colorspace bt709 -color_primaries bt709 -color_trc bt709 out/ps/seg{s:02d}.mp4'.split(),stdin=subprocess.PIPE)
    c={};f=A;hit=0
    while True:
        b=D.stdout.read(SZ)
        if len(b)<SZ:break
        if f in P:
            if f not in c:
                d,q=P[f];m=1
                while m<40 and P.get(f+m)==(d,q+m):m+=1
                c={f+i:x for i,x in enumerate(load(d,q,m))}
            b=c.pop(f);hit+=1
        E.stdin.write(b);f+=1
    E.stdin.close();E.wait();print(s,f-A,B-A,'patched',hit,flush=True)
