"""replace re-rendered frame ranges (out/rg.txt: 'i first last' -> out/q<i>/) in the segments -> out/short3.mp4"""
import subprocess,shutil,os
shutil.rmtree('out/all',ignore_errors=True);os.makedirs('out/all')
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i out/l.txt -q:v 1 -qmin 1 -start_number 0 out/all/%05d.jpg'.split(),check=True)
for l in open('out/rg.txt'):
    if l.strip():
        i,a,b=map(int,l.split())
        for f in range(a,b):shutil.copy(f'out/q{i}/{f-a:05d}.jpg',f'out/all/{f:05d}.jpg')
subprocess.run('ffmpeg -v error -y -framerate 30 -i out/all/%05d.jpg -i out/mix.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -preset fast -crf 17 -c:a aac -b:a 256k -shortest -movflags +faststart out/short3.mp4'.split(),check=True)
