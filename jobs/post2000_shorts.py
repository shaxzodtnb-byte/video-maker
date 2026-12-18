"""Writes the 10 post-2000 Shorts: mapshort/<n>.json, t2i/<n>-art.json and covers/specs/<n>.json.
Facts checked Dec 18 2026 (sources listed in the review doc)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
PRE = 'Cinematic painterly animated film still, highly detailed, dramatic lighting, vertical: '
STYLE = ('. painterly 2D animated documentary illustration, cinematic animated film still, rich textured brushwork, dramatic lighting, '
         'deep navy blue and warm gold palette, atmospheric depth, vertical composition, no text, no letters, no watermark')
EU = ['AUT', 'BEL', 'HRV', 'CYP', 'EST', 'FIN', 'FRA', 'DEU', 'GRC', 'IRL', 'ITA', 'LVA', 'LTU', 'LUX', 'MLT', 'NLD', 'PRT', 'SVK', 'SVN', 'ESP',
      'BGR', 'CZE', 'DNK', 'HUN', 'POL', 'ROU', 'SWE']
EURO12 = ['AUT', 'BEL', 'FIN', 'FRA', 'DEU', 'GRC', 'IRL', 'ITA', 'LUX', 'NLD', 'PRT', 'ESP']
EURO21 = EURO12 + ['SVN', 'CYP', 'MLT', 'SVK', 'EST', 'LVA', 'LTU', 'HRV', 'BGR']
SCH_OLD = ['AUT', 'BEL', 'DNK', 'FIN', 'FRA', 'DEU', 'GRC', 'ITA', 'LUX', 'NLD', 'PRT', 'ESP', 'SWE', 'NOR', 'ISL']
SCH07 = ['CZE', 'EST', 'HUN', 'LVA', 'LTU', 'MLT', 'POL', 'SVK', 'SVN']
EUROPE = [12, 50, 3900]
def hi(isos, c): return {i: c for i in isos}

S = {}
# 1 ---------------------------------------------------------------- euro
S['euro-one-night'] = dict(category='world', title='12 COUNTRIES SWAPPED THEIR MONEY IN ONE NIGHT', mood='curious', beats=[
  dict(id='hook', say='On one single night, twelve countries threw away their money.', cam=EUROPE, hi=hi(EURO12, 'gold'),
       art=dict(img='01.jpg', to=.55, fx='dust', move='in')),
  dict(id='when', say='January first, two thousand and two. Francs, marks, lira and pesetas stopped. Everyone woke up with euros.', card='2002',
       cam=[6, 47, 2600], seq=['FRA', 'DEU', 'ITA', 'ESP'], seq_from=1, seq_color='gold', hi=hi(EURO12, 'gold2'),
       art=dict(img='02.jpg', from_=.6, fx='dust', move='right')),
  dict(id='size', say='Banks had printed about fifteen billion banknotes and fifty-two billion coins. It was the biggest cash switch in history.',
       art=dict(img='03.jpg', fx='dust', move='up')),
  dict(id='coins', say='Here is the trick. One side of every euro coin is the same. The other side is designed by each country.',
       art=dict(img='04.jpg', fx='rays', move='in')),
  dict(id='grow', say='Then more countries joined, one by one.', cam=[18, 50, 3400], hi=hi(EURO12, 'gold2'),
       seq=['SVN', 'SVK', 'EST', 'LTU', 'HRV'], seq_from=0, seq_color='gold'),
  dict(id='bulg', say='On January first, twenty twenty-six, Bulgaria became member number twenty-one.', card='2026', cam=[22, 45, 2200],
       hi=dict(hi(EURO21, 'gold2'), BGR='red'), ring=[[25.3, 42.7]], label=[['Bulgaria', 25.3, 42.4]]),
  dict(id='end', say='Today about three hundred and fifty million people pay with it. Which old currency do you miss?', cam=EUROPE,
       hi=hi(EURO21, 'gold'))],
  art=['A busy European bank vault at night, workers in 2001 stacking crates and shrink-wrapped bricks of new blue and orange banknotes, armored trucks waiting, warm lamps',
       'New Year morning in a snowy European town square, 2002, people in winter coats queuing happily at a cash machine, fireworks smoke in the sky, festive lights',
       'An enormous mountain of shiny gold and silver coins pouring from a minting machine in a coin factory, sparks of light, workers in overalls for scale',
       'Extreme close-up of a single shiny bimetallic coin standing on its edge on a wooden table, a map of Europe faintly engraved, soft golden backlight'],
  cover=dict(kind='map', cam=[11, 48, 3000], red=['BGR'], gold=EURO12, pale=[i for i in EURO21 if i not in EURO12], top='ONE NIGHT.', big='NEW MONEY', big_col='#FFD60A',
             flags=[['DE', 9.5, 51.0], ['FR', 2.3, 46.8], ['IT', 12.5, 42.6], ['BG', 25.3, 42.7]], emoji='1f4b6', arrow=[25.3, 42.7]))
# 2 ---------------------------------------------------------------- schengen
S['schengen-no-borders'] = dict(category='world', title='29 COUNTRIES. ZERO BORDER CHECKS.', mood='curious', beats=[
  dict(id='hook', say='You can drive from Portugal to Finland and never show a passport.', cam=EUROPE, hi=hi(SCH_OLD + SCH07 + ['CHE', 'LIE', 'HRV', 'ROU', 'BGR'], 'blue'),
       line=[[-9.1, 38.7], [-3.7, 40.4], [2.3, 48.9], [13.4, 52.5], [21.0, 52.2], [24.9, 60.2]], art=dict(img='01.jpg', to=.4, fx='dust', move='right')),
  dict(id='what', say='This is the Schengen Area. It began with a few countries in nineteen eighty-five.', cam=[6, 49.5, 900],
       ring=[[6.37, 49.47]], label=[['Schengen', 6.37, 49.2]], hi=hi(['FRA', 'DEU', 'BEL', 'NLD', 'LUX'], 'blue')),
  dict(id='y2007', say='The big jump came in late two thousand and seven. Nine countries joined in one night, and border posts were opened.', card='2007',
       cam=[19, 52, 2600], hi=hi(SCH_OLD, 'gray'), seq=['POL', 'CZE', 'HUN', 'SVK', 'LTU'], seq_from=1, seq_color='blue', keep=False,
       art=dict(img='02.jpg', from_=.55, fx='rays', move='in')),
  dict(id='more', say='Switzerland followed, then Croatia.', cam=[12, 46, 1500], hi=hi(SCH_OLD + SCH07, 'gray'), seq=['CHE', 'HRV'], seq_color='blue'),
  dict(id='last', say='And on January first, twenty twenty-five, Romania and Bulgaria became full members.', card='2025', cam=[25, 44.5, 1500],
       hi=hi(['ROU', 'BGR'], 'gold'), label=[['Romania', 25, 45.9], ['Bulgaria', 25.3, 42.6]], art=dict(img='03.jpg', from_=.5, fx='dust', move='left')),
  dict(id='now', say='Today twenty-nine countries share it. Some still bring back checks for a while, when they say there is a security reason.',
       cam=EUROPE, hi=hi(SCH_OLD + SCH07 + ['CHE', 'LIE', 'HRV', 'ROU', 'BGR'], 'blue'), art=dict(img='04.jpg', from_=.45, fx='none', move='out')),
  dict(id='end', say='Which border would you cross first?', cam=EUROPE, hi=hi(SCH_OLD + SCH07 + ['CHE', 'LIE', 'HRV', 'ROU', 'BGR'], 'blue'))],
  art=['A small red car driving on an empty motorway through green European hills at sunrise, a faded blue road sign with a circle of yellow stars, no border post',
       'Midnight December 2007, crowds with candles and sparklers gathering around an old striped border barrier being lifted, snow, joyful mood',
       'A modern mountain road crossing between two countries at golden hour, an abandoned customs booth overgrown with ivy, trucks passing freely',
       'Travellers with backpacks at a European train station platform, a high-speed train arriving, warm evening light, mixed crowd'],
  cover=dict(kind='map', cam=[14, 50, 3600], blue=SCH_OLD + SCH07 + ['CHE', 'LIE', 'HRV'], red=['ROU', 'BGR'], top='NO PASSPORT', big='29 COUNTRIES', big_col='#FFD60A',
             flags=[['PT', -8, 39.6], ['FI', 26, 62.5], ['RO', 25, 45.8]], emoji='1f6c2', arrow=[25, 44.5], route=[[-9.1, 38.7], [2.3, 48.9], [13.4, 52.5], [24.9, 60.2]]))
# 3 ---------------------------------------------------------------- brexit
S['brexit-four-years'] = dict(category='world', title='HOW THE UK LEFT THE EU', mood='tick', beats=[
  dict(id='hook', say='In twenty sixteen, one vote split a country almost exactly in half.', cam=[-3, 54.5, 1500], hi=dict(GBR='blue'),
       art=dict(img='01.jpg', to=.5, fx='dust', move='in')),
  dict(id='vote', say='On June twenty-third, the United Kingdom voted on its place in the European Union. Leave won, fifty-two to forty-eight.', card='52%',
       cam=[-3, 54.5, 1500], hi=dict(GBR='gold'), art=dict(img='02.jpg', from_=.55, fx='dust', move='up')),
  dict(id='split', say='But the four nations did not agree. England and Wales voted to leave. Scotland and Northern Ireland voted to stay.',
       cam=[-4, 55, 1300], hi=dict(GBR='gold'), parts=[['GBR', [-8.3, 54.0, -5.4, 55.4], 'blue']],
       label=[['Scotland: stay', -4.2, 57.2], ['N. Ireland: stay', -6.7, 54.95], ['England: leave', -0.9, 52.9], ['Wales: leave', -4.3, 52.2]]),
  dict(id='talks', say='Then came almost four years of talks, two prime ministers stepping down, and a fight over one land border in Ireland.',
       cam=[-7, 54.3, 600], hi=dict(GBR='gold', IRL='blue'), ring=[[-7.3, 54.3]], art=dict(img='03.jpg', from_=.5, fx='none', move='left')),
  dict(id='left', say='On January thirty-first, twenty twenty, at eleven at night London time, the UK officially left.', card='2020',
       cam=[4, 51, 3000], hi=dict(hi(EU, 'blue'), GBR='gold'), art=dict(img='04.jpg', from_=.5, fx='rays', move='out')),
  dict(id='end', say='It was the first country ever to leave the EU. Do you think another one ever will?', cam=[4, 51, 3000], hi=dict(hi(EU, 'blue'), GBR='gold'))],
  art=['A long queue of British voters with umbrellas outside a small brick polling station in the rain, 2016, morning light',
       'A tense election-night counting hall, volunteers counting paper ballots on long tables, a large screen glowing, journalists watching',
       'A quiet country road crossing an invisible border in green Irish hills, stone walls, a small bridge, mist, sheep, no signs',
       'The Palace of Westminster and Big Ben at night across the river Thames, a calm crowd with phones lit, cold January air'],
  cover=dict(kind='map', cam=[-1, 53.5, 1900], gold=['GBR'], blue=['IRL', 'FRA', 'BEL', 'NLD', 'DEU', 'DNK', 'ESP', 'PRT', 'LUX'], red=[], top='52% vs 48%', big='SPLIT IN HALF', big_col='#FFD60A',
             flags=[['GB', -1.5, 52.5], ['IE', -8, 53.2], ['FR', 2.3, 47.5]], emoji='1f631', arrow=[-1.5, 52.5]))
# 4 ---------------------------------------------------------------- volcano
S['volcano-grounded-europe'] = dict(category='world', title='THE VOLCANO THAT STOPPED EUROPE', mood='tick', show={'Ay-yah-fyat-lah-yo-kutl': 'Eyjafjallajökull'}, beats=[
  dict(id='hook', say='In April twenty ten, a volcano most people cannot pronounce shut down the sky over Europe.', cam=[-19.6, 63.6, 700],
       hi=dict(ISL='gold'), ring=[[-19.6, 63.63]], art=dict(img='01.jpg', to=.6, fx='embers', move='in', shake=1)),
  dict(id='name', say='Its name is Ay-yah-fyat-lah-yo-kutl. It sits under a glacier in southern Iceland.', cam=[-19.6, 63.8, 500],
       hi=dict(ISL='gold'), ring=[[-19.6, 63.63]], label=[['Iceland', -18.5, 64.9]]),
  dict(id='ash', say='When hot lava met the ice, it blasted fine glass-like ash high into the sky. The wind carried it straight to Europe.',
       cam=[-2, 57, 3600], hi=dict(ISL='gold'), line=[[-19.6, 63.6], [-10, 61], [-3, 57], [4, 53], [12, 52]], art=dict(img='02.jpg', to=.5, fx='smoke', move='up')),
  dict(id='close', say='Ash can stop jet engines. So one country after another closed its airspace.', cam=[8, 53, 3300], card='STOP',
       seq=['GBR', 'IRL', 'NOR', 'DEU', 'FRA', 'POL'], seq_from=1, seq_color='red', art=dict(img='03.jpg', from_=.6, fx='smoke', move='out')),
  dict(id='nums', say='More than one hundred thousand flights were cancelled in about a week. Around ten million passengers were stuck.',
       cam=[8, 53, 3300], hi=hi(['GBR', 'IRL', 'NOR', 'DEU', 'FRA', 'POL', 'NLD', 'BEL', 'DNK', 'SWE', 'FIN', 'CZE', 'AUT', 'CHE'], 'red'),
       art=dict(img='04.jpg', fx='dust', move='right')),
  dict(id='end', say='It was Europe\'s biggest air shutdown since the Second World War. Where would you have been stuck?', cam=[-2, 57, 3600], hi=dict(ISL='gold'))],
  art=['A volcano erupting under a glacier at dusk, a towering dark grey ash plume lit by orange lava and lightning, ice and steam',
       'Huge grey ash cloud drifting over the North Atlantic ocean towards a coastline, view from high altitude, sunbeams through ash',
       'A huge airport departure board showing rows of red cancelled flights, crowds of tired travellers below, dim light',
       'Hundreds of stranded travellers sleeping on camp beds in a giant airport terminal at night, suitcases, quiet blue light'],
  cover=dict(kind='art', img='01.jpg', top='THIS VOLCANO', big='STOPPED EUROPE', big_col='#FF3B30', emoji='1f30b'))
# 5 ---------------------------------------------------------------- montenegro
S['montenegro-55-percent'] = dict(category='world', title='A COUNTRY BORN BY 0.5%', mood='tick', beats=[
  dict(id='hook', say='One of Europe\'s newest countries was born by a tiny margin of votes.', cam=[19.3, 42.8, 420], hi=dict(MNE='gold'),
       art=dict(img='01.jpg', to=.5, fx='dust', move='in')),
  dict(id='union', say='In two thousand and six, Montenegro was still in a union with Serbia. It was called Serbia and Montenegro.', card='2006',
       cam=[20.5, 43.5, 900], hi=dict(MNE='gold', SRB='gray', KOS='gray'), label=[['Montenegro', 19.2, 42.8], ['Serbia', 20.8, 44.2]]),
  dict(id='rule', say='A vote on independence was set for May twenty-first. But the EU set a hard rule. Yes needed at least fifty-five percent.',
       cam=[19.3, 42.8, 420], hi=dict(MNE='gold'), art=dict(img='02.jpg', fx='dust', move='up')),
  dict(id='result', say='The result was fifty-five point five percent. Only about two thousand three hundred votes above the line.', card='55.5%',
       cam=[19.3, 42.8, 420], hi=dict(MNE='gold'), art=dict(img='03.jpg', from_=.55, fx='rays', move='in')),
  dict(id='free', say='On June third, Montenegro declared independence. Serbia accepted the result.', cam=[19.3, 42.8, 420],
       hi=dict(MNE='gold'), ring=[[19.26, 42.44]], label=[['Podgorica', 19.26, 42.25]], art=dict(img='04.jpg', to=.55, fx='rays', move='out')),
  dict(id='end', say='A country of about six hundred thousand people, born by half a percent. Did you know that?', cam=[16, 45, 1700], hi=dict(MNE='gold'))],
  art=['Dramatic Bay of Kotor at sunrise, steep mountains plunging into a calm fjord-like bay, a small old stone town with red roofs',
       'People in a small mountain town queuing to vote at a school polling station, ballot box with a seal, 2006, sunny morning',
       'Night celebration in a city square, crowds waving red flags with a golden double-headed eagle emblem, car horns, fireworks',
       'Mountains of Montenegro at dawn, a lone figure on a rocky peak looking over the misty Durmitor range, golden light'],
  cover=dict(kind='map', cam=[19.5, 43.2, 700], pale=['SRB', 'KOS', 'BIH', 'HRV', 'ALB'], red=['MNE'], top='BORN BY', big='0.5%', big_col='#FFD60A',
             flags=[['ME', 19.3, 42.8]], emoji='1f92f', arrow=[19.3, 42.7]))
# 6 ---------------------------------------------------------------- germany nuclear
S['germany-nuclear-off'] = dict(category='technology', title='WHY GERMANY TURNED OFF ALL ITS NUCLEAR POWER', mood='tick', beats=[
  dict(id='hook', say='Germany had seventeen working nuclear reactors. Then it switched every single one off.', cam=[10.4, 51.2, 1000], hi=dict(DEU='blue'),
       art=dict(img='01.jpg', to=.5, fx='smoke', move='in')),
  dict(id='fuku', say='It started far away. In March twenty eleven, a tsunami hit the Fukushima plant in Japan.', card='2011',
       cam=[141, 37.4, 1400], hi=dict(JPN='red'), ring=[[141.03, 37.42]], art=dict(img='02.jpg', from_=.5, fx='smoke', move='left', shake=1)),
  dict(id='decide', say='Within months, Germany decided to leave nuclear power for good. Eight reactors closed almost right away.',
       cam=[10.4, 51.2, 1000], hi=dict(DEU='gold')),
  dict(id='last', say='The last three, Isar two, Emsland and Neckarwestheim two, shut down on April fifteenth, twenty twenty-three.', card='2023',
       cam=[10.4, 51.2, 1000], hi=dict(DEU='gold'), ring=[[12.29, 48.6], [7.32, 52.47], [9.18, 49.04]],
       label=[['Isar 2', 12.29, 48.3], ['Emsland', 7.32, 52.75], ['Neckarwestheim 2', 9.18, 48.75]], art=dict(img='03.jpg', from_=.6, fx='none', move='out')),
  dict(id='debate', say='Supporters said it removed a long-term risk. Critics said Germany kept burning more coal for longer. The debate is still going.',
       art=dict(img='04.jpg', fx='smoke', move='right')),
  dict(id='end', say='Was it the right call? Tell me in the comments.', cam=[10.4, 51.2, 1000], hi=dict(DEU='blue'))],
  art=['A nuclear power plant with two huge concrete cooling towers releasing white steam at dusk over German farmland, calm river',
       'A massive dark ocean wave rushing toward a coastal industrial plant at night, storm clouds, dramatic and ominous, no people',
       'Inside a nuclear control room, an engineer reaching for a big switch on a panel with many dials, lights going dark, solemn',
       'Split scene: wind turbines on a green hill on the left and a smoking coal power station on the right under a hazy sky'],
  cover=dict(kind='art', img='01.jpg', top='GERMANY TURNED', big='IT ALL OFF', big_col='#FF3B30', emoji='1f50c'))
# 7 ---------------------------------------------------------------- iberian blackout
S['iberia-blackout'] = dict(category='technology', title='THE DAY SPAIN AND PORTUGAL WENT DARK', mood='tick', beats=[
  dict(id='hook', say='On April twenty-eighth, twenty twenty-five, two whole countries lost power in seconds.', cam=[-4, 40, 1500],
       hi=dict(ESP='red', PRT='red'), art=dict(img='01.jpg', to=.5, fx='dust', move='in')),
  dict(id='time', say='At twelve thirty-three in the afternoon, the grid of Spain and Portugal collapsed. More than fifty million people were cut off.', card='12:33',
       cam=[-4, 40, 1500], hi=dict(ESP='red', PRT='red'), art=dict(img='02.jpg', from_=.55, fx='dust', move='right')),
  dict(id='chaos', say='Trains stopped in tunnels. Traffic lights went dead. Phones and card payments stopped working.',
       art=dict(img='03.jpg', fx='none', move='up')),
  dict(id='back', say='Portugal was fully back after about twelve hours. Spain\'s grid after about fifteen.', cam=[-4, 40, 1500],
       seq=['PRT', 'ESP'], seq_color='gold', art=dict(img='04.jpg', from_=.6, fx='rays', move='out')),
  dict(id='why', say='So what happened? Europe\'s grid experts found no single cause. Voltage rose out of control, and power plants tripped off one after another.',
       cam=[-4, 40, 1500], hi=dict(ESP='gold', PRT='gold')),
  dict(id='end', say='Investigators found no sign of a cyberattack. Could your city survive a day with no power?', cam=[2, 45, 2600], hi=dict(ESP='blue', PRT='blue'))],
  art=['A sunny Spanish city street at midday suddenly without power, dead traffic lights, people stepping out of shops looking up, confused',
       'An electrical substation with tall transmission towers and sparks, power lines going dark against a bright blue sky',
       'A modern train stopped in a dim tunnel, passengers walking along the tracks with phone flashlights, calm but tense',
       'Night over a Mediterranean city as neighbourhoods light up again one after another, view from a hill, warm windows returning'],
  cover=dict(kind='map', cam=[-4, 40.5, 1500], red=['ESP', 'PRT'], pale=['FRA', 'AND', 'MAR'], dark=True, top='50 MILLION', big='NO POWER', big_col='#FFD60A',
             flags=[['ES', -3.7, 40.4], ['PT', -8.2, 39.6]], emoji='1f50c', arrow=[-3.7, 40.0]))
# 8 ---------------------------------------------------------------- notre-dame
S['notre-dame-rebuilt'] = dict(category='history', title='HOW NOTRE-DAME CAME BACK', mood='tick', beats=[
  dict(id='hook', say='In April twenty nineteen, the whole world watched the most famous church in Paris burn.', cam=[2.35, 47.5, 1100],
       hi=dict(FRA='gold'), ring=[[2.35, 48.853]], art=dict(img='01.jpg', to=.55, fx='embers', move='in', shake=1)),
  dict(id='fire', say='The fire started in the roof on the evening of April fifteenth. Its spire fell into the flames.', card='2019',
       art=dict(img='02.jpg', fx='embers', move='up', shake=1)),
  dict(id='saved', say='Firefighters saved the two great towers and most of the treasures. Investigators believe it was an accident.',
       art=dict(img='03.jpg', fx='smoke', move='out')),
  dict(id='rebuild', say='Then the rebuild began. Donors gave more than eight hundred million euros. Carpenters cut oak beams by hand, like in the Middle Ages.',
       art=dict(img='04.jpg', fx='dust', move='right')),
  dict(id='open', say='On December seventh, twenty twenty-four, after just over five years, Notre-Dame opened its doors again.', card='2024',
       art=dict(img='05.jpg', fx='rays', move='in')),
  dict(id='end', say='It took nearly two centuries to build, and five years to bring back. Would you visit?', cam=[2.35, 47.5, 1100], hi=dict(FRA='gold'),
       ring=[[2.35, 48.853]], label=[['Paris', 2.35, 48.6]])],
  art=['Notre-Dame de Paris cathedral, two square bell towers on the west front, at dusk with flames and orange smoke rising from its roof behind the towers, crowds watching from a bridge over the Seine',
       'The slender Gothic spire of Notre-Dame de Paris on fire and breaking apart above the burning roof, glowing embers falling, dark smoky sky',
       'Firefighters spraying water at night, the two square stone towers of Notre-Dame de Paris standing in smoke, blue light',
       'Medieval-style carpenters shaping huge oak beams with axes in a sunny workshop, wood chips flying, a Gothic cathedral visible behind',
       'A restored bright Gothic cathedral interior in pale golden stone, sunlight through stained glass rose window, crowds entering in awe'],
  cover=dict(kind='art', img='01.jpg', top='BURNED IN 2019', big='BACK IN 5 YEARS', big_col='#FFD60A', emoji='1f525'))
# 9 ---------------------------------------------------------------- higgs
S['cern-higgs'] = dict(category='technology', title='THE 27 KM MACHINE UNDER TWO COUNTRIES', mood='curious', beats=[
  dict(id='hook', say='Under the border of France and Switzerland, there is a ring of tunnel twenty-seven kilometres long.', cam=[6.6, 46.5, 450],
       hi=dict(FRA='blue', CHE='gold'), ring=[[6.05, 46.24]], label=[['Geneva', 6.14, 46.2]], art=dict(img='01.jpg', from_=.5, fx='dust', move='in')),
  dict(id='what', say='It is the Large Hadron Collider at CERN. It smashes tiny particles together at nearly the speed of light.',
       art=dict(img='02.jpg', fx='rays', move='up')),
  dict(id='hunt', say='Scientists were hunting for one thing. A particle predicted back in nineteen sixty-four, but never seen.',
       art=dict(img='03.jpg', fx='dust', move='right')),
  dict(id='found', say='On July fourth, twenty twelve, CERN announced it. They had found the Higgs boson.', card='2012',
       art=dict(img='04.jpg', fx='rays', move='in')),
  dict(id='why', say='It helps explain why the tiniest building blocks of everything have mass. Without that, there would be no atoms, and no us.',
       art=dict(img='02.jpg', fx='dust', move='out')),
  dict(id='end', say='Peter Higgs waited forty-eight years to see it, and won the Nobel Prize a year later. What should science hunt next?',
       cam=[6.6, 46.5, 450], hi=dict(FRA='blue', CHE='gold'), ring=[[6.05, 46.24]])],
  art=['Cross-section of a huge circular underground tunnel beneath green fields, mountains and a lake, a glowing blue ring of light in the tunnel',
       'Inside a gigantic particle detector, a cathedral-like machine of metal rings, cables and magnets, tiny engineer for scale, blue and gold light',
       'An older scientist with white hair at a chalkboard covered with equations, 1960s office, pipe smoke, warm lamp',
       'A packed lecture hall of cheering scientists giving a standing ovation, a big screen glowing with colourful particle collision tracks'],
  cover=dict(kind='art', img='02.jpg', top='27 KM MACHINE', big='FOUND IT', big_col='#FFD60A', emoji='1f92f'))
# 10 --------------------------------------------------------------- gotthard
S['gotthard-tunnel'] = dict(category='technology', title='THE LONGEST RAIL TUNNEL ON EARTH', mood='curious', beats=[
  dict(id='hook', say='Two thousand three hundred metres of mountain sit on top of this train.', cam=[8.8, 46.6, 160], hi=dict(CHE='gold'),
       art=dict(img='01.jpg', to=.6, fx='dust', move='down')),
  dict(id='where', say='It is the Gotthard Base Tunnel, straight through the Swiss Alps. It is fifty-seven kilometres long.', cam=[8.8, 46.6, 220],
       hi=dict(CHE='gold'), line=[[8.67, 46.88], [8.95, 46.36]], label=[['Erstfeld', 8.67, 46.95], ['Bodio', 8.95, 46.3]]),
  dict(id='build', say='Building it took seventeen years. Machines dug out about twenty-eight million tonnes of rock. Inside, the rock was as hot as forty-five degrees Celsius.',
       art=dict(img='02.jpg', fx='dust', move='in', shake=1)),
  dict(id='break', say='In twenty ten, the last wall of rock broke through, and workers cheered underground.', card='2010',
       art=dict(img='03.jpg', fx='dust', move='out')),
  dict(id='open', say='It opened on June first, twenty sixteen, and became the longest railway tunnel in the world.', card='2016',
       cam=[9.5, 46.5, 600], hi=dict(CHE='gold', ITA='blue', DEU='blue'), line=[[8.54, 47.37], [8.67, 46.88], [8.95, 46.36], [9.19, 45.46]],
       label=[['Zurich', 8.54, 47.55], ['Milan', 9.19, 45.3]], art=dict(img='04.jpg', to=.45, fx='none', move='right')),
  dict(id='end', say='Now trains between Zurich and Milan run under the Alps instead of over them. Would you ride it?', cam=[9.5, 46.5, 600],
       hi=dict(CHE='gold'), line=[[8.54, 47.37], [8.67, 46.88], [8.95, 46.36], [9.19, 45.46]])],
  art=['Cutaway view of a snowy Alpine mountain showing a tiny glowing train deep inside a tunnel at its base, huge rock mass above',
       'A gigantic tunnel boring machine with a rotating cutting head inside a rock tunnel, workers in orange helmets, dust and lights',
       'Miners in helmets cheering as a drill breaks through the last wall of rock in a tunnel, dust cloud, flags, flash of light',
       'A sleek red passenger train exiting a tunnel portal at the foot of snowy Alps, green valley, morning sun'],
  cover=dict(kind='art', img='01.jpg', top='57 KM UNDER', big='THE ALPS', big_col='#FFD60A', emoji='1f686'))

from nums import NUMS
os.makedirs('covers/specs', exist_ok=True)
for n, s in S.items():
    for b in s['beats']:
        a = b.get('art')
        if isinstance(a, dict) and 'from_' in a: a['from'] = a.pop('from_')
    job = dict(category=s['category'], title=s['title'], voice='am_michael', speed=1.0, mood=s['mood'], beats=s['beats'],
               show=dict(NUMS, **s.get('show', {})), art_dir=f'art/{n}', cover=f'covers/short/{n}.jpg', rev=3)
    json.dump(job, open(f'mapshort/{n}.json', 'w'), indent=1, ensure_ascii=False)
    json.dump(dict(model='lightning', width=768, height=1344, seed=11, prompts=[PRE + p for p in s['art']]), open(f'sdgen/{n}-art.json', 'w'), indent=1)
    json.dump(dict(s['cover'], name=n), open(f'covers/specs/{n}.json', 'w'), indent=1)
    print(n, sum(len(b['say'].split()) for b in s['beats']), 'words')
