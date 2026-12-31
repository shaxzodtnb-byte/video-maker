from base import *
def timeline(t,s,d):
    """vertical: pyramid, Cleopatra, you. s runs from the sentence 'The pyramid went up'"""
    im=X.bgnavy(t);s=t-A(2);x=300;Y=lambda y:440+(y+2560)/(2026+2560)*760;line_(im,(x,Y(-2560)),(x,lerp(Y(-2560),Y(2026),ease(s/1.2))),(150,168,205),10)
    q=[T2(2),T2(3)+.1,T2(5)-.1]
    for (yr,n,sub),o in zip(((-2560,'GREAT PYRAMID','c. 2560 BC'),(-69,'CLEOPATRA','born 69 BC'),(2026,'YOU','today')),q):
        if s<o:continue
        u=back((s-o)/.35);cv2.circle(im,(x,int(Y(yr))),int(24*u),GOLD,-1,cv2.LINE_AA);put(im,txt(n,64,WHITE,5),x+60-36,Y(yr)-22,1,min(1,u),'lm');put(im,txt(sub,46,GOLD,4,SB),x+60-30,Y(yr)+44,1,min(1,u),'lm')
    X.pyr(im,150,Y(-2560)+50,200,130,ease((s-q[0])/.6))
    for a,b,l,o,c in((-2560,-69,'2,490 YEARS',T2(4)+.2,(255,120,96)),(-69,2026,'2,095 YEARS',T2(6),(110,214,140))):
        u=ease((s-o)/.5)
        if u<=0:continue
        y0,y1=Y(a)+100,Y(b)-(78 if b<0 else 78);ym=(y0+y1)/2;h=(y1-y0)/2*u;xx=x+20
        line_(im,(x,ym-h),(x,ym+h),c,18);put(im,txt(l,86,c,7),x+60-44,ym,.7+.3*back(u),u,'lm')
    return im
T2=lambda i:A(i)-A(2)
def vcart(t,s,d,wipe):
    """a name ring cut in stone; wipe(s)->0..1 chisels the signs away from the top"""
    im=X.bgstone(s,3);R=np.zeros((H,W),np.uint8);cv2.rectangle(R,(380,480),(700,1130),255,-1)
    for y in(480,1130):cv2.circle(R,(540,y),160,255,-1)
    I=cv2.erode(R,np.ones((45,45),np.uint8));ring=cv2.GaussianBlur(cv2.subtract(R,I),(0,0),1.2);mv=lambda m,k:cv2.warpAffine(m,np.float32([[1,0,k],[0,1,k]]),(W,H));over(im,(255,236,196),cv2.multiply(cv2.subtract(mv(ring,5),ring),.8));over(im,(84,54,28),cv2.multiply(ring,.8));k=wipe(s);cv2.rectangle(im,(360,1300),(720,1318),(84,54,28),-1)
    for i,(gl,y) in enumerate((('sun',470),('reed',640),('water',800),('owl',950),('mouth',1110))):
        q=k*5-i
        if q<1:
            before=im.copy();X.carve(im,gl,540,y,190,1)
            if q>0:im[int(y-120):int(y-120+240*q)]=before[int(y-120):int(y-120+240*q)]
    if 0<k<1:
        r=np.random.RandomState(int(t*30));y=350+880*k
        for _ in range(34):cv2.circle(im,(int(540+r.randn()*90),int(y+abs(r.randn())*70)),r.randint(3,12),(236,212,170),-1,cv2.LINE_AA)
    return im
