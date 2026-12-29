"""sound of the Blender test (run from roblox/long): python3 ../blender/snd.py vo.wav out.wav"""
import sys
s=open('snd.py').read();exec(s[:s.index('sec(0,a(')]);k=s.index('# ---- reverb + mix');exec(s[s.index('# ---- effects'):k]);exec(s[k:s.index("v,sr=sf.read('out/voice.wav')")])
Z=int(5.5*SR);mus[:]=0;send[:]=0;fx=np.zeros((2,N),np.float32)
sec(0,4.3,92,[C_,Am,F_],dict(bells=.8,pad=.9,mar=.5,bass=.4),M);sec(4.35,5.5,80,[Am],dict(dark=.9,pad=.6))
m=(mus+verb(send)*.75)[:,:Z]
# giant's breath + wind + camera dive
x=X(5.5)[:Z];br=lp(noise(5.5)[:Z],420)*np.clip(np.sin(x*1.5),0,1)*.5;w=whoosh(2.6,200,1500,.6);d=np.zeros(Z,np.float32);q=int(.9*SR);d[q:q+len(w)]=w[:Z-q]*.35
v,_=sf.read(sys.argv[1]);v=resample_poly(v,2,1).astype(np.float32)[:Z];v=np.pad(v,(0,Z-len(v)));v=hp(v,70);v=v+.25*hp(v,3500)
e=np.convolve(np.abs(v)[::48],np.hanning(200)/100,'same');e=np.interp(np.arange(Z),np.arange(len(e))*48,np.clip(e*12,0,1))
mix=np.stack([m[c]*.42*(1-.5*e)+(br*.5+d)*(1-.4*e)+v*1.05 for c in(0,1)]);mix*=.86/np.abs(mix).max();mix[:,-int(.25*SR):]*=np.linspace(1,0,int(.25*SR));sf.write(sys.argv[2],mix.T,SR);print(r(m*.42),r(v),mix.shape)
