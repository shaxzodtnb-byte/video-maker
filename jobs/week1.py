"""Week of Dec 21-27 2026: 4 Shorts, events after 2000, vintage map + figures style. Topics ranked by Gemini (release ask-weekly-topics-1219).
Facts checked Dec 19 2026: Ever Given (Suez Canal Authority, Lloyd's List), Svalbard Global Seed Vault (Crop Trust, NordGen),
La Palma 2021 (IGN Spain, Copernicus EMS), 2004 Indian Ocean tsunami (USGS, UNESCO-IOC)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, 'jobs'); from nums import NUMS
PV = '3D render of cute chibi toy figurines with big heads, miniature diorama, soft warm light, highly detailed, vertical: '
def A(i, **k): return dict(img=f'{i:02d}.jpg', **k)
def act(who, at, **k): return dict(who=who, at=at, **k)
def em(code, at, **k): return dict(emoji=code, at=at, **k)
def arrow(f, t, **k): return dict(**{'from': f, 'to': t}, **k)
EXTRA = {'four hundred metres': '400 m', 'three hundred and sixty-nine': '369', 'nine point six billion dollars': '$9.6 billion', 'twelve percent': '12%',
         'thirty thousand cubic metres': '30,000 m³', 'one point three million': '1.3 million', 'minus eighteen degrees': '-18°C', 'twenty fifteen': '2015',
         'eighty-five days': '85 days', 'seven thousand': '7,000', 'three thousand': '3,000', 'forty-eight hectares': '48 hectares',
         'nine point one': '9.1', 'one thousand three hundred kilometres': '1,300 km', 'two hundred and twenty-seven thousand': '227,000', 'fourteen countries': '14 countries',
         'eight hundred kilometres an hour': '800 km/h', 'thirty metres': '30 m', 'ten-year-old': '10-year-old', 'twenty oh eight': '2008', 'twenty oh four': '2004',
         'twenty twenty-one': '2021', 'December twenty-sixth': 'December 26', 'March twenty-third': 'March 23', 'September nineteenth': 'September 19', 'Christmas Day': 'Christmas Day',
         'one hundred': '100', 'six days': '6 days'}
S = {}
SUEZ = [32.57, 30.02]
S['suez-ever-given'] = dict(category='world', title='THE SHIP THAT BLOCKED WORLD TRADE', mood='tick', beats=[
  dict(id='hook', say='In twenty twenty-one, one ship got stuck in one canal, and about twelve percent of world trade stopped moving.',
       cam=[33, 30.5, 900], ring=[SUEZ], label=[['Suez Canal', 33.4, 30.9], ['Egypt', 30.6, 29.3], ['Mediterranean', 30.4, 32.2]],
       actors=[em('1f6a2', SUEZ, size=120), act('captain', [31.9, 29.7], size=150, think='1f631', mouth='o')]),
  dict(id='ship', say='On March twenty-third, the Ever Given, a container ship four hundred metres long, was sailing from Asia to Rotterdam.',
       cam=[45, 25, 9000], card='400 M', label=[['Rotterdam', 4.4, 52.6], ['Asia', 100, 30]],
       actors=[em('1f6a2', [103.5, 1.3], path=[[80, 6], [58, 13], [43, 13], [38, 20], SUEZ], size=110, walk=5)],
       arrows=[arrow([33, 31.5], [5, 51.5], bend=-.25)]),
  dict(id='wind', say='In strong wind and a sandstorm, the giant ship turned sideways and drove its nose into the bank of the Suez Canal.', art=A(1, fx='dust', move='in')),
  dict(id='queue', say='Nothing could pass. Within days, three hundred and sixty-nine ships were waiting at both ends.',
       cam=[33, 30.2, 700], card='369', ring=[SUEZ],
       actors=[em('1f6a2', [32.35, 31.55], size=70, t0=.4), em('1f6a2', [32.1, 31.75], size=70, t0=.6), em('1f6a2', [32.6, 31.8], size=70, t0=.8),
               em('1f6a2', [32.6, 29.5], size=70, t0=1.0), em('1f6a2', [32.85, 29.3], size=70, t0=1.2), em('1f6a2', [32.5, 29.2], size=70, t0=1.4),
               act('sailor', [31.6, 30.6], n=3, cols=3, size=110, mouth='sad', think='23f3', t0=1.6)]),
  dict(id='money', say='Experts estimated that goods worth about nine point six billion dollars were held up every single day.',
       cam=[33, 30.2, 700], card='$9.6 BILLION', actors=[em('1f4b8', [33.6, 30.4], size=110), em('1f4e6', [32.0, 30.0], size=100, t0=.5), act('merchant2', [31.6, 30.7], size=140, mouth='sad', pose='sad')]),
  dict(id='cape', say='Some ships gave up and sailed all the way around Africa. That added more than a week to the trip.',
       cam=[25, 5, 14000], arrows=[arrow([43, 12], [18.5, -35], bend=-.25, col='#C0392B'), arrow([18.5, -35], [-12, 30], bend=-.3, col='#C0392B')],
       actors=[em('1f6a2', [43, 11], path=[[40, -12], [18.5, -35.5], [5, -10], [-12, 25]], size=90, walk=5)]),
  dict(id='dig', say='Diggers and dredgers removed about thirty thousand cubic metres of sand from around the ship. Tugboats pulled from both sides.', art=A(2, fx='dust', move='right')),
  dict(id='free', say='After six days, with the help of a high spring tide, the Ever Given finally floated free. The world cheered.',
       cam=[33, 30.2, 700], card='6 DAYS', ring=[SUEZ], actors=[em('1f6a2', SUEZ, path=[[32.4, 31.4]], size=110, walk=3), act('worker', [31.8, 30.0], n=4, cols=4, size=110, pose='cheer', t0=1.0)]),
  dict(id='end', say='One ship stopped the world. Should canals this important have a second lane? Tell me in the comments.',
       cam=[33, 30.5, 900], ring=[SUEZ], actors=[act('captain', [31.9, 29.9], size=150, think='1f914')])],
  art=['A huge container ship stuck diagonally across a narrow desert canal, its bow pushed into the sandy bank, a sandstorm in the sky',
       'A tiny yellow excavator digging sand at the bow of an enormous stuck container ship, tugboats pulling with ropes, desert canal'],
  cover=dict(kind='art', img='01.jpg', top='ONE SHIP', big='STOPPED THE WORLD', big_col='#FFD60A', emoji='1f6a2'))

SV = [15.5, 78.2]
S['svalbard-seed-vault'] = dict(category='technology', title='THE DOOMSDAY VAULT IN THE ARCTIC', mood='curious', beats=[
  dict(id='hook', say='On a frozen island near the North Pole, there is a vault built to restart farming if the world loses its crops.',
       cam=[15, 73, 3200], ring=[SV], label=[['Svalbard', 18, 79.5], ['Norway', 12, 64.5]],
       actors=[act('scientist', [16.5, 77.4], size=150, pose='point', say='1f331')]),
  dict(id='open', say='It opened in twenty oh eight. A tunnel goes more than one hundred metres into a mountain on the island of Spitsbergen.',
       card='2008', art=A(1, fx='snow', move='in')),
  dict(id='cold', say='Inside, seeds are kept at minus eighteen degrees. Even if the power fails, the frozen rock keeps them cold for years.',
       card='-18°C', art=A(3, fx='snow', move='in')),
  dict(id='world', say='Countries from almost every corner of the planet send copies of their seeds. Today the vault holds about one point three million samples.',
       cam=[20, 40, 16000], card='1.3 MILLION',
       actors=[em('1f4e6', [100, 30], path=[[60, 60], SV], size=80, walk=4), em('1f4e6', [-95, 40], path=[[-40, 70], SV], size=80, walk=4, t0=.4),
               em('1f4e6', [20, 5], path=[[15, 50], SV], size=80, walk=4, t0=.8), em('1f4e6', [-60, -15], path=[[-25, 45], SV], size=80, walk=4.4, t0=1.2),
               em('1f33e', SV, size=100, t0=2.8)]),
  dict(id='syria', say='In twenty fifteen it was used for the first time. War in Syria cut scientists off from their seed bank in Aleppo.',
       cam=[30, 52, 6500], card='2015', ring=[[37.16, 36.2]], label=[['Aleppo', 37.16, 35.4]],
       actors=[act('scientist', [35.8, 33.6], size=130, mouth='sad', think='1f331')]),
  dict(id='back', say='So they asked for their copies back, and boxes of seeds were flown out of the Arctic.',
       art=A(4, fx='snow', move='out')),
  dict(id='grow', say='They grew the seeds again in Lebanon and Morocco, and later sent fresh copies back to the Arctic.',
       art=A(2, fx='rays', move='in')),
  dict(id='end', say='If you could save just one seed for the future, which plant would you choose? Tell me in the comments.',
       cam=[15, 73, 3200], ring=[SV], actors=[act('farmer', [16.5, 77.2], size=150, think='1f914')])],
  art=['A narrow grey concrete wedge-shaped portal sticking out of a snowy mountain slope, glowing light panel above a steel door, Arctic twilight, a tiny scientist walking up',
       'Scientists planting rows of seedlings in sunny green fields, a small greenhouse, boxes of seed packets, hopeful mood',
       'Inside a frozen rock tunnel, long metal shelves full of black boxes, frost on the walls, a scientist in a thick parka holding a clipboard',
       'Scientists in parkas loading black boxes into a small cargo plane on a snowy Arctic airstrip, mountains behind'],
  art2=[0, 2, 3], rev=2,
  cover=dict(kind='art', img='01.jpg', top='DOOMSDAY VAULT', big='IN THE ARCTIC', big_col='#4FC9FF', emoji='1f331'))

LP = [-17.87, 28.6]
S['la-palma-new-land'] = dict(category='world', title='THE VOLCANO THAT MADE NEW LAND', mood='tick', beats=[
  dict(id='hook', say='In twenty twenty-one, a volcano on a small Spanish island erupted for eighty-five days, and when it stopped, the island was bigger than before.',
       cam=[-16, 28.5, 700], ring=[LP], label=[['La Palma', -17.87, 28.2], ['Canary Islands', -15.6, 27.6], ['Africa', -12.5, 28.5]],
       actors=[em('1f30b', LP, size=120, t0=.3), act('citizen', [-16.6, 28.9], size=140, mouth='o', think='1f631')]),
  dict(id='start', say='It began on September nineteenth on the ridge called Cumbre Vieja. Lava fountains shot hundreds of metres into the air.',
       card='SEPT 19', art=A(1, fx='embers', move='in')),
  dict(id='flow', say='Rivers of lava rolled down toward the sea, straight through villages and banana farms.',
       art=A(3, fx='embers', move='in')),
  dict(id='evac', say='About seven thousand people had to leave their homes. Nearly three thousand buildings were destroyed.',
       art=A(2, fx='smoke', move='out')),
  dict(id='sea', say='When the lava hit the Atlantic, it cooled into black rock and built new land, called lava deltas, out into the ocean.',
       cam=[-17.6, 28.6, 620], ring=[[-17.99, 28.62]], label=[['New land', -18.3, 28.35]], actors=[em('1f30a', [-18.25, 28.7], size=80), em('1f30b', LP, size=100)]),
  dict(id='end1', say='On Christmas Day the eruption was officially declared over. It had added around forty-eight hectares of brand new land to Europe.',
       card='48 HECTARES', art=A(4, fx='smoke', move='out')),
  dict(id='end', say='Would you live next to a volcano for land this beautiful? Tell me in the comments.',
       cam=[-16, 28.5, 700], ring=[LP], actors=[act('citizen2', [-16.9, 28.9], size=140, think='1f914')])],
  art=['A volcano erupting at night on a small green island, fountains of orange lava from a ridge, houses and palm trees below',
       'Families carrying suitcases and a dog walking away from a white village on a volcanic island, huge dark ash cloud behind, worried faces',
       'A glowing orange lava river pouring off a black cliff into the blue ocean, huge white steam clouds, burning banana plants beside it',
       'Scientists in helmets with measuring tools standing on a new black lava rock shore sticking out into the ocean, steam rising, green island behind'],
  art2=[1, 2, 3], rev=2,
  cover=dict(kind='art', img='01.jpg', top='THIS VOLCANO', big='MADE NEW LAND', big_col='#FF7A1A', emoji='1f30b'))

EQ = [95.85, 3.3]
S['tsunami-2004'] = dict(category='history', title='THE WAVE THAT CROSSED AN OCEAN', mood='tick', beats=[
  dict(id='hook', say='On December twenty-sixth, twenty oh four, the ground under the Indian Ocean moved, and within hours, waves hit fourteen countries.',
       cam=[85, 5, 9000], card='DEC 26, 2004', ring=[EQ], label=[['Indian Ocean', 80, -8], ['Sumatra', 101, -1.5]]),
  dict(id='quake', say='A magnitude nine point one earthquake tore open about one thousand three hundred kilometres of the sea floor.',
       cam=[95, 5, 3500], card='9.1', ring=[EQ], arrows=[arrow([94.2, 2.2], [92.8, 12.5], bend=.05, col='#C0392B', width=12)],
       actors=[em('1f4a5', EQ, size=110, t0=.3)]),
  dict(id='speed', say='The water above it was lifted up. Waves raced across the open ocean as fast as a jet plane, at about eight hundred kilometres an hour.',
       cam=[85, 5, 9000], ring=[EQ], actors=[em('1f30a', EQ, path=[[81.5, 7.5]], size=90, walk=4), em('1f30a', EQ, path=[[98.2, 7.8]], size=90, walk=2.5),
                                             em('1f30a', EQ, path=[[73.5, 3]], size=90, walk=5), em('2708', [70, 12], size=80, t0=.8)]),
  dict(id='hit', say='Aceh in Indonesia was hit first, by waves up to thirty metres high. Then Thailand, Sri Lanka, India, the Maldives, and hours later, Somalia in Africa.',
       cam=[80, 5, 11000], hi={'IDN': 'red', 'THA': 'red', 'LKA': 'red', 'IND': 'red', 'MDV': 'red', 'SOM': 'red'}, label=[['Aceh', 95.3, 6.6], ['Thailand', 101, 15], ['Sri Lanka', 80.7, 6.0], ['Somalia', 46, 6]]),
  dict(id='warn', say='There was no warning system in the Indian Ocean. Most people on the beaches had no idea what was coming.', art=A(1, fx='none', move='in')),
  dict(id='girl', say='On one beach in Thailand, a ten-year-old British girl saw the sea pull back and remembered a geography lesson. She warned her parents, and the beach was cleared.',
       cam=[98.3, 8, 700], hi={}, ring=[[98.3, 8.1]], label=[['Phuket', 98.6, 7.7]], actors=[act('girl', [98.0, 8.3], size=150, pose='point', say='1f6a8'), act('tourist', [98.6, 8.5], n=3, cols=3, size=110, mouth='o')]),
  dict(id='toll', say='About two hundred and twenty-seven thousand people lost their lives. It was one of the deadliest natural disasters in history.',
       cam=[85, 5, 9000], hi={'IDN': 'red', 'THA': 'red', 'LKA': 'red', 'IND': 'red', 'MDV': 'red', 'SOM': 'red'}, card='227,000'),
  dict(id='system', say='Afterwards, countries built a tsunami warning system for the Indian Ocean, with sensors on the sea floor and sirens on the coast.',
       art=A(2, fx='rays', move='in')),
  dict(id='end', say='Do you know what to do if the sea suddenly pulls back? Share it in the comments. It could save a life.',
       cam=[98.3, 8, 900], hi={}, actors=[act('girl', [98.2, 8.2], size=150, pose='wave')])],
  art=['A calm tropical beach where the sea has suddenly pulled far back, exposed wet sand and stranded fish, tourists looking curious, a dark wave line on the horizon',
       'A tsunami warning siren tower on a tropical coast, a yellow ocean sensor buoy floating at sea, calm sunset, hopeful mood'],
  rev=2,
  cover=dict(kind='art', img='01.jpg', top='IF THE SEA PULLS BACK', big='RUN', big_col='#FF3B30', emoji='1f30a'))

for n, s in S.items():
    job = dict(**({'min_km': s['min_km']} if 'min_km' in s else {}), category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=s['beats'], map_style='vintage', title_until=3.0,
               show=dict(NUMS, **EXTRA), art_dir=f'art/{n}', cover=f'covers/short/{n}.jpg', rev=s.get('rev', 1))
    json.dump(job, open(f'mapshort/{n}.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(dict(model='lightning', width=768, height=1344, seed=51, prompts=[PV + p for p in s['art'] for _ in range(2)]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    if 'art2' in s and '--art2' in sys.argv:
        json.dump(dict(model='lightning', width=768, height=1344, seed=61, prompts=[PV + s['art'][i] for i in s['art2'] for _ in range(2)]), open(f'sdgen/{n}-art2.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