def glyphrow(t,s,d):
    im=X.bgstone(s,5,(196,164,112),.92)
    for i,gl in enumerate(('bird','snake','hand','eye','owl','ankh')):X.carve(im,gl,300+480*(i%2),520+300*(i//2),270,(s-.18*i)/.3,max(0,1-(s-.18*i-.2)/.8)*.8 if s>.18*i else 0)
    return im
def awake(t,s,d):
    im=X.bgstone(s,3,(196,164,112),.7)
    for i,gl in enumerate(('reed','owl','water','ankh','mouth','bird')):X.carve(im,gl,300+480*(i%2),520+300*(i//2),270,1,.25+1.1*ease((s-.16*i)/.3)*(.8+.2*math.sin(t*5+i)))
    return im
def years(t,s,d):
    im=pic('ai_night',clamp(s/d),(.55,.5),(.5,.5),(1.0,1.12));im=flakes(cv2.multiply(im,(.8,.8,.8,0)),t,'star',60);put(im,txt(f'{int(1400*ease(s/1.6)):,}',250,GOLD,9),W/2,640);put(im,txt('YEARS OF SILENCE',78,WHITE,6),W/2,800);return im
SFX=[]
n=NAME
if n=='cleo':
    MUS=[[0,'curious'],[A(7),'deep'],[A(9),'hope']]
    sh(0,0,P('cleoP',(.5,.5),(.42,.4),(1.0,1.1)))
    sh(0,.52,P('giza',(.42,.54),(.5,.5),(1.0,1.1)),L('THE GREAT PYRAMID',None,.05))
    sh(1,0,P('sphinx',(.62,.68),(.5,.5),(1.0,1.12)))
    sh(2,0,timeline)
    sh(2,.52,P('ai_build',(.45,.55),(.5,.5),(1.0,1.14)))
    sh(3,0,timeline)
    sh(3,.55,P('cleorel',(.42,.36),(.45,.42),(1.0,1.14)))
    sh(4,0,timeline)
    sh(5,0,P('night',(.55,.5),(.5,.55),(1.05,1.2),fx='star'))
    sh(5,.75,timeline)
    SHOTS.append([A(6,1)+.12,P('pharosP',z=(1.0,1.1)),(L('ALEXANDRIA','her city, as an artist imagined it'),)])
    sh(7,.5,P('khufu',(.55,.45),(.45,.45),(1.0,1.15)))
    sh(8,0,card('gizaold',(960,820),(.5,.5),(.5,.5),(1.0,1.12)))
    sh(8,.55,P('blocks',(.4,.55),(.4,.5),(1.05,1.2)),B('400 YEARS','OF TRAVEL STORIES',.05))
    sh(9,0,M((31,30,3300,56,-26),(31,27.4,2300,50,8),one),L('ANCIENT EGYPT',None,.2))
    sh(10,0,P('hyp',(.42,.5),(.5,.4),(1.0,1.12),dark=.75),B('3,000','YEARS OF KINGS',.05,size=260))
    sh(10,.42,P('felucca',(.42,.46),(.45,.5),(1.0,1.12)),L('ONE RIVER',None,.0))
    sh(10,.62,P('hwall',(.4,.6),(.45,.5),(1.05,1.2),par=.5),L('THE SAME SYMBOLS',None,.0))
    sh(11,0,P('dend',(.45,.55),(.5,.5),(1.0,1.12)))
    sh(12,-.1,P('cleoP',(.5,.5),(.4,.42),(1.12,1.0)))
if n=='merer':
    MUS=[[0,'curious'],[A(4),'warm'],[A(8),'hope']]
    sh(0,0,P('khufu',(.58,.48),(.45,.45),(1.0,1.15)))
    sh(0,.62,P('merer3',(.44,.5),(.4,.5),(1.1,1.25),par=.4),B('A DIARY',None,.02))
    sh(1,0,P('scribeP',(.5,.5),(.5,.5),(1.0,1.1)))
    sh(2,0,M((31.7,29.6,1150,50,-14),(32.3,28.95,780,46,8),None,[pin('giza','GIZA',.3,WHITE),pin('jarf','WADI AL-JARF',1.7,GOLD,-110)]),L('2013',None,.1))
    sh(2,.52,P('redsea',(.1,.18),(.3,.32),(1.25,1.4)),L('THE RED SEA',None,.05))
    sh(3,0,card('merer5',(1000,800),(.5,.5),(.42,.45),(1.12,1.3),par=.3),L('THE OLDEST PAPYRI','a later papyrus is shown here',.1))
    sh(3,.55,P('merer3',(.5,.62),(.3,.55),(1.35,1.45),par=.4))
    sh(4,0,P('scribeP',(.5,.5),(.42,.44),(1.2,1.08)),L('A WORK DIARY',None,.1))
    sh(5,0,card('boatm1',(1000,700),(.5,.5),(.5,.5),(1.0,1.12)),L('MERER','leader of the crew',.4))
    sh(6,0,card('boatm',(1000,680),(.45,.5),(.5,.5),(1.0,1.14),rot=-1.4),L('40 BOATMEN','ancient model of rowers',.3))
    sh(7,0,P('ostr',(.45,.55),(.5,.5),(1.0,1.15),par=.6),L('DAY AFTER DAY',None,.1))
    sh(8,0,M((31.4,29.75,470,54,-12),(31.2,29.95,380,50,4),None,[pin('tura','TURA',.2,WHITE,-120),pin('giza','GIZA',A(9)-A(8)+.5)],[([(31.29,29.93),(31.24,29.90),(31.22,29.97),(31.13,29.98)],A(9)-A(8),1.0,(255,250,235))]),L('WHITE LIMESTONE',None,.1))
    sh(10,0,P('ai_boat',(.3,.42),(.5,.5),(1.0,1.12)))
    sh(11,0,P('khufusP',(.5,.5),(.5,.48),(1.0,1.1)),L('KING KHUFU',None,.5))
    sh(12,0,P('sphinx',(.66,.6),(.5,.5),(1.05,1.2),dark=.65),B('NO MAGIC',None,.0,y=960,col=WHITE))
    sh(13,0,P('blocks',(.55,.45),(.4,.5),(1.05,1.2),dark=.65),B('NO MACHINE',None,.0,col=WHITE))
    sh(14,0,card('barque',(1000,750),(.5,.5),(.5,.5),(1.0,1.1)),L('A REAL BOAT',"King Khufu's own, found at Giza",.0))
    sh(14,.5,P('scribeP',(.5,.5),(.5,.5),(1.0,1.08)),L('VERY GOOD NOTES',None,.2))
if n=='hats':
    MUS=[[0,'deep'],[A(2),'curious'],[A(6),'warm'],[A(8)-.2,'deep'],[A(10),'hope']];SFX=[(A(9)+.6,'scrape',.35)]
    sh(0,0,P('hats9P',(.5,.5),(.45,.42),(1.0,1.12)))
    sh(1,0,P('hats6',(.6,.56),(.6,.58),(1.12,1.2)))
    sh(2,0,P('hatsP',(.5,.5),(.45,.45),(1.0,1.08)),L('HATSHEPSUT',None,.3))
    sh(3,0,card('relking',(1000,700),(.5,.5),(.5,.5),(1.0,1.14)),L('c. 1479 BC',None,.05))
    sh(3,.33,P('hyp9',(.45,.5),(.5,.5),(1.0,1.14)))
    sh(3,.66,P('hats10P',(.5,.5),(.5,.5),(1.0,1.04)))
    sh(4,0,P('hats5P',(.5,.5),(.45,.45),(1.0,1.08)),L('KING',None,.6))
    sh(5,0,P('hats5P',(.5,.5),(.5,.56),(1.3,1.7)))
    sh(6,0,P('dbahri',(.5,.56),(.55,.5),(1.0,1.12)),L('HER TEMPLE','Deir el-Bahari',.1))
    sh(6,.55,P('obel',(.5,.5),(.65,.35),(1.05,1.12)))
    sh(7,0,M((33.8,23.2,2700,58,-10),(36.2,20.6,2900,56,8),None,[(39.2,17.0,'PUNT?',1.0,GOLD,110)],[([(32.7,26),(34.2,26),(36,23.7),(38.2,20.2),(39.6,17.4)],.1,1.3,(255,206,84))]))
    sh(7,.5,card('punt',(1000,760),(.4,.6),(.5,.5),(1.05,1.15)),L('31 LIVING TREES',None,.1))
    sh(8,0,P('dbahri6',(.35,.5),(.5,.45),(1.05,1.2)))
    sh(8,.5,P('ai_chisel',(.5,.58),(.5,.5),(1.0,1.15)))
    sh(9,0,lambda t,s,d:vcart(t,s,d,lambda s:ease((s-.5)/2.1)))
    sh(10,0,card('obelname',(1000,780),(.5,.5),(.5,.5),(1.0,1.12)),L('THEY MISSED THIS ONE','her name on her obelisk',.05))
    sh(11,0,P('hatsP',(.5,.5),(.45,.45),(1.08,1.0)),L('HATSHEPSUT',None,.3))
if n=='tut':
    MUS=[[0,'curious'],[A(3),'deep'],[A(6)-.2,'tick'],[A(9),'hope']]
    sh(0,0,P('mask8P',(.5,.5),(.5,.48),(1.0,1.08)),L('THE FORGOTTEN KING',None,.1))
    sh(1,0,P('ai_boy',(.5,.5),(.5,.5),(1.0,1.14)),L('8 OR 9 YEARS OLD',None,.7))
    sh(2,0,P('tut10',(.35,.42),(.5,.5),(1.0,1.12)))
    sh(3,0,card('kinglist',(1000,810),(.45,.55),(.5,.5),(1.05,1.2),par=.4),L('LEFT OFF THE LIST','an ancient list of kings',.3))
    sh(4,0,P('kings4',(.5,.45),(.5,.5),(1.0,1.12)),L('VALLEY OF THE KINGS',None,.1))
    sh(4,.55,P('kings0',(.35,.5),(.5,.5),(1.0,1.15)))
    sh(5,0,P('mask6P',(.5,.5),(.4,.4),(1.0,1.12)))
    sh(6,0,card('carter10',(1000,810),(.55,.5),(.5,.5),(1.0,1.14)),L('NOVEMBER 1922',"Howard Carter's team",.1))
    sh(6,.5,P('tut0',(.45,.4),(.5,.5),(1.0,1.15)),L('THE TOMB ENTRANCE',None,.2))
    sh(7,0,P('tut9',(.5,.52),(.55,.55),(1.0,1.2)))
    sh(8,0,P('tut8',(.5,.5),(.5,.45),(1.0,1.12)))
    sh(9,0,card('carter5',(1000,720),(.55,.48),(.5,.5),(1.0,1.15),rot=-1.4),L('5,000+ OBJECTS',None,.6))
    sh(9,.6,P('mask5P',(.5,.5),(.4,.4),(1.0,1.12)))
    sh(10,0,P('mask8P',(.5,.5),(.5,.5),(1.08,1.0)),L('TUTANKHAMUN',None,.35))
    sh(11,0,P('tut11',(.4,.5),(.5,.5),(1.0,1.14)))
    sh(11,.5,P('mask8P',(.5,.5),(.42,.5),(1.3,1.0)))
if n=='strike':
    MUS=[[0,'tick'],[A(1),'warm'],[A(4)-.1,'deep'],[A(5),'tick'],[A(8),'hope']]
    sh(0,0,P('ramtomb',(.5,.5),(.45,.5),(1.0,1.18)),L("THE PHARAOHS' TOMBS",None,.1))
    sh(0,.55,P('ai_strike',(.38,.46),(1,1),(1.28,1.36)),B('ON STRIKE','3,000+ YEARS AGO',.3,y=430))
    sh(1,0,P('artists6',(.4,.55),(.5,.5),(1.0,1.14)),L('THEIR VILLAGE','Deir el-Medina',.1))
    sh(1,.52,P('artists4',(.45,.55),(.5,.5),(1.0,1.12)))
    sh(2,0,P('nefertq',(.5,.5),(.4,.4),(1.0,1.15)))
    sh(3,0,card('granary',(1000,800),(.5,.5),(.5,.5),(1.0,1.15)),L('PAID IN GRAIN','ancient model of a granary',.05))
    sh(4,0,P('ai_grain',(.35,.38),(.5,.5),(1.0,1.15)))
    sh(5,0,P('ramtomb8',(.5,.5),(.5,.5),(1.15,1.0)))
    sh(5,.5,P('habu',(.35,.5),(.5,.5),(1.0,1.14)),L('BESIDE THE TEMPLES',None,.2))
    sh(6,0,card('strike',(1000,640),(.35,.5),(.5,.5),(1.05,1.25),par=.2),L('THE COMPLAINT',None,.1))
    sh(7,0,P('ostr',(.5,.5),(.5,.5),(1.05,1.12),dark=.6),B('"HUNGRY"',None,.0))
    sh(8,-.1,P('ai_grain2',(.42,.45),(.5,.5),(1.0,1.15)),L('PAID',None,.9,(150,240,170)))
    sh(10,0,P('col5',(.4,.55),(.5,.5),(1.0,1.14)),L('LATE AGAIN',None,.1,(255,110,90)))
    sh(11,0,P('ai_strike',(.3,.4),(1,1),(1.4,1.3)),L('ONE OF THE FIRST STRIKES',None,.2))
    sh(12,0,P('strike',(.3,.42),(.5,.5),(1.1,1.25),par=.3),L('THE STRIKE PAPYRUS','Museo Egizio, Turin',.1))
    sh(12,.6,P('ramtomb',(.5,.5),(.5,.45),(1.2,1.05)))
if n=='last':
    MUS=[[0,'night'],[A(2),'curious'],[A(6)-.1,'none'],[A(8)-.2,'curious'],[A(11)-.2,'hope']];SFX=[(A(6),'wind',1.),(A(7),'wind',.8),(A(11)+.2,'ding',.5)]
    sh(0,0,P('esmet',(.45,.52),(.45,.45),(1.0,1.2),par=.6))
    sh(0,.6,P('philwall',(.45,.55),(.5,.45),(1.0,1.12)))
    sh(1,0,cal)
    sh(2,0,P('ayt',(.4,.5),(.6,.55),(1.0,1.15),dark=.75),B('3,000','YEARS',.1,size=260))
    sh(2,.5,glyphrow)
    sh(3,0,P('philin',(.5,.5),(.45,.55),(1.0,1.14)),L('ONE BY ONE',None,.1))
    sh(4,0,M((32.5,26.4,1500,52,-16),(32.86,24.5,640,48,6),None,[pin('philae','PHILAE',.7)]))
    sh(4,.45,card('philold',(1000,740),(.45,.55),(.5,.5),(1.0,1.15)),L('THE ISLAND TEMPLE',None,.05))
    sh(4,.75,P('esmet',(.5,.45),(.4,.4),(1.5,1.3),par=.6))
    sh(5,0,P('philae',(.35,.45),(.5,.5),(1.0,1.12)),L('"FOR ALL TIME','AND ETERNITY"',.9))
    sh(6,0,P('sunset',(.5,.55),(.5,.5),(1.0,1.12),fx=None))
    sh(7,0,years)
    sh(7,.55,P('philrob',(.45,.55),(.5,.5),(1.0,1.12)))
    sh(8,0,M((31,30.2,1000,52,-10),(30.6,31.0,620,48,6),None,[pin('rosetta','ROSETTA',1.4)]),L('1799',None,.2))
    sh(8,.52,P('ros8',(.45,.5),(.45,.45),(1.0,1.12),par=.4),L('THE ROSETTA STONE',None,.2))
    sh(9,0,P('rosbwP',(.5,.5),(.42,.45),(1.0,1.1),par=.3),L('THREE SCRIPTS','hieroglyphs, everyday Egyptian, Greek',.2))
    sh(10,0,P('champP',(.45,.45),(.45,.45),(1.0,1.08)),L('CHAMPOLLION','read it in 1822',.4))
    sh(11,0,awake)
main(globals())
