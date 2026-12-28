"""full.mp4 with re-rendered shots (out/p<shot>_<from>_<to>.mp4) cut in, frame exact -> out/egypt-final.mp4"""
import glob,os,re,subprocess
N=20806;P=sorted((*map(int,re.findall(r'_(\d+)_(\d+)',p)[0]),p) for p in glob.glob('out/p*_*.mp4'));cmd=['ffmpeg','-v','error','-y'];k=pos=0
def full(a,b):
    global k
    if b>a:cmd.extend(['-ss',f'{(a-.5)/30 if a else 0:.5f}','-t',f'{(b-a)/30:.5f}','-i','out/full.mp4']);k+=1
for a,b,p in P:full(pos,a);cmd+=['-i',p];k+=1;pos=b
full(pos,N);cmd+=['-i','out/full.mp4'];g=''.join(f'[{i}:v]' for i in range(k))+f'concat=n={k}:v=1:a=0[v]'
subprocess.check_call(cmd+['-filter_complex',g,'-map','[v]','-map',f'{k}:a','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','9M','-bufsize','18M','-r','30','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart','out/egypt-final.tmp.mp4'])
os.rename('out/egypt-final.tmp.mp4','out/egypt-final.mp4')
