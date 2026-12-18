"""Replacements for the 3 Shorts Gemini scored under 7 (Dec 19): post-2000 events, vintage map + figures, ranked by Gemini (release ask-replace-topics-1219).
Facts checked Dec 19 2026: Hunga Tonga-Hunga Ha'apai 2022 (NASA, NOAA, Science 2022), Chelyabinsk meteor 2013 (NASA JPL, Nature 2013),
Panama Canal drought 2023 (Panama Canal Authority, Reuters/Bloomberg on the Nov 2023 slot auction)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, 'jobs'); from nums import NUMS
PV = '3D render of cute chibi toy figurines with big heads, miniature diorama, soft warm light, highly detailed, vertical: '
def A(i, **k): return dict(img=f'{i:02d}.jpg', **k)
def act(who, at, **k): return dict(who=who, at=at, **k)
def em(code, at, **k): return dict(emoji=code, at=at, **k)
def arrow(f, t, **k): return dict(**{'from': f, 'to': t}, **k)
EXTRA = {'twenty twenty-two': '2022', 'twenty thirteen': '2013', 'twenty twenty-three': '2023', 'twenty twenty-four': '2024',
         'fifty-seven kilometres': '57 km', 'four times': '4 times', 'ten thousand kilometres': '10,000 km', 'one hundred and forty-six million tonnes': '146 million tonnes',
         'twenty metres': '20 m', 'nineteen kilometres per second': '19 km/s', 'thirty kilometres': '30 km', 'thirty Hiroshima bombs': '30 Hiroshima bombs',
         'seven thousand': '7,000', 'fifteen hundred': '1,500', 'six hundred and fifty kilograms': '650 kg',
         'two hundred million litres': '200 million litres', 'one hundred and fifty': '150', 'four million dollars': '$4 million'}
S = {}
HT = [-175.39, -20.55]
S['hunga-tonga-shockwave'] = dict(category='world', title='THE BLAST THAT CIRCLED THE EARTH', mood='tick', beats=[
  dict(id='hook', say='In twenty twenty-two, a volcano under the Pacific exploded so hard that its shock wave travelled around the entire planet.',
       cam=[-160, -18, 7000], ring=[HT], card='2022', waves=[dict(at=HT, km_s=1800, n=3, gap_s=.8, max_km=6000, col='#FFFFFF')],
       actors=[em('1f30b', HT, size=120), act('citizen', [-170.5, -14.5], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='where', say='It was Hunga Tonga, a mostly underwater volcano in the South Pacific, close to the island nation of Tonga.',
       cam=[-172, -20.5, 1400], ring=[HT], label=[['Tonga', -174.3, -21.7], ['Hunga Tonga', -173.6, -19.9], ['Pacific Ocean', -171.5, -17.5]],
       actors=[act('scientist', [-172.6, -21.3], size=140, pose='point', say='1f30b')]),
  dict(id='blast', say='When hot magma met cold seawater, the water flashed into steam. The blast was one of the most powerful ever recorded by modern instruments.',
       art=A(1, fx='embers', move='in')),
  dict(id='plume', say='Its cloud shot fifty-seven kilometres high, higher than any volcanic plume ever measured.', card='57 KM', art=A(2, fx='smoke', move='out')),
  dict(id='wave', say='The pressure wave raced around the Earth at nearly the speed of sound. Weather stations everywhere saw it pass at least four times.',
       cam=[-60, 5, 30000], card='4 TIMES', waves=[dict(at=HT, km_s=5000, n=4, gap_s=1.0, max_km=26000, col='#FFFFFF', width=7)],
       actors=[act('scientist', [-95, 38], size=120, think='1f4c8', t0=1.5), act('doctor', [10, 48], size=120, mouth='o', t0=2.5)]),
  dict(id='tsu', say='It also sent tsunami waves across the ocean. They reached as far as Peru, more than ten thousand kilometres away.',
       cam=[-130, -15, 11000], label=[['Peru', -75.5, -9.5]], arrows=[arrow(HT, [-120, 33], bend=-.15, col='#2E4C9E'), arrow(HT, [-78, -12], bend=.12, col='#2E4C9E')],
       actors=[em('1f30a', HT, path=[[-80, -12]], size=90, walk=4), em('1f30a', HT, path=[[-121, 33]], size=90, walk=4, t0=.3)]),
  dict(id='cable', say='Tonga\'s only undersea internet cable was cut. For weeks, the country was almost cut off from the rest of the world.',
       art=A(3, fx='dust', move='in')),
  dict(id='turn', say='And here is the twist. Most big eruptions cool the planet. This one threw about one hundred and forty-six million tonnes of water vapour into the high sky, and scientists think it may have warmed it a little instead.',
       art=A(4, fx='rays', move='in')),
  dict(id='end', say='Should we be watching underwater volcanoes more closely? Tell me in the comments.',
       cam=[-165, -18, 7000], ring=[HT], actors=[act('scientist', [-170, -15], size=150, think='1f914')])],
  art=['A gigantic volcanic explosion bursting out of the blue Pacific ocean, huge white steam and grey ash column, a small tropical island nearby',
       'An enormous umbrella-shaped ash cloud spreading over the ocean, seen from very high up, the curve of the Earth and dark blue space above',
       'Workers on a small cable repair ship pulling a thick broken black cable out of the sea, tropical islands covered in grey ash behind',
       'A scientist with a thermometer on a beach at sunset looking up at thin shimmering silver clouds high in the sky over the ocean'],
  cover=dict(kind='art', img='01.jpg', top='THIS BLAST', big='CIRCLED EARTH', big_col='#FF7A1A', emoji='1f30b'))

CH = [61.4, 55.15]; CHE = [60.1, 55.0]
S['chelyabinsk-meteor'] = dict(category='technology', title='THE METEOR NOBODY SAW COMING', mood='tick', beats=[
  dict(id='hook', say='On a winter morning in twenty thirteen, a second sun appeared in the sky over Russia.',
       cam=[61, 55, 2200], card='2013', ring=[CH], label=[['Chelyabinsk', 61.4, 54.6], ['Ural Mountains', 59.0, 57.6]],
       actors=[em('2604', [66.5, 53.4], path=[[61.6, 55.1]], size=110, walk=2.4), act('citizen', [60.2, 55.7], size=150, mouth='o', think='1f631', t0=.8)]),
  dict(id='rock', say='It was a space rock about twenty metres wide, slamming into the air at around nineteen kilometres per second.', card='19 KM/S', art=A(1, fx='embers', move='in')),
  dict(id='cams', say='It streaked across the Ural region, brighter than the Sun, and hundreds of people caught it on their car dashboard cameras.',
       cam=[61.4, 55.1, 900], arrows=[arrow([64.5, 54.3], [61.5, 55.12], bend=-.1, col='#E07B2A', width=12)],
       actors=[act('worker', [60.6, 55.5], size=130, say='1f4f7', mouth='o'), act('citizen2', [62.1, 55.55], size=130, mouth='o', t0=.6), em('1f697', [61.0, 54.75], size=90, t0=.3)]),
  dict(id='boom', say='About thirty kilometres up, it exploded with the energy of around thirty Hiroshima bombs.', art=A(2, fx='rays', move='out')),
  dict(id='school', say='In one school, a teacher saw the flash and told her pupils to hide under their desks. Seconds later the windows blew in, and the children were safe.',
       art=A(3, fx='dust', move='in')),
  dict(id='glass', say='The shock wave damaged about seven thousand buildings, and around fifteen hundred people were hurt, mostly by flying glass.',
       cam=[61.4, 55.1, 700], card='1,500', ring=[CH], waves=[dict(at=CH, km_s=90, n=3, gap_s=.7, max_km=180, col='#FFFFFF')],
       actors=[em('1f4a5', [61.45, 55.2], size=110, t0=.2), act('doctor', [60.85, 55.45], size=130, t0=.8), act('citizen', [62.0, 54.85], size=120, mouth='sad', pose='sad', t0=1.2)]),
  dict(id='lake', say='Months later, divers pulled the biggest piece, about six hundred and fifty kilograms, out of a frozen lake.', card='650 KG', art=A(4, fx='snow', move='in')),
  dict(id='sun', say='But here is the scary part. No telescope saw it coming, because it flew in from the direction of the Sun.',
       cam=[61, 55, 2200], ring=[CH], actors=[em('2600', [67.5, 53.2], size=150), act('scientist', [59.8, 55.8], size=140, mouth='o', think='1f52d')],
       arrows=[arrow([66.8, 53.5], [61.6, 55.1], bend=-.1, col='#C0392B')]),
  dict(id='end', say='How much warning would you want before the next one? Tell me in the comments.',
       cam=[61, 55, 2200], ring=[CH], actors=[act('citizen', [60.4, 55.6], size=150, think='1f914')])],
  art=['A huge glowing fireball with a long white smoke trail crossing a pale winter morning sky above a snowy city with apartment blocks',
       'A blinding white flash high in a winter sky above a snowy town, a round shock wave of air rippling outward, people pointing up',
       'A teacher and small pupils hiding under wooden school desks in a classroom, a bright white flash outside the big windows',
       'Divers in black wetsuits and workers lifting a large dark space rock out of a round hole in a frozen lake, snow everywhere'],
  cover=dict(kind='art', img='01.jpg', top='NOBODY SAW', big='IT COMING', big_col='#FF7A1A', emoji='2604'))

PAN = [-79.75, 9.15]; GATUN = [-79.9, 9.2]
S['panama-canal-drought'] = dict(category='world', title='THE CANAL THAT RAN OUT OF WATER', mood='curious', beats=[
  dict(id='hook', say='In twenty twenty-three, one of the most important shortcuts on Earth started running out of water.',
       cam=[-79.8, 9.0, 650], card='2023', ring=[PAN], label=[['Panama Canal', -79.0, 9.75], ['Caribbean Sea', -78.6, 10.4], ['Pacific Ocean', -80.4, 7.9]],
       actors=[em('1f6a2', [-79.55, 9.55], size=110), act('captain', [-80.4, 8.6], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='short', say='The Panama Canal lets ships cross between the Atlantic and the Pacific without sailing all the way around South America.',
       cam=[-72, -18, 11000], label=[['South America', -60, -12]],
       arrows=[arrow([-70, 14], [-82, 6], bend=.2, col='#2E7D4F', width=11), arrow([-48, 8], [-68, -56], bend=-.25, col='#C0392B'), arrow([-68, -56], [-82, -10], bend=-.2, col='#C0392B')],
       actors=[em('1f6a2', [-70, 14], path=[[-79.8, 9.2], [-83, 5]], size=90, walk=3)]),
  dict(id='locks', say='But the canal runs on rain. Ships are lifted by locks, and every crossing uses about two hundred million litres of fresh water from Gatun Lake.',
       card='200 MILLION LITRES', art=A(1, fx='rays', move='in')),
  dict(id='dry', say='Then a terrible drought hit. Gatun Lake dropped to one of its lowest levels ever.', art=A(2, fx='dust', move='out')),
  dict(id='queue', say='Fewer ships were allowed through each day, and at one point more than one hundred and fifty ships were waiting in line.',
       cam=[-79.8, 9.0, 650], card='150', ring=[PAN],
       actors=[em('1f6a2', [-79.3, 9.85], size=65, t0=.2), em('1f6a2', [-79.0, 9.9], size=65, t0=.35), em('1f6a2', [-79.6, 10.05], size=65, t0=.5),
               em('1f6a2', [-79.55, 8.6], size=65, t0=.65), em('1f6a2', [-79.25, 8.45], size=65, t0=.8), em('1f6a2', [-79.85, 8.4], size=65, t0=.95),
               act('sailor', [-80.6, 9.3], n=3, cols=3, size=105, mouth='sad', think='23f3', t0=1.2)]),
  dict(id='auction', say='One gas tanker paid almost four million dollars in an auction, just to skip the queue.', card='$4 MILLION', art=A(3, fx='none', move='in')),
  dict(id='around', say='Others gave up and took much longer routes, around South America or across the world through the Suez Canal.',
       cam=[-72, -18, 11000], arrows=[arrow([-48, 8], [-68, -56], bend=-.25, col='#C0392B'), arrow([-68, -56], [-82, -10], bend=-.2, col='#C0392B')],
       actors=[em('1f6a2', [-48, 8], path=[[-66, -56], [-80, -12]], size=90, walk=4.5), act('captain', [-84, 2], size=130, mouth='sad', think='1f4c9', t0=.8)]),
  dict(id='rain', say='The rain came back in twenty twenty-four. Now Panama plans a new reservoir, so the canal does not run dry again.', art=A(4, fx='rays', move='out')),
  dict(id='end', say='Should the world depend on one canal this much? Tell me in the comments.',
       cam=[-79.8, 9.0, 650], ring=[PAN], actors=[act('captain', [-80.4, 8.7], size=150, think='1f914')])],
  art=['A big cargo ship rising inside a huge concrete canal lock filled with water, green jungle hills around, workers watching',
       'A dried-out lake shore with cracked mud and old tree stumps, a small boat stuck on the dry ground, a cargo ship far away, hot sun',
       'A man in a suit raising a paddle at a busy auction table, a model of a gas tanker ship on the table, people watching',
       'Heavy tropical rain falling on a green jungle valley with a new dam and a filling reservoir, workers in rain coats cheering'],
  cover=dict(kind='art', img='02.jpg', top='THE CANAL THAT', big='RAN OUT OF WATER', big_col='#FFD60A', emoji='1f6a2'))

for n, s in S.items():
    job = dict(category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=s['beats'], map_style='vintage', title_until=3.0,
               show=dict(NUMS, **EXTRA), art_dir=f'art/{n}', cover=f'covers/short/{n}.jpg', rev=s.get('rev', 1))
    json.dump(job, open(f'mapshort/{n}.json', 'w'), indent=1, ensure_ascii=False)
    if '--art' in sys.argv:
        json.dump(dict(model='lightning', width=768, height=1344, seed=71, prompts=[PV + p for p in s['art'] for _ in range(2)]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
