"""'Why X' geography Shorts (Dec 20): competitor top format (GeoGlobeTales 'Why X' median 3.45M views), topics ranked by Gemini (release ask-why-topics-1220).
Facts checked Dec 20 2026: Diomede (Wikipedia, Britannica, Snopes), Point Roberts (US Census 2020, Port of Bellingham 2025, BBC 2019),
Bir Tawil / Halaib (Wikipedia, US State Dept Limits in the Seas no. 18), Baarle (Baarle-Hertog municipality, DW 2021, Treaty of Maastricht 1843),
Egypt (World Bank, Aswan High Dam 1970), Ceuta / Melilla (INE 2024 population, EU treaties)."""
import json, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
sys.path.insert(0, 'jobs'); from nums import NUMS
PV = '3D render of cute chibi toy figurines with big heads, miniature diorama, soft warm light, highly detailed, vertical: '
def A(i, **k): return dict(img=f'{i:02d}.jpg', **k)
def act(who, at, **k): return dict(who=who, at=at, **k)
def em(code, at, **k): return dict(emoji=code, at=at, **k)
def arrow(f, t, **k): return dict(**{'from': f, 'to': t}, **k)
EXTRA = {'three thousand eight hundred and twelve': '3,812', 'thirty': '30', 'nine hundred and thirty': '930', 'two hundred and eighty': '280', 'four kilometres': '4 km', 'twenty-one hours': '21 hours', 'eighty': '80', 'ninety-five percent': '95%', 'five percent': '5%', 'twenty million': '20 million',
         'nineteen seventy': '1970', 'twenty fourteen': '2014', 'eighteen ninety-nine': '1899', 'nineteen oh two': '1902', 'twenty-second': '22nd',
         'ten times': '10 times', 'two thousand': '2,000', 'eighteen forty-six': '1846', 'forty-ninth': '49th', 'thirteen square kilometres': '13 km²',
         'forty kilometres': '40 km', 'twenty twenty': '2020', 'twenty-two': '22', 'seven': '7', 'eleven ninety-eight': '1198', 'eighteen forty-three': '1843',
         'five thousand': '5,000', 'twenty-five million': '25 million', 'forty metres': '40 m', 'one fifth': '1/5', 'two centimetres': '2 cm', 'six hundred and thirty': '630', 'nineteen ninety-five': '1995', 'fourteen ninety-seven': '1497', 'fourteen fifteen': '1415', 'thirty-one square kilometres': '31 km²',
         'one hundred and seventy thousand': '170,000', 'one and a half times': '1.5 times', 'four times': '4 times', 'two': '2'}

import re, copy
def split_sentence(t, mx=10):
    w = t.split()
    if len(w) <= mx: return [t]
    end = t[-1]; body = t[:-1]; cands = []
    for m in re.finditer(r', | but | so | then | while | because | which | until ', body):
        a = body[:m.start()].strip(); b = body[m.start():].lstrip(', ').strip()
        if len(a.split()) >= 4 and len(b.split()) >= 4: cands.append((abs(len(a.split()) - len(b.split())), a, b))
    if not cands: return [t]
    _, a, b = min(cands); b = b[0].upper() + b[1:]
    return split_sentence(a + '.', mx) + split_sentence(b + end, mx)
def chunk_beats(beats):
    """one picture per short sentence (about 3 s): long sentences are cut at commas / conjunctions; map beats change the view, art beats alternate two pictures"""
    out = []
    for b in beats:
        ss = []
        for sen in re.findall(r'[^.?!]+[.?!]', b['say']): ss += split_sentence(sen.strip())
        for k, t in enumerate(ss):
            c = copy.deepcopy(b); c['say'] = t; c['id'] = b['id'] if k == 0 else f"{b['id']}_{k}"; c['gap'] = .12 if k < len(ss) - 1 else .35; c['inner'] = .1
            if k:
                for key in ('card',): c.pop(key, None)
                if 'cam' in c:
                    lon, lat, km = c['cam']; v = k % 3
                    c['cam'] = [lon, lat, km * 1.5] if v == 1 else [lon + km * .0016, lat + km * .0007, km * .85] if v == 2 else [lon - km * .0012, lat - km * .0005, km * 1.15]
                if isinstance(c.get('art'), dict):
                    a = c['art']; img = a['img']
                    c['art'] = dict(a, img=img.replace('.jpg', 'b.jpg') if k % 2 else img, move=('out' if a.get('move') == 'in' else 'in') if k % 2 else a.get('move'))
            if c.get('line'): c['line_prop'] = '270f'
            out.append(c)
    return out
S = {}
MAPSTYLE = 'sat' if '--sat' in sys.argv else 'vintage'

