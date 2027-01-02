"""splits the shots of RENDER over 18 jobs by frames; no argument: job list, else the "shot f0 f1 total" lines of that job"""
import sys,os,json
L=[l.split() for l in open(os.path.dirname(os.path.abspath(__file__))+'/RENDER').read().split('\n')[1:] if l.strip()];T=[(l[0],int(l[1])) for l in L];N=sum(n for _,n in T);J=18
if len(sys.argv)<2:print(json.dumps(list(range(min(J,N)))))
else:
    k=int(sys.argv[1]);a,b=N*k//J,N*(k+1)//J;o=0
    for s,n in T:
        x,y=max(a,o),min(b,o+n)
        if x<y:print(s,x-o,y-o,n)
        o+=n
