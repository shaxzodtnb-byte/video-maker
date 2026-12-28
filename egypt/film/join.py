"""full.mp4 + re-rendered shots (out/p<shot>_<from>_<to>.mp4) -> out/egypt-final.mp4"""
import glob,re,subprocess
P=sorted(glob.glob('out/p*_*.mp4'));cmd=['ffmpeg','-v','error','-y','-i','out/full.mp4'];g='';last='0:v'
for i,p in enumerate(P,1):
    a,b=map(int,re.findall(r'_(\d+)_(\d+)',p)[0]);cmd+=['-i',p]
    g+=f"[{i}:v]setpts=PTS-STARTPTS+{a}/30/TB[q{i}];[{last}][q{i}]overlay=eof_action=pass:enable='between(n,{a},{b-1})'[v{i}];";last=f'v{i}'
subprocess.check_call(cmd+['-filter_complex',g.rstrip(';'),'-map',f'[{last}]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','21','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','copy','-movflags','+faststart','out/egypt-final.tmp.mp4'])
import os;os.rename('out/egypt-final.tmp.mp4','out/egypt-final.mp4')
