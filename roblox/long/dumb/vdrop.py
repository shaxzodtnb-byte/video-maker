"""python3 dumb/vdrop.py n id_j... | cta : delete rendered frames of those shots so vrender.sh draws them again"""
import json,sys,os,subprocess
n=sys.argv[1];e=json.load(open(f'dumb/out/edl{n}.json'));M={}
T=json.load(open('dumb/out/mids.json'));q=0;k=0
for x,i,m in e['cuts']:
    for f in range(m):
        t=x+f/30;hit=('cta' in sys.argv and t>=e['cta']-.001) or any(a-.05<=t<=b+.05 for s,a,b in T if s in sys.argv)
        p=f'dumb/out/vf{n}/{q:05d}.jpg'
        if hit and os.path.exists(p):os.remove(p);k+=1
        q+=1
print('dropped',k)
