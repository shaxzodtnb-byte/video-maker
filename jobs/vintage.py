"""Competitor-style batch (Dec 19): vintage parchment relief map with little figures and props walking on it.
3 Shorts (mapshort/<n>.json) + 1 Long (longvid/<n>.json), chibi diorama art (sdgen/<n>-art.json), cover specs.
Facts checked Dec 18 2026 (Wikipedia / History.com / Swiss FDFA / Canon van Nederland)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, 'jobs'); from nums import NUMS
PV = '3D render of cute chibi toy figurines with big heads, miniature diorama, soft warm light, highly detailed, vertical: '
PW = '3D render of cute chibi toy figurines with big heads, miniature diorama, soft warm light, highly detailed, wide shot: '
def A(i, **k): return dict(img=f'{i:02d}.jpg', **k)
def act(who, at, **k): return dict(who=who, at=at, **k)
def em(code, at, **k): return dict(emoji=code, at=at, **k)
EXTRA = {'eighteen twelve': '1812', 'eighteen fifteen': '1815', 'eighteen forty-seven': '1847', 'fifteen oh six': '1506', 'nineteen fifty-three': '1953',
         'one thousand eight hundred and thirty-six': '1,836', 'two hundred and ten metres': '210 m', 'ten thousand years': '10,000 years',
         'four twenty-one': '421', 'ten eighty-two': '1082', 'twelve oh four': '1204', 'twelve seventy-one': '1271', 'thirteen forty-eight': '1348',
         'fourteen twenty-three': '1423', 'fourteen ninety-eight': '1498', 'seventeen ninety-seven': '1797', 'fifteen seventy-four': '1574',
         'one hundred and eighteen': '118', 'eleven hundred years': '1,100 years', 'June twenty-fourth': 'June 24', 'September seventh': 'September 7',
         'half a million': 'half a million', 'forty days': '40 days', 'sixteen thousand': '16,000', 'seven metres': '7 m', 'a quarter': 'a quarter'}
S = {}
PARIS, NEMAN, SMOL, BORO, MOSC, BERE = [2.35, 48.85], [23.9, 54.9], [32.05, 54.78], [35.82, 55.52], [37.62, 55.75], [28.4, 54.3]
# 1 ---------------------------------------------------------------- 1812
S['napoleon-1812'] = dict(category='history', title='HOW RUSSIA DESTROYED NAPOLEON\'S ARMY', mood='tick', beats=[
  dict(id='hook', say='In eighteen twelve, Napoleon marched the biggest army Europe had ever seen into Russia. Six months later, almost all of it was gone.',
       cam=[16, 52, 3300], card='1812', label=[['French Empire', 3, 47.2], ['Russian Empire', 33, 57.5]],
       actors=[act('napoleon', PARIS, size=190, pose='point', say='1f1f7-1f1fa'), act('fr_soldier', [9, 51], n=6, cols=3, gap=58, size=120)]),
  dict(id='cross', say='On June twenty-fourth he crossed the Neman River with around half a million men, from France and almost every corner of his empire.',
       cam=[24.5, 54.6, 1300], label=[['Neman', 22.6, 55.6]], arrows=[dict(**{'from': [20.5, 54.6], 'to': [27, 55.0]}, bend=-.2)],
       actors=[act('fr_soldier', [21, 54.4], path=[[25.5, 54.8]], n=12, cols=4, size=105, walk=4), act('napoleon', [21.6, 53.6], path=[[25.8, 54.0]], size=150, walk=4)]),
  dict(id='pull', say='The Russian army did not stand and fight. It kept pulling back, deeper and deeper, and food and farms were burned on the way.',
       cam=[30, 55, 1500], arrows=[dict(**{'from': [27.2, 55.4], 'to': [33.5, 55.4]}, bend=.15, col='#C0392B')],
       actors=[act('ru_soldier', [27, 55.2], path=[[33.2, 55.3]], n=6, cols=3, size=110, walk=4.5),
               em('1f525', [28.3, 54.4], size=90, t0=1.2), em('1f525', [30.2, 54.6], size=90, t0=1.8), em('1f525', [31.8, 54.4], size=90, t0=2.4)]),
  dict(id='march', say='The French marched through heat, dust and hunger. Many soldiers and horses died long before any big battle.', art=A(1, fx='dust', move='in')),
  dict(id='boro', say='At last, near Moscow, the two armies met at Borodino on September seventh. It was one of the bloodiest days of the century.',
       cam=[35.6, 55.5, 620], card='SEPT 7', label=[['Borodino', 35.82, 55.2]],
       actors=[act('fr_soldier', [34.9, 55.5], n=6, cols=3, size=110), act('ru_soldier', [36.4, 55.55], n=6, cols=3, size=110, flip=True),
               em('2694', [35.65, 55.75], size=120, t0=.8), em('1f4a5', [35.5, 55.3], size=100, t0=1.4), em('1f4a5', [35.9, 55.9], size=90, t0=2.0)]),
  dict(id='moscow', say='A week later Napoleon entered Moscow. He waited for the Tsar to ask for peace. Instead, the city burned, and nobody came to talk.',
       cam=[37.4, 55.7, 600], ring=[MOSC], label=[['Moscow', 37.62, 55.4]],
       actors=[act('napoleon', [36.9, 55.6], size=170, think='1f54a', mouth='o'),
               em('1f525', [37.75, 55.9], size=110, t0=1.5), em('1f525', [37.95, 55.7], size=95, t0=2.0), em('1f525', [37.6, 55.55], size=105, t0=2.5)]),
  dict(id='winter', say='In October he gave up and turned back. Then the Russian winter arrived.', mapfx='snow', cam=[31, 55, 1500], card='OCTOBER',
       actors=[act('fr_soldier', [36.5, 55.6], path=[[30, 54.8]], n=8, cols=4, size=100, walk=6, mouth='sad', pose='sad'),
               act('napoleon', [37.2, 55.0], path=[[31, 54.2]], size=140, walk=6, mouth='sad')]),
  dict(id='bere', say='Frozen, starving and attacked from every side, the army crossed the icy Berezina River in late November.', art=A(2, fx='snow', move='left')),
  dict(id='end1', say='Of the huge army that entered Russia, only tens of thousands came back. Napoleon never recovered, and two years later he lost his throne.',
       cam=[20, 53, 2600], mapfx='snow', arrows=[dict(**{'from': [36, 55.8], 'to': [22, 54.6]}, bend=.12, col='#C0392B')],
       actors=[act('fr_soldier', [23.5, 54.8], path=[[20, 54.4]], n=3, cols=3, size=100, walk=5, mouth='sad', pose='sad')]),
  dict(id='end', say='Could anyone have won this war? Tell me in the comments.', cam=[22, 52, 3600], label=[['French Empire', 3, 47.2], ['Russian Empire', 33, 57.5]],
       actors=[act('napoleon', [9, 50], size=170, mouth='sad', think='2744')])],
  art=['French soldiers in blue coats and tall black hats marching on a dusty summer road through endless fields, tired horses, hot sun',
       'French soldiers in blue coats crossing a wooden bridge over an icy river in a snowstorm, broken ice, grey sky'],
  cover=dict(kind='art', img='02.jpg', top='HALF A MILLION MEN', big='GONE', big_col='#FF3B30', emoji='2744'))
# 2 ---------------------------------------------------------------- Netherlands
NL = [5.3, 52.2, 520]
S['netherlands-below-sea'] = dict(category='history', title='WHY THE NETHERLANDS DOESN\'T SINK', mood='curious', beats=[
  dict(id='hook', say='About a quarter of the Netherlands lies below sea level. The lowest point is almost seven metres under the sea. So why is it still dry?',
       cam=NL, hi={'NLD': 'blue'}, card='-7 M', label=[['North Sea', 3.3, 53.7]],
       actors=[act('farmer', [5.75, 52.55], size=150, think='1f30a', mouth='o'), em('1f30a', [3.6, 52.4], size=75, t0=.6), em('1f30a', [4.0, 53.2], size=70, t0=1.0)]),
  dict(id='dikes', say='For a thousand years, the Dutch have fought the water with dikes, long walls of earth that hold back the sea and the rivers.',
       cam=NL, hi={'NLD': 'blue'}, arrows=[dict(**{'from': [3.2, 52.9], 'to': [4.4, 52.5]}, bend=.2, col='#2A9D8F')],
       actors=[act('farmer', [4.75, 52.75], n=5, cols=5, gap=60, size=115, pose='cheer'), em('1f30a', [3.5, 52.6], path=[[4.2, 52.6]], size=75, walk=2.5)]),
  dict(id='mills', say='Then came windmills. Thousands of them pumped water out of lakes and marshes and turned them into new farmland, called polders.', art=A(1, fx='dust', move='in')),
  dict(id='storm', say='But the sea struck back. On the night of January thirty-first, nineteen fifty-three, a huge storm broke the dikes in the southwest.',
       cam=[4.2, 51.7, 520], card='1953', hi={'NLD': 'blue'}, label=[['Zeeland', 3.85, 51.4, 'w']],
       actors=[em('1f30a', [2.9, 51.6], path=[[3.9, 51.55]], size=85, walk=2), em('1f30a', [3.0, 51.95], path=[[4.1, 51.85]], size=75, walk=2.4, t0=.5),
               em('1f32a', [3.1, 52.25], size=120, t0=.3)]),
  dict(id='dead', say='One thousand eight hundred and thirty-six people died in the Netherlands. Whole villages disappeared under the water.', art=A(2, fx='none', move='out')),
  dict(id='delta', say='The country promised, never again. It built the Delta Works, giant dams and storm barriers that took more than forty years.',
       cam=[4.2, 51.75, 520], hi={'NLD': 'blue'}, label=[['Delta Works', 3.75, 51.35, 'w']],
       actors=[act('engineer', [4.25, 51.75], n=5, cols=5, gap=62, size=115, pose='hold', hold='1f3d7'), em('1f6a7', [3.75, 51.7], size=90, t0=1.0)]),
  dict(id='barrier', say='The last big piece, near Rotterdam, has two arms, each two hundred and ten metres long. When a storm comes, they swing shut.', art=A(3, fx='none', move='in')),
  dict(id='safe', say='Today some Dutch dikes are built to survive a storm so strong it should come only once in ten thousand years.',
       cam=NL, hi={'NLD': 'blue'}, card='1 IN 10,000',
       actors=[act('worker', [5.2, 52.2], size=150, pose='wave', say='1f44d'), em('1f6e1', [4.0, 52.45], size=110, t0=.7)]),
  dict(id='end', say='Would you live below sea level? Tell me in the comments.', cam=[5.3, 52.2, 900], hi={'NLD': 'blue'},
       actors=[act('farmer', [5.3, 52.3], size=150, think='1f914'), act('worker', [5.9, 52.0], size=140, pose='wave')])],
  art=['Many old Dutch windmills pumping water from a flooded marsh into a canal, green flat fields, farmers with buckets, blue sky',
       'A flooded Dutch village at night after a storm, people waiting on rooftops, small rescue rowing boats, dark water, moonlight',
       'A giant modern storm surge barrier with two huge white curved steel arms closing across a wide river, stormy sea, ships waiting'],
  cover=dict(kind='art', img='02.jpg', top='BELOW THE SEA', big='STILL DRY?', big_col='#4FC9FF', emoji='1f30a'))
# 3 ---------------------------------------------------------------- Switzerland
CH = [8.2, 46.8, 520]
S['swiss-neutral'] = dict(category='history', title='WHY SWITZERLAND STAYS OUT OF WARS', mood='curious', beats=[
  dict(id='hook', say='Switzerland sits in the middle of Europe. Around it, two world wars were fought. Yet it has not fought a war against another country since eighteen fifteen.',
       cam=[8.5, 47, 1500], hi={'CHE': 'red'}, card='1815',
       actors=[act('swiss', [8.2, 46.8], size=150, pose='wave'), em('1f4a5', [3.5, 49.5], size=90, t0=1.2), em('1f4a5', [12.5, 49.5], size=90, t0=1.5), em('1f4a5', [11.5, 44.6], size=90, t0=1.8)]),
  dict(id='vienna', say='That year, after the Napoleonic Wars, the great powers at the Congress of Vienna agreed to recognise Swiss neutrality.',
       cam=[12, 47.6, 1300], hi={'CHE': 'red'}, ring=[[16.37, 48.21]], label=[['Vienna', 16.37, 47.85]],
       actors=[act('king', [15.4, 48.7], size=130), act('doctor', [16.4, 48.75], size=130, say='1f91d'), act('king', [17.4, 48.6], size=130, flip=True)]),
  dict(id='army', say='Neutral does not mean unarmed. Switzerland has a citizen army, and for a long time soldiers even kept their rifles at home.',
       art=A(3, fx='dust', move='in')),
  dict(id='ww2', say='In the Second World War it was completely surrounded. Its plan was to retreat into the Alps, into forts built deep inside the mountains.', art=A(1, fx='snow', move='in')),
  dict(id='cost', say='Mountains, bunkers and a tough army made any invasion look far too costly.',
       art=A(4, fx='snow', move='out')),
  dict(id='un', say='It stayed so careful that it only joined the United Nations in two thousand two. It is still not in the EU or NATO.',
       cam=CH, hi={'CHE': 'red'}, card='2002', actors=[act('swiss', [8.2, 46.85], size=160, think='1f914', mouth='o')]),
  dict(id='guard', say='But there is one place where Swiss soldiers still stand guard abroad. The Swiss Guard has protected the Pope in the Vatican since fifteen oh six.',
       cam=[12.4, 42.3, 520], card='1506', ring=[[12.45, 41.9]], label=[['Vatican City', 12.45, 41.6]], art=A(2, fx='rays', move='in', **{'from': .55})),
  dict(id='end', say='Should more countries stay neutral? Tell me what you think in the comments.', cam=[8.5, 47, 1500], hi={'CHE': 'red'},
       actors=[act('swiss', [8.2, 46.8], size=150, think='1f54a')])],
  art=['Swiss soldiers in green uniforms inside a huge secret fortress tunnel carved into a snowy alpine mountain, big steel doors, lamps',
       'Swiss Guards in striped blue, red and yellow uniforms with tall halberds standing in front of a grand Renaissance church, morning sun',
       'A Swiss farmer in a cosy wooden chalet taking a rifle and a green army uniform out of a wardrobe, his family watching, cows outside the window',
       'A hidden cannon fortress built inside a steep snowy alpine cliff, camouflaged gun ports in the rock, a stone bridge over a deep gorge below'],
  art2=[2, 3], rev=2,
  cover=dict(kind='art', img='01.jpg', top='NO WAR SINCE', big='1815', big_col='#FF3B30', emoji='1f1e8-1f1ed'))

LONG = {}
VEN = [12.33, 45.44]; CON = [28.98, 41.01]; ALEX = [29.9, 31.2]; CRETE = [24.9, 35.2]; ACRE = [35.07, 32.92]
LONG['venice-richest'] = dict(category='history', title='HOW VENICE BECAME THE RICHEST CITY IN EUROPE', mood='curious', beats=[
  dict(id='h1', say='Imagine a city with no farmland, no mines and no solid ground. Just mud, salt water and a hundred small islands.',
       cam=[12.4, 45.3, 900], ring=[VEN], label=[['Venice', 12.33, 45.18]], actors=[act('merchant', [12.0, 45.55], size=140, think='1f914', mouth='o')]),
  dict(id='h2', say='Yet for hundreds of years that city was the richest place in Europe, and its ships ruled the Mediterranean. This is how Venice did it.',
       cam=[20, 39, 4200], label=[['Mediterranean Sea', 18, 35.2]],
       actors=[em('26f5', VEN, path=[[15.5, 41.5], [19.5, 37.5], [26, 35.5], CON], size=100, walk=6), em('1f4b0', [12.6, 45.9], size=110, t0=.8)]),
  dict(id='fl', say='The story begins with fear. As the Roman Empire fell apart, people from the mainland fled raiders and hid on islands in a shallow lagoon.',
       art=A(1, fx='dust', move='in')),
  dict(id='lag', say='Tradition says the city was founded in four twenty-one. The lagoon was its wall. Armies on horseback could not reach it, and big warships ran aground.',
       cam=[12.35, 45.45, 480], card='421', ring=[VEN], arrows=[dict(**{'from': [11.6, 45.65], 'to': [12.15, 45.47]}, bend=.2, col='#C0392B')],
       actors=[act('citizen', [12.5, 45.35], n=4, cols=4, size=110, pose='cheer'), em('1f40e', [11.7, 45.6], size=110)]),
  dict(id='salt', say='With no fields to farm, Venetians made a living from the water. They sold fish and salt, and they became the best sailors in the region.',
       art=A(2, fx='dust', move='right')),
  dict(id='byz', say='Their big chance came from the east. In ten eighty-two the Byzantine Empire needed Venice\'s fleet, and in return gave its merchants trade with no taxes.',
       cam=[22, 42, 2200], card='1082', ring=[CON], label=[['Constantinople', 28.98, 40.4]],
       actors=[act('king', [28.6, 41.6], size=130, say='1f91d'), act('merchant', [13.2, 45.4], size=130, pose='wave'), em('26f5', [13.5, 44.5], path=[[18.5, 40.5], [24.5, 37], [27.8, 40.6]], size=95, walk=5)]),
  dict(id='spice', say='Venice became the middleman between East and West. Pepper, cinnamon, silk and sugar arrived from Asia through Constantinople and Alexandria.',
       cam=[24, 38, 3200], label=[['Alexandria', 29.9, 30.6], ['Constantinople', 28.98, 40.4]],
       actors=[act('merchant2', [30.5, 30.9], size=130, hold='1f336'), act('merchant', [12.6, 45.8], size=130, hold='1f4b0'),
               em('26f5', ALEX, path=[[25, 33.5], [19, 36.5], [16.5, 40.5], [13.2, 44.8]], size=95, walk=6), em('1f9c2', [31.2, 31.6], size=80, t0=.8)]),
  dict(id='price', say='Venetian merchants bought spices cheap in the east and sold them across Europe for many times the price. Every ship that came home made someone rich.',
       art=A(3, fx='dust', move='in')),
  dict(id='rialto', say='The money flowed into the Rialto, the city\'s market. Bankers sat at benches, wrote contracts and gave loans for the next voyage.',
       art=A(4, fx='rays', move='left')),
  dict(id='doge', say='Venice was not ruled by a king. It was a republic, led by an elected Doge, and watched closely by councils of rich families so no one man could take over.',
       cam=[12.35, 45.45, 480], ring=[VEN], actors=[act('doge', [12.33, 45.48], size=170, pose='wave'), act('merchant', [11.9, 45.4], n=3, cols=3, size=110, gap=56)]),
  dict(id='cru', say='In twelve oh four came its most shameful and most profitable moment. Venice shipped a crusader army, and the crusaders turned against Constantinople and looted it.',
       cam=[22, 41, 2400], card='1204', ring=[CON], arrows=[dict(**{'from': [13, 45], 'to': [28.3, 41.0]}, bend=-.25, col='#C0392B')],
       actors=[act('fr_soldier', [27.6, 41.4], n=6, cols=3, size=100), em('1f525', [29.3, 41.3], size=100, t0=1.2), em('1f4b0', [12.5, 45.9], size=100, t0=2.4)]),
  dict(id='emp', say='Venice took a large share of the empire: ports, islands and the great island of Crete. It now had a chain of bases all the way to the east.',
       cam=[20, 39, 3000], label=[['Crete', 24.9, 34.6]], ring=[CRETE, [19.9, 39.6], [22.1, 36.8]],
       actors=[em('2693', CRETE, size=90, t0=.4), em('2693', [19.9, 39.6], size=80, t0=.7), em('2693', [22.1, 36.8], size=80, t0=1.0), act('doge', [12.3, 45.6], size=140, pose='point')]),
  dict(id='polo', say='In twelve seventy-one a young Venetian, Marco Polo, set out with his father and uncle for China. His book about the trip made Europe dream about the riches of Asia.',
       cam=[60, 40, 9000], card='1271', label=[['China', 104, 35]],
       actors=[act('merchant', VEN, path=[[29, 41], [44, 38], [60, 40], [80, 41], [104, 36]], size=110, walk=7), em('1f42b', [55, 38], size=100, t0=1.0)]),
  dict(id='ars', say='To protect all this, Venice built the Arsenal, one of the biggest factories in the world. Its workers built ships in stages, like an assembly line.',
       art=A(5, fx='embers', move='in')),
  dict(id='day', say='The story goes that in fifteen seventy-four, while the King of France was visiting, the Arsenal put together a whole war galley in a single day.',
       card='1574', art=A(6, fx='dust', move='out')),
  dict(id='plague', say='But trade also carried danger. In thirteen forty-eight the Black Death arrived by ship, and a huge part of the city died.',
       cam=[12.35, 45.45, 480], card='1348', ring=[VEN], mapfx='smoke', actors=[act('doctor', [12.2, 45.5], size=150, mouth='sad'), act('citizen', [12.55, 45.4], size=120, mouth='sad', pose='sad')]),
  dict(id='quar', say='Venice fought back with a new idea. Ships and travellers had to wait in isolation on an island before entering. In the local dialect, forty days was quaranta giorni. That is where the word quarantine comes from.',
       cam=[12.35, 45.4, 480], label=[['Lazzaretto', 12.36, 45.3, 'w']], card='40 DAYS',
       actors=[em('26f5', [12.9, 45.2], path=[[12.45, 45.38]], size=100, walk=2.5), act('sailor', [12.46, 45.38], n=3, cols=3, size=100, think='23f3', t0=1.2)]),
  dict(id='gama', say='The end of Venice\'s golden age began far away. In fourteen ninety-eight, Portuguese sailors under Vasco da Gama reached India by sailing around Africa.',
       cam=[30, 5, 22000], card='1498', label=[['India', 78, 21], ['Portugal', -8, 39.5]],
       actors=[em('26f5', [-9.1, 38.7], path=[[-18, 15], [8, -34], [20, -36], [40, -15], [55, 8], [75, 12]], size=110, walk=8)]),
  dict(id='lose', say='Spices could now reach Europe without passing through Venice. At the same time the growing Ottoman Empire took Venetian islands one by one.',
       cam=[20, 39, 3000], hi={'TUR': 'red'}, actors=[act('merchant', [12.5, 45.6], size=150, mouth='sad', think='1f4c9')]),
  dict(id='nap', say='The final blow came in seventeen ninety-seven. Napoleon\'s army arrived, and the Republic of Venice ended after about eleven hundred years.',
       cam=[12.3, 45.4, 620], card='1797', ring=[VEN], actors=[act('napoleon', [11.8, 45.55], size=160, pose='point'), act('fr_soldier', [11.8, 45.25], n=5, cols=5, size=100), act('doge', [12.6, 45.45], size=150, mouth='sad', flip=True)]),
  dict(id='today', say='Today Venice is a quiet city of canals and tourists. But its palaces, built with spice money, still stand on wooden piles driven into the mud.',
       art=A(7, fx='rays', move='in')),
  dict(id='end', say='Which empire of trade should I cover next? Tell me in the comments, and subscribe for more stories that shaped Europe.',
       cam=[20, 39, 4200], ring=[VEN], actors=[act('doge', [12.33, 45.6], size=150, pose='wave'), em('26f5', [18, 37], path=[[25, 35.5]], size=95, walk=5)])],
  art=['Medieval families escaping in small wooden boats across a misty lagoon to marshy islands, reeds, distant burning town on the shore',
       'Venetian fishermen and salt workers on wooden boats and salt pans in a calm lagoon at sunrise, nets, baskets of salt',
       'A busy medieval harbour with Venetian merchant galleys unloading sacks of pepper, cinnamon and rolls of silk, colourful market stalls',
       'Medieval bankers at wooden benches under arches of a busy market by a canal, coins and ledgers, merchants shaking hands',
       'A huge medieval shipyard with many wooden galleys being built in a row inside long brick halls, workers with hammers and ropes',
       'Shipbuilders racing to finish a large wooden war galley in a busy shipyard, cranes and ropes, a crowd of nobles watching',
       'Venice Grand Canal at golden hour with colourful palaces, gondolas and small boats, calm water reflections'],
  cover=dict(kind='art', wide=True, img='03.jpg', top='HOW A SWAMP', big='GOT RICH', big_col='#FFD60A', emoji='1f4b0'))

for n, s in S.items():
    job = dict(category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=s['beats'], map_style='vintage', title_until=3.0,
               show=dict(NUMS, **EXTRA), art_dir=f'art/{n}', cover=f'covers/short/{n}.jpg', rev=s.get('rev', 1))
    json.dump(job, open(f'mapshort/{n}.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(dict(model='lightning', width=768, height=1344, seed=31, prompts=[PV + p for p in s['art'] for _ in range(2)]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    if 'art2' in s and '--art2' in sys.argv:
        json.dump(dict(model='lightning', width=768, height=1344, seed=61, prompts=[PV + s['art'][i] for i in s['art2'] for _ in range(2)]), open(f'sdgen/{n}-art2.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
for n, s in LONG.items():
    job = dict(category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=s['beats'], map_style='vintage', wide=True, fps=24,
               title_until=4.0, show=dict(NUMS, **EXTRA), art_dir=f'art/{n}', rev=1)
    json.dump(job, open(f'longvid/{n}.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(dict(model='lightning', width=1344, height=768, seed=41, prompts=[PW + p for p in s['art'] for _ in range(2)]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
