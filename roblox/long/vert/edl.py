import json
L={l['id']:l for l in json.load(open('timing.json'))['lines']};a=lambda i:L[i]['a']
E={1:[(a('j9'),a('j10')-.12),(a('g1'),a('g10')+3.25)],2:[(a('l1'),a('z1')-.02)],3:[(0,a('c4')-.05),(a('n3'),a('n4')),(a('f9'),a('h2')-.05),(a('h6'),384.0)]}
for n,c in E.items():
    c=[[round(x,3),round(y,3),round(round((y-x)*30)/30,4)] for x,y in c];json.dump(dict(cuts=c,cta={1:a('g10')+1.2,2:a('l11')+.9,3:381.65}[n]),open(f'vert/edl{n}.json','w'));print(n,c,sum(x[2] for x in c),round(sum(x[2] for x in c)*30))
json.dump([dict(id='n3',text='Hours earlier, I met Seven. He had one job, one smile, and exactly one sentence.')],open('vert/lines.json','w'))
