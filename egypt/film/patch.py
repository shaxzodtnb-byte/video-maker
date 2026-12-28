"""Re-render only the shots that differ from film_v1 -> out/p<k>.mp4 + out/p.json"""
import sys,json,subprocess,re
import film as F,cine as C,eng as E
E.load_geo();S=sorted(F.SHOTS,key=lambda q:q[0]);want=set(json.loads(sys.argv[1]));n,m=int(sys.argv[2]),int(sys.argv[3]);k=0
for i,q in enumerate(S):
    if i not in want:continue
    k+=1
    if k%m!=n:continue
    a=round(q[0]*30);b=round((S[i+1][0]+.24)*30)
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-threads','1','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709',f'out/p{i:03d}_{a}_{b}.mp4'],stdin=subprocess.PIPE)
    for f in range(a,b):p.stdin.write(C.frame(f/30).tobytes())
    p.stdin.close();p.wait()
