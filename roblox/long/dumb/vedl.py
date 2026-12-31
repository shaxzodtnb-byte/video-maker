"""python3 dumb/vedl.py -> dumb/out/edl{1,2,3}.json: cuts [start,end,frames] of the Shorts, cut on script lines"""
import json
T=json.load(open('dumb/tm.json'));L=T['lines'];I={l['id']:i for i,l in enumerate(L)}
S={1:'open0 open1 open3 test7 test11 test12 test13 test14 test16 test17 test18 night0 night1 night4',
   2:'town3 town7 town8 town9 town10 town11 night8 night12 night16 night17 night18 night21 night22 night23',
   3:'factory16 factory17 factory19 factory23 seven0 seven1 seven2 seven3 seven4 seven5 seven6 seven7 seven8 seven9',
   4:'plan1 plan3 plan4 plan5 plan6 plan7 plan8 plan9 plan10 plan11 factory0 factory1 factory2 factory3',
   5:'town12 town13 town14 town15 town16 factory10 factory11 factory12 seven11 seven12 seven13 seven14 seven15 seven16 seven17',
   6:'town20 town21 town22 town23 night18 night19 night20 factory6 factory7 factory8 factory9 seven9 end2'}
P={'open5':.5,'seven3':.95,'seven5':.9,'test17':.9,'night18':.6,'night4':1.0,'night23':1.0,'seven9':.5,'night22':.7,'factory3':.9,'seven17':.8,'seven16':.5,'end2':.8,'factory2':.6,'factory9':.6,'plan7':.6}
for n,s in S.items():
    c=[];q=0
    for k in s.split():
        i=I[k];l=L[i];a=0 if i==0 else l['a']-.07;e=min(L[i+1]['a']-.07,l['b']+P.get(k,.34));m=round((e-a)*30);c.append([round(a+.001,4),k,m]);q+=m
    last=c[-1];json.dump(dict(cuts=c,cta=round(last[0]+last[2]/30-2.0,3)),open(f'dumb/out/edl{n}.json','w'));print(n,q/30)
