"""overlay re-rendered frame ranges (out/rg.txt: 'i first last' -> out/q<i>/) on the segments -> out/short3.mp4"""
import subprocess
R=[tuple(map(int,l.split())) for l in open('out/rg.txt') if l.strip()]
c='ffmpeg -v error -y -f concat -safe 0 -i out/l.txt'.split();f='';p='0:v'
for i,a,b in R:c+=['-framerate','30','-start_number','0','-i',f'out/q{i}/%05d.jpg']
for n,(i,a,b) in enumerate(R,1):
    f+=f"[{n}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setpts=PTS+{a}/30/TB[p{n}];[{p}][p{n}]overlay=eof_action=pass:enable='between(n,{a},{b-1})'[o{n}];";p=f'o{n}'
c+=['-i','out/mix.wav','-filter_complex',f.rstrip(';'),'-map',f'[{p}]','-map',f'{len(R)+1}:a']+'-c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest -movflags +faststart out/short3.mp4'.split()
subprocess.run(c,check=True)