LD = [-168.93, 65.755]; BD = [-169.06, 65.79]; DL = -168.977
S['diomede-tomorrow-island'] = dict(big='2 ISLANDS|21 HOURS APART', category='world', title='WHY THESE 2 ISLANDS ARE 21 HOURS APART', mood='curious', beats=[
  dict(id='hook', say='These two islands are less than four kilometres apart, but one of them is already living in tomorrow.',
       cam=[-169.0, 65.78, 620], hi={'USA': 'blue', 'RUS': 'red'}, ring=[LD, BD], card='4 KM', label=[['Big Diomede', -170.3, 65.98, 'w'], ['Little Diomede', -167.6, 65.55, 'w']],
       actors=[act('citizen', [-167.4, 65.95], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='where', say='They sit in the Bering Strait, right between Russia and Alaska. Big Diomede is Russian. Little Diomede is American.',
       cam=[-169.0, 65.9, 1400], hi={'USA': 'blue', 'RUS': 'red'}, ring=[LD, BD], label=[['Russia', -174.6, 67.2, 'w'], ['Alaska', -163.6, 66.1, 'w'], ['Bering Strait', -169.6, 64.6]],
       actors=[em('1f1f7-1f1fa', [-173.6, 65.6], size=95, t0=.5), em('1f1fa-1f1f8', [-164.6, 65.0], size=95, t0=1.2)]),
  dict(id='line', say='And right between them runs the border, which is also the International Date Line.',
       cam=[-169.0, 65.78, 620], hi={'USA': 'blue', 'RUS': 'red'}, line=[[DL, 66.6], [DL, 65.0]], card='DATE LINE',
       actors=[act('scientist', [-167.5, 66.0], size=140, pose='point')]),
  dict(id='time', say='Little Diomede runs on Alaska time. Big Diomede runs on Russian Far East time. So in winter, the big island is twenty-one hours ahead.',
       cam=[-169.0, 65.78, 620], hi={'USA': 'blue', 'RUS': 'red'}, card='21 HOURS', line=[[DL, 66.6], [DL, 65.0]],
       actors=[em('1f319', [-170.4, 66.15], size=100), em('2600', [-167.6, 65.4], size=100, t0=.4), act('citizen2', [-167.5, 65.95], size=130, think='23f0', t0=1.0)]),
  dict(id='names', say='People call them Tomorrow Island and Yesterday Island. From one shore, you can look straight into tomorrow.', art=A(1, fx='snow', move='in')),
  dict(id='ice', say='In cold winters the sea between them can freeze, and an ice bridge forms. In theory, you could walk into tomorrow in about an hour.', art=A(2, fx='snow', move='out')),
  dict(id='curtain', say='But you cannot. During the Cold War, Big Diomede\'s people were moved to the mainland, and this gap became known as the Ice Curtain. Crossing is still forbidden.',
       art=A(3, fx='snow', move='in')),
  dict(id='village', say='Little Diomede still has a tiny village of about eighty people. Mail and supplies often arrive by helicopter.', card='80', art=A(4, fx='snow', move='in')),
  dict(id='end', say='Would you walk across the ice into tomorrow? Tell me in the comments.',
       cam=[-169.0, 65.78, 620], hi={'USA': 'blue', 'RUS': 'red'}, ring=[LD, BD], actors=[act('citizen', [-167.5, 65.95], size=150, think='1f914')])],
  art=['Two small rocky flat-topped islands in an icy grey sea, the left island under a dark night sky with stars, the right island in bright daylight',
       'A frozen white sea between two rocky islands, a small explorer in a fur parka walking across the ice with a lantern, snow falling',
       'A lonely snowy cliff top with a small wooden guard hut and a tall radio mast, two guards in heavy coats looking across the frozen sea',
       'A tiny village of colourful wooden houses on a steep rocky island slope, a red helicopter landing on the sea ice below, villagers waving'],
  cover=dict(kind='map', cam=[-169.0, 65.75, 700], gold=['USA'], pale=['RUS'], top='2 ISLANDS', big='21 HOURS APART', big_col='#FFD60A',
             flags=[['RU', -170.8, 66.2], ['US', -167.3, 65.45]], arrow=[-169.0, 65.78], emoji='23f0'))

NILE = [[31.0, 31.45], [31.24, 30.04], [31.1, 29.1], [30.8, 28.1], [31.2, 27.2], [32.1, 26.2], [32.65, 25.7], [32.9, 24.1], [31.4, 22.2]]
S['egypt-nile-strip'] = dict(big='95% LIVE|ON 5%', category='world', title='WHY 95% OF EGYPTIANS LIVE ON 5% OF THE LAND', mood='curious', beats=[
  dict(id='hook', say='Ninety-five percent of Egyptians live on five percent of the land.',
       cam=[30.0, 26.8, 1500], hi={'EGY': 'gold'}, card='95%', actors=[act('citizen', [28.0, 24.6], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='desert', say='Egypt is one and a half times the size of Texas. But almost all of it is the Sahara, where some places go years without rain.',
       cam=[30.0, 26.8, 1500], hi={'EGY': 'gold'}, label=[['Sahara', 27.5, 25.6]], actors=[em('1f3dc', [27.0, 27.5], size=120), em('1f42a', [28.8, 23.8], path=[[26.8, 24.6]], size=90, walk=4)]),
  dict(id='nile', say='All the water comes from one river, the Nile, flowing north from deep inside Africa.',
       cam=[31.5, 26.5, 1500], hi={'EGY': 'gold'}, line=NILE, label=[['Nile', 33.0, 27.0, 'w'], ['Mediterranean Sea', 30.0, 32.4]],
       actors=[act('farmer', [33.4, 25.0], size=140, pose='point')]),
  dict(id='night', say='From space at night, Egypt is a thin glowing line in the dark, with a bright fan where the river meets the sea.', art=A(1, fx='none', move='in')),
  dict(id='cairo', say='Almost everyone lives along that line. Greater Cairo alone is home to more than twenty million people.',
       cam=[31.2, 30.0, 620], hi={'EGY': 'gold'}, ring=[[31.24, 30.04]], card='20 MILLION', label=[['Cairo', 31.24, 29.65, 'w']],
       actors=[act('citizen', [30.5, 30.4], n=4, cols=4, gap=55, size=100, t0=.4), act('citizen2', [31.9, 29.7], n=3, cols=3, gap=55, size=100, t0=.8)]),
  dict(id='dam', say='In nineteen seventy, the Aswan High Dam stopped the river\'s floods. It created Lake Nasser, one of the largest man-made lakes on Earth.',
       art=A(2, fx='rays', move='out')),
  dict(id='capital', say='Now Egypt is building a new capital in the desert, east of Cairo. It will give the crowded valley room to breathe.',
       cam=[31.5, 30.0, 620], hi={'EGY': 'gold'}, ring=[[31.75, 30.02]], label=[['New Capital', 31.6, 30.55, 'w']],
       arrows=[arrow([31.24, 30.04], [31.72, 30.02], bend=-.25, col='#E07B2A')], actors=[act('engineer', [32.2, 29.6], size=140, pose='hold', hold='1f3d7')]),
  dict(id='turn', say='But the desert still wins. Without the Nile\'s thin green ribbon, there would be almost no Egypt at all.', art=A(3, fx='dust', move='in')),
  dict(id='end', say='Could you live in a country that is mostly desert? Tell me in the comments.',
       cam=[30.0, 26.8, 1500], hi={'EGY': 'gold'}, line=NILE, actors=[act('farmer', [33.4, 25.0], size=150, think='1f914')])],
  art=['Planet Earth at night seen from space, a long thin glowing golden line of city lights running through a pitch black desert, widening into a fan by the sea',
       'A gigantic concrete dam across a wide blue river in the desert, a huge lake behind it, tiny workers and trucks on top of the dam',
       'A narrow strip of bright green farm fields and palm trees along a blue river, golden sand desert on both sides, farmers with a donkey',
       'A crowded busy city street with many tiny people, cars and buses, tall apartment blocks and pyramids in the hazy distance'],
  cover=dict(kind='map', cam=[30.5, 27.0, 1700], pale=['EGY'], route=NILE, top='95% LIVE ON', big='5% OF THE LAND', big_col='#FFD60A',
             flags=[['EG', 28.2, 26.2]], arrow=[31.24, 30.04], emoji='1f3dc'))

BT = [33.7, 21.85]; HAL = [35.6, 22.55]
S['bir-tawil-no-country'] = dict(big='NO COUNTRY|WANTS THIS', category='world', title='WHY NO COUNTRY WANTS THIS LAND', mood='tick', beats=[
  dict(id='hook', say='This piece of Africa is bigger than London, and no country on Earth wants it.',
       cam=[33.6, 22.4, 1200], hi={'EGY': 'gold', 'SDN': 'blue'}, ring=[BT], card='NO COUNTRY',
       actors=[act('tourist', [32.0, 21.0], size=150, mouth='o', think='1f914', t0=.6)]),
  dict(id='where', say='It\'s called Bir Tawil, and it lies in the desert between Egypt and Sudan.',
       cam=[33.6, 22.4, 1200], hi={'EGY': 'gold', 'SDN': 'blue'}, ring=[BT], label=[['Egypt', 31.0, 24.2, 'w'], ['Sudan', 31.0, 19.8, 'w'], ['Bir Tawil', 33.7, 21.3, 'w']],
       actors=[em('1f1ea-1f1ec', [31.0, 23.6], size=95, t0=.4), em('1f1f8-1f1e9', [31.0, 20.4], size=95, t0=1.0)]),
  dict(id='l1899', say='In eighteen ninety-nine, the British drew a simple border, a straight line along the twenty-second parallel.',
       cam=[33.0, 22.2, 1500], hi={'EGY': 'gold', 'SDN': 'blue'}, line=[[25.0, 22.0], [36.9, 22.0]], card='1899',
       actors=[act('king', [29.5, 23.2], size=140, pose='point')]),
  dict(id='l1902', say='Then they drew a second line, to match where local tribes really lived and grazed their camels.', card='1902', art=A(1, fx='dust', move='in')),
  dict(id='swap', say='That second line gave Bir Tawil to Egypt, and a much bigger area on the Red Sea, the Halaib Triangle, to Sudan.',
       cam=[34.5, 22.3, 1200], hi={'EGY': 'gold', 'SDN': 'blue'}, ring=[BT, HAL], label=[['Halaib', 35.7, 23.1, 'w'], ['Bir Tawil', 33.7, 21.3, 'w'], ['Red Sea', 37.3, 21.4]],
       arrows=[arrow([33.2, 23.4], BT, bend=.2, col='#E0A82E'), arrow([35.0, 20.5], HAL, bend=-.2, col='#2E4C9E')]),
  dict(id='trap', say='Today Egypt says the first line is the border, so Halaib is Egyptian. Sudan says the second line is the border, so Halaib is Sudanese. Whoever claims Bir Tawil gives up Halaib.',
       cam=[34.5, 22.3, 1200], hi={'EGY': 'gold', 'SDN': 'blue'}, ring=[HAL], card='10x BIGGER',
       actors=[act('citizen', [34.6, 24.0], size=130, pose='point', say='1f1ea-1f1ec'), act('citizen2', [36.0, 20.6], size=130, pose='point', say='1f1f8-1f1e9', t0=1.5)]),
  dict(id='empty', say='So Bir Tawil is left blank. No roads, no towns, no government. Just rock, sand and wind.', art=A(2, fx='dust', move='out')),
  dict(id='king', say='In twenty fourteen, an American dad travelled there. He declared his own kingdom, so his daughter could be a real princess. No country recognised it.',
       art=A(3, fx='rays', move='in')),
  dict(id='end', say='If you could claim Bir Tawil, what would you name your country? Tell me in the comments.',
       cam=[33.6, 22.4, 1200], hi={'EGY': 'gold', 'SDN': 'blue'}, ring=[BT], actors=[act('girl', [32.2, 21.0], size=150, think='1f451')])],
  art=['British colonial surveyors in pith helmets drawing a long straight line across a huge paper map on a table inside a desert tent, camels outside',
       'An empty desert of orange rocks and sand dunes under a blazing sun, a single old stone well in the middle, nobody around',
       'A smiling father and a little girl wearing a golden crown standing on a rocky desert hill, holding a homemade blue banner, sunset',
       'Camel herders in white robes leading a line of camels across a sandy desert, a small stone border marker in the sand'],
  cover=dict(kind='map', cam=[33.6, 22.4, 1400], gold=['EGY'], pale=['SDN'], route=[[25.0, 22.0], [36.9, 22.0]], top='NO COUNTRY', big='WANTS THIS LAND', big_col='#FFD60A',
             flags=[['EG', 31.0, 24.4], ['SD', 31.0, 19.9]], arrow=BT, emoji='1f3dc'))

PR = [-123.05, 48.98]; BL = [-122.75, 48.995]; ROUTE = [[-123.06, 48.985], [-123.07, 49.03], [-123.02, 49.07], [-122.9, 49.1], [-122.78, 49.05], [-122.75, 48.995]]
S['point-roberts-via-canada'] = dict(big='ONLY VIA|CANADA', min_km=200, category='world', title='WHY THIS US TOWN CAN ONLY BE REACHED THROUGH CANADA', mood='curious', beats=[
  dict(id='hook', say='To go to school, kids in this American town cross a border. Four times a day.',
       cam=[-122.93, 49.03, 200], hi={'USA': 'blue', 'CAN': 'red'}, ring=[PR], card='4 TIMES A DAY',
       actors=[em('1f68c', [-123.0, 49.06], size=95, t0=.3), act('girl', [-122.75, 48.93], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='where', say='This is Point Roberts, Washington. It is the tip of a peninsula. It hangs down from Canada, just south of Vancouver.',
       cam=[-122.98, 49.08, 220], hi={'USA': 'blue', 'CAN': 'red'}, ring=[PR], label=[['Vancouver', -123.12, 49.27, 'w'], ['Point Roberts', -123.05, 48.955, 'w'], ['Canada', -122.75, 49.17, 'w'], ['USA', -122.45, 48.82, 'w']]),
  dict(id='p49', say='In eighteen forty-six, Britain and the United States split the land. The border followed the forty-ninth parallel.',
       cam=[-122.93, 49.03, 200], hi={'USA': 'blue', 'CAN': 'red'}, line=[[-123.4, 49.0], [-122.5, 49.0]], card='1846',
       actors=[act('king', [-122.75, 49.15], size=130, pose='point'), act('captain', [-122.7, 48.92], size=130, pose='point', t0=.5)]),
  dict(id='cut', say='That straight line sliced off the bottom of the peninsula, about thirteen square kilometres, and left it American.',
       cam=[-123.03, 49.0, 200], hi={'USA': 'blue', 'CAN': 'red'}, ring=[PR], card='13 KM²', line=[[-123.3, 49.0], [-122.9, 49.0]]),
  dict(id='route', say='To reach the rest of the US by road, you must drive through Canada. About forty kilometres, with two border crossings.',
       cam=[-122.92, 49.04, 200], hi={'USA': 'blue', 'CAN': 'red'}, line=ROUTE, card='2 BORDERS',
       actors=[em('1f697', ROUTE[0], path=ROUTE[1:], size=80, walk=4), em('1f6c2', [-123.07, 49.0], size=75, t0=.5), em('1f6c2', [-122.75, 49.0], size=75, t0=2.5)]),
  dict(id='school', say='There is only a tiny primary school. Older children ride a bus through Canada to Blaine. And back, every school day.', art=A(1, fx='none', move='in')),
  dict(id='covid', say='In twenty twenty, when the border closed during the pandemic, the town lost almost all of its visitors overnight.', art=A(2, fx='rays', move='out')),
  dict(id='water', say='Even its tap water comes from Canada, piped in from the Vancouver region.', art=A(3, fx='none', move='in')),
  dict(id='end', say='Would you live in a town only reachable through another country? Tell me in the comments.',
       cam=[-122.93, 49.03, 200], hi={'USA': 'blue', 'CAN': 'red'}, ring=[PR], actors=[act('citizen', [-122.75, 48.93], size=150, think='1f914')])],
  art=['A yellow school bus full of kids waiting in a short line at a small border checkpoint booth, an officer checking papers, pine trees around',
       'A quiet small town main street with empty shops and closed signs, a lonely shop owner sweeping, a barrier gate across the road',
       'A big blue water pipe crossing under a border fence into a small seaside town with wooden houses and pine trees',
       'A small green peninsula of forest and beach houses surrounded by blue sea on three sides, a long fence crossing its top'],
  cover=dict(kind='map', cam=[-123.0, 49.02, 260], gold=['USA'], pale=['CAN'], top='US TOWN', big='ONLY VIA CANADA', big_col='#FFD60A',
             flags=[['US', -122.8, 48.93], ['CA', -123.12, 49.12]], arrow=PR, emoji='1f68c'))

BA = [4.93, 51.44]
S['baarle-border-houses'] = dict(big='BORDER THROUGH|HOUSES', min_km=400, category='world', title='WHY THIS TOWN\'S BORDER RUNS THROUGH HOUSES', mood='curious', beats=[
  dict(id='hook', say='In this town, you can cook dinner in the Netherlands. Then you eat it in Belgium, in the same house.',
       cam=[4.95, 51.45, 400], hi={'NLD': 'blue', 'BEL': 'gold'}, ring=[BA], card='2 COUNTRIES',
       actors=[act('citizen', [5.6, 51.15], size=150, mouth='o', think='1f37d', t0=.6)]),
  dict(id='where', say='This is Baarle. It is a village on the border of Belgium and the Netherlands. But the border does not go around the village. It goes through it.',
       cam=[4.95, 51.45, 400], hi={'NLD': 'blue', 'BEL': 'gold'}, ring=[BA], label=[['Netherlands', 5.6, 52.05, 'w'], ['Belgium', 4.5, 50.85, 'w'], ['Baarle', 4.93, 51.33, 'w']],
       actors=[em('1f1f3-1f1f1', [6.0, 51.8], size=90, t0=.4), em('1f1e7-1f1ea', [4.0, 51.05], size=90, t0=1.0)]),
  dict(id='puzzle', say='There are twenty-two pieces of Belgium here, each one surrounded by the Netherlands. And inside some of them sit seven pieces of the Netherlands.',
       card='22 + 7', art=A(1, fx='none', move='in')),
  dict(id='lines', say='White crosses on the pavement show where one country ends. And where the other begins. Some lines run through shops, cafes and living rooms.', art=A(2, fx='none', move='out')),
  dict(id='why', say='It started in eleven ninety-eight, when medieval lords split the land between them, field by field and farm by farm.',
       cam=[4.95, 51.45, 400], hi={'NLD': 'blue', 'BEL': 'gold'}, ring=[BA], card='1198',
       actors=[act('king', [4.55, 51.2], size=135, pose='point'), act('king', [5.3, 51.7], size=135, pose='point', t0=.6), act('farmer', [4.95, 51.3], size=110, t0=1.2)]),
  dict(id='treaty', say='In eighteen forty-three, the two countries could not untangle it. So they gave every plot its own country. There were more than five thousand.',
       cam=[4.95, 51.45, 400], hi={'NLD': 'blue', 'BEL': 'gold'}, ring=[BA], card='5,732 PLOTS',
       actors=[act('merchant', [4.5, 51.2], size=125, pose='hold', hold='1f4dc'), act('merchant2', [5.35, 51.7], size=125, pose='hold', hold='1f4dc', t0=.5)]),
  dict(id='door', say='So which country is your house in? The one where your front door is. Some families have even moved their door to switch countries.', art=A(3, fx='none', move='in')),
  dict(id='final', say='The last borders here were only settled in nineteen ninety-five.', card='1995', art=A(4, fx='rays', move='out')),
  dict(id='end', say='Would you live in a house split between two countries? Tell me in the comments.',
       cam=[4.95, 51.45, 400], hi={'NLD': 'blue', 'BEL': 'gold'}, ring=[BA], actors=[act('citizen2', [5.5, 51.2], size=150, think='1f914')])],
  art=['A tiny European village seen from above like a patchwork quilt, small houses and fields painted in yellow and orange patches, toy cars on the roads',
       'A cosy cafe with tables on a cobblestone street, a white painted line with crosses running across the pavement and through the cafe door, people sitting on both sides',
       'A man carrying a heavy wooden front door on his back, moving it to the other side of his brick house, his wife pointing, a white line on the ground',
       'A small town hall square with a festive crowd celebrating, a long white line across the square, colourful bunting, sunny day'],
  cover=dict(kind='map', cam=[4.9, 51.45, 520], pale=['NLD'], gold=['BEL'], top='BORDER THROUGH', big='HOUSES?!', big_col='#FFD60A',
             flags=[['NL', 5.35, 51.75], ['BE', 4.5, 51.05]], arrow=BA, emoji='1f3e0'))

CE = [-5.32, 35.89]; ME = [-2.94, 35.29]
S['ceuta-melilla-spain-africa'] = dict(big='SPAIN IN|AFRICA', category='world', title='WHY SPAIN HAS TWO CITIES IN AFRICA', mood='curious', beats=[
  dict(id='hook', say='Spain has two cities on the African mainland, and they are part of the European Union.',
       cam=[-4.2, 35.7, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE, ME], card='2 CITIES',
       actors=[act('tourist', [-4.3, 34.9], size=150, mouth='o', think='1f631', t0=.6)]),
  dict(id='where', say='Ceuta looks across the strait at Gibraltar. Melilla lies further east on the coast. Both share a land border with Morocco.',
       cam=[-4.2, 35.7, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE, ME], label=[['Ceuta', -5.32, 35.68, 'w'], ['Melilla', -2.94, 35.08, 'w'], ['Spain', -4.6, 36.9, 'w'], ['Morocco', -4.4, 34.6, 'w']],
       actors=[em('1f1ea-1f1f8', [-3.6, 37.0], size=90, t0=.4), em('1f1f2-1f1e6', [-5.2, 34.7], size=90, t0=1.0)]),
  dict(id='old', say='Melilla has been Spanish since fourteen ninety-seven. Ceuta was taken by Portugal in fourteen fifteen, and became Spanish in the sixteen hundreds.',
       card='1497', art=A(1, fx='rays', move='in')),
  dict(id='small', say='Together they cover only about thirty-one square kilometres, smaller than Manhattan, but around one hundred and seventy thousand people live there.',
       cam=[-5.32, 35.89, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE], card='31 KM²',
       actors=[act('citizen', [-5.9, 35.6], n=3, cols=3, gap=55, size=100, t0=.3), act('citizen2', [-4.9, 35.55], n=3, cols=3, gap=55, size=100, t0=.7)]),
  dict(id='only', say='They are the only land borders between the European Union and Africa.',
       cam=[-4.2, 35.7, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE, ME], card='ONLY 2'),
  dict(id='fence', say='So both cities are wrapped in tall double fences, watched by cameras day and night.', art=A(2, fx='none', move='out')),
  dict(id='mix', say='Every day, thousands of people cross for work and trade, and the streets mix Spanish, Arab, Jewish and Hindu cultures.', art=A(3, fx='none', move='in')),
  dict(id='claim', say='Morocco says both cities should be Moroccan. Spain says they have been Spanish for centuries.',
       cam=[-4.2, 35.7, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE, ME],
       actors=[act('citizen', [-4.6, 34.85], size=130, pose='point', say='1f1f2-1f1e6'), act('citizen2', [-4.2, 36.75], size=130, pose='point', say='1f1ea-1f1f8', t0=1.2)]),
  dict(id='end', say='Did you know Spain has a land border with Africa? Tell me in the comments.',
       cam=[-4.2, 35.7, 620], hi={'ESP': 'gold', 'MAR': 'blue'}, ring=[CE, ME], actors=[act('tourist', [-4.3, 34.9], size=150, think='1f914')])],
  art=['An old stone fortress with tall walls on a rocky coast, wooden sailing ships in the blue sea below, soldiers in old helmets on the walls',
       'A long tall double metal fence running over green hills down to the sea, small cameras on poles, a white seaside city behind it',
       'A busy sunny market street with whitewashed buildings, a church tower, a mosque minaret and palm trees, cheerful people shopping',
       'A small sunny harbour city on a peninsula, white buildings, a big rocky mountain across the blue water strait'],
  cover=dict(kind='map', cam=[-4.2, 35.8, 600], gold=['ESP'], pale=['MAR'], top='SPAIN IN', big='AFRICA?!', big_col='#FFD60A',
             flags=[['ES', -4.0, 37.0], ['MA', -5.0, 34.6]], arrow=CE, emoji='1f3f0'))


BK = [108.0, 53.5]
S['baikal-deepest-lake'] = dict(big='DEEPEST|LAKE ON EARTH', category='world', title='WHY THIS LAKE HOLDS 1/5 OF EARTH\'S FRESH WATER', mood='curious', beats=[
  dict(id='hook', say='This one lake holds about one fifth of the unfrozen fresh water on Earth.',
       cam=[108.0, 53.5, 1900], lake='Lake Baikal', card='1/5', label=[['Lake Baikal', 108.0, 53.5, 'w']]),
  dict(id='where', say='Lake Baikal sits in Siberia, a long crescent of water about six hundred and thirty kilometres long.',
       cam=[108.0, 53.5, 1200], lake='Lake Baikal', label=[['Lake Baikal', 108.6, 53.9, 'w'], ['Siberia', 100.5, 57.5]], ring=[[108.0, 53.5]]),
  dict(id='deep', say='It is the deepest lake on Earth, more than a mile down.',
       cam=[108.0, 53.5, 900], lake='Lake Baikal', card='1,642 M', label=[['Lake Baikal', 108.6, 53.9, 'w']]),
  dict(id='old', say='It is also one of the oldest, about twenty-five million years old, far older than almost any other lake.',
       cam=[108.0, 53.5, 1500], lake='Lake Baikal', card='25 MILLION YEARS', label=[['Lake Baikal', 108.6, 53.9, 'w']]),
  dict(id='rift', say='Baikal fills a crack in the Earth\'s crust, a rift that is still slowly widening by about two centimetres every year.',
       cam=[108.0, 53.5, 700], lake='Lake Baikal', label=[['Lake Baikal', 108.6, 53.9, 'w']], arrows=[arrow([106.3, 52.9], [105.7, 52.6], bend=0, col='#E07B2A'), arrow([110.0, 54.2], [110.6, 54.5], bend=0, col='#E07B2A')]),
  dict(id='ice', say='In winter the surface freezes into ice more than a metre thick. People even drive on it.', art=A(1, fx='snow', move='in')),
  dict(id='life', say='It is home to over a thousand species found nowhere else, including the nerpa, a freshwater seal.', art=A(2, fx='none', move='out')),
  dict(id='clear', say='The water is so clear that in spring you can see about forty metres down.',
       cam=[108.0, 53.5, 1300], lake='Lake Baikal', card='40 M', label=[['Lake Baikal', 108.6, 53.9, 'w']]),
  dict(id='end', say='Would you walk across a frozen lake that deep? Tell me in the comments.',
       cam=[108.0, 53.5, 1900], lake='Lake Baikal', label=[['Lake Baikal', 108.0, 53.5, 'w']])],
  art=['x', 'y'], cover=None)

def lk(i, say, cam, lake, card=None, **k):
    d = dict(id=i, say=say, cam=cam, lake=lake, label=[[lake.replace('Lago','Lake').replace('Lake Tanganyika', 'Tanganyika'), cam[0] + OFF.get(lake, (.5, .4))[0], cam[1] + OFF.get(lake, (.5, .4))[1], 'w']], **k)
    if card: d['card'] = card
    return d
OFF = {'Lago Titicaca': (0, 1.3), 'Lake Tanganyika': (1.6, 1.6)}
T = [-69.35, -15.85]; Z = [29.8, -6.3]
S['titicaca-highest-lake'] = dict(big='HIGHEST|BIG LAKE', category='world', title='THE BIG LAKE ABOVE THE CLOUDS', mood='curious', beats=[
  lk('hook', 'This huge lake sits higher than any city in the Alps.', T + [1500], 'Lago Titicaca', card='3,812 M'),
  dict(id='air', say='At that height the air holds about one third less oxygen than at sea level.', art=A(2, fx='none', move='in')),
  lk('where', 'Lake Titicaca lies high in the Andes, shared by Peru and Bolivia.', T + [1000], 'Lago Titicaca', ring=[T]),
  dict(id='uros', say='On its waters live the Uros people, on islands they build by hand from floating reeds.', art=A(1, fx='none', move='out')),
  lk('size', 'It covers more than eight thousand square kilometres, so big that waves roll in like at the sea.', T + [700], 'Lago Titicaca', card='8,000 KM2'),
  dict(id='boat', say='They sail between the islands in reed boats, just as their ancestors did.', art=A(1, fx='none', move='in')),
  lk('deep', 'Under the surface it drops almost three hundred metres deep.', T + [800], 'Lago Titicaca', card='280 M'),
  dict(id='end', say='Would you sleep on an island made of reeds? Tell me in the comments.', art=A(2, fx='none', move='out'))],
  art=[], cover=None)
S['tanganyika-longest-lake'] = dict(big='LONGEST|LAKE ON EARTH', category='world', title='THE LONGEST LAKE ON EARTH IS IN AFRICA', mood='curious', beats=[
  lk('hook', 'The longest freshwater lake on Earth is not in America or Asia. It is in Africa.', Z + [2300], 'Lake Tanganyika', card='673 KM'),
  dict(id='shore', say='Lake Tanganyika is a thin ribbon of warm water in the heart of the continent.', art=A(1, fx='none', move='in')),
  lk('deep', 'It is also the second deepest lake on Earth, nearly one and a half kilometres down.', Z + [1100], 'Lake Tanganyika', card='1,470 M'),
  dict(id='boats', say='Fishermen paddle out at dawn in wooden canoes, as people have for centuries.', art=A(3, fx='none', move='out')),
  lk('rift', 'Like Baikal, it fills a crack in the crust, the great African rift, which is slowly tearing the continent apart.', Z + [1800], 'Lake Tanganyika', ring=[[29.5, -6.0]]),
  dict(id='life', say='Its water hosts hundreds of species of colourful cichlid fish found nowhere else.', art=A(2, fx='none', move='in')),
  lk('water', 'Its deep water holds almost no oxygen, so nothing can live below about two hundred metres.', Z + [1300], 'Lake Tanganyika', card='200 M'),
  dict(id='end', say='Did you know a lake could be this long? Tell me in the comments.', art=A(1, fx='none', move='out'))],
  art=[], cover=None)
S['iceland-split-country'] = dict(big='A COUNTRY|SPLIT IN TWO', category='world', title='ICELAND IS SPLITTING IN TWO', mood='curious', beats=[
  dict(id='hook', say='There is a country that is slowly being torn in two.', cam=[-19.0, 64.9, 1500], hi={'ISL': 'blue'}, label=[['Iceland', -19.0, 64.9, 'w']]),
  dict(id='gap', say='At Thingvellir you can stand in the gap between two tectonic plates.', art=A(1, fx='none', move='in')),
  dict(id='plates', say='The North American and Eurasian plates pull apart about two centimetres every year.', cam=[-19.0, 64.9, 800], hi={'ISL': 'blue'}, card='2 CM / YEAR',
       arrows=[arrow([-20.0, 65.0], [-22.6, 65.0], bend=0, col='#E07B2A'), arrow([-18.0, 65.0], [-15.4, 65.0], bend=0, col='#E07B2A')]),
  dict(id='volc', say='That is why Iceland has around thirty active volcanic systems.', art=A(3, fx='none', move='out')),
  dict(id='map2', say='They are lined up along that crack, right through the middle of the island.', cam=[-19.0, 64.9, 900], hi={'ISL': 'blue'}, card='30 VOLCANOES', ring=[[-17.3, 64.4]]),
  dict(id='parl', say='At Thingvellir, in the year nine hundred and thirty, Icelanders founded one of the oldest parliaments in the world.', cam=[-20.0, 64.7, 700], hi={'ISL': 'blue'}, card='930 AD', ring=[[-21.1, 64.26]], label=[['Thingvellir', -21.1, 64.62, 'w']]),
  dict(id='heat', say='Today almost every home there is heated by the hot ground beneath it.', art=A(2, fx='none', move='in')),
  dict(id='end', say='Would you live on top of a crack in the Earth? Tell me in the comments.', art=A(3, fx='none', move='out'))],
  art=[], cover=None)
for n, s in S.items():
    job = dict(big=s.get('big'), min_km=s.get('min_km'), category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=chunk_beats(s['beats']) if '--nocut' not in sys.argv else s['beats'], map_style=MAPSTYLE, title_until=3.0,
               show=dict(NUMS, **EXTRA), art_dir=f'art/{n}', cover=f'covers/short/{n}.jpg' if s.get('cover') else None, rev=s.get('rev', 1))
    json.dump(job, open(f'mapshort/{n}.json', 'w'), indent=1, ensure_ascii=False)
    if '--art' in sys.argv:
        json.dump(dict(model='lightning', width=768, height=1344, seed=71, prompts=[PV + p for p in s['art'] for _ in range(2)]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    if s.get('cover'): json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
