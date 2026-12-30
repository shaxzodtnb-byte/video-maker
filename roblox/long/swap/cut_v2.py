# tighter long: 14 s teaser, then the six parts without their repeated recaps
import json,subprocess as sp
TM={e:json.load(open(f'swap/ep{e}.json')) for e in range(1,7)}
at=lambda e,i:TM[e]['lines'][i]['a']-.08
seg=[(4,at(4,16),TM[4]['total']),(1,0,TM[1]['total'])]+[(e,at(e,i),TM[e]['total']) for e,i in((2,5),(3,7),(4,6),(5,3),(6,2))]
args=[];f=[];t=0
for n,(e,a,b) in enumerate(seg):
    d=b-a;args+=['-ss',f'{a:.3f}','-t',f'{d:.3f}','-i',f'swap/out/wide{e}.mp4']
    f.append(f'[{n}:v]setpts=PTS-STARTPTS[v{n}];[{n}:a]asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={d-.12:.3f}:d=0.12[a{n}]')
    print('seg',n,'ep',e,'starts %d:%02d'%(t//60,t%60));t+=d
f.append(''.join(f'[v{n}][a{n}]' for n in range(len(seg)))+f'concat=n={len(seg)}:v=1:a=1[v][a]')
print('total %d:%02d'%(t//60,t%60))
sp.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',';'.join(f),'-map','[v]','-map','[a]','-c:v','libx264','-preset','faster','-crf','19','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','swap/out/long2.mp4'],check=True)
