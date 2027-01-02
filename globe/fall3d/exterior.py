"""daylight shots: the jump in Spain, popping out in New Zealand, hanging from the edge"""
from shots import *
import shots as Q
RH=2.15
def sky(sun_el,sun_az,cl=.5,k=.9):
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;t=W.node_tree;n=t.nodes;b=n['Background'];g=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');t.links.new(g.outputs['Generated'],sp.inputs[0])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.0;e[0].color=(.62,.78,.95,1);e[1].position=.55;e[1].color=(.05,.17,.52,1);m=e.new(.16);m.color=(.27,.50,.86,1);t.links.new(sp.outputs['Z'],r.inputs[0])
    dv=n.new('ShaderNodeVectorMath');dv.operation='DIVIDE';t.links.new(g.outputs['Generated'],dv.inputs[0]);ad=n.new('ShaderNodeMath');ad.inputs[1].default_value=.14;t.links.new(sp.outputs['Z'],ad.inputs[0]);t.links.new(ad.outputs[0],dv.inputs[1])
    nt=n.new('ShaderNodeTexNoise');nt.inputs['Scale'].default_value=1.15;nt.inputs['Detail'].default_value=6;nt.inputs['Roughness'].default_value=.58;t.links.new(dv.outputs[0],nt.inputs['Vector'])
    c=n.new('ShaderNodeValToRGB');c.color_ramp.elements[0].position=.52;c.color_ramp.elements[1].position=.72;t.links.new(nt.outputs['Fac'],c.inputs[0]);mx=n.new('ShaderNodeMixRGB');mx.inputs[2].default_value=(.95,.96,1,1);t.links.new(r.outputs[0],mx.inputs[1]);t.links.new(c.outputs[0],mx.inputs[0]);t.links.new(mx.outputs[0],b.inputs[0]);b.inputs[1].default_value=k
    d=bpy.data.lights.new('sun','SUN');d.energy=4.2;d.color=(1,.93,.82);d.angle=.01;o=bpy.data.objects.new('sun',d);C.objects.link(o);o.location=(math.cos(sun_el)*math.cos(sun_az),math.cos(sun_el)*math.sin(sun_az),math.sin(sun_el));aim(o,(0,0,0))
def land(nz):
    nr,na=150,360;r=RH*(1+np.linspace(0,1,nr)**3.2*420);a=np.arange(na)/na*2*np.pi;R,A=np.meshgrid(r,a,indexing='ij');rr=np.random.RandomState(4)
    x=R*np.cos(A);y=R*np.sin(A);z=np.zeros_like(x)
    for f,am in((1/3.,.035),(1/9.,.10),(1/30.,.5),(1/90.,3. if nz else 1.6),(1/260.,26. if nz else 12.),(1/120.,16. if nz else 5.)):
        for k in range(5):
            th,p=rr.rand(2)*6.283;q=np.sin((x*math.cos(th)+y*math.sin(th))*6.283*f*(.7+.6*rr.rand())+p);z+=am*(q if f>.02 else np.abs(q)*1.3-.6)*.45*np.clip((R-RH)*f*1.1,0,1)**1.3
    far=np.clip((R-240)/400,0,1);rg=sum(np.abs(np.sin(A*k+p))*w for k,p,w in((7,1,.4),(13,2,.3),(29,.5,.18),(61,1.7,.1)));z+=far**1.1*(1.2-rg)*(330 if nz else 120)
    jag=(1+.030*np.sin(A*3+1)+.022*np.sin(A*7+2)+.014*np.sin(A*16)+.008*np.sin(A*29+1));k=np.exp(-(R-RH)/.8);x*=1+(jag-1)*k;y*=1+(jag-1)*k;z+=.07*np.exp(-((R-RH-.35)/.25)**2)-.10*np.exp(-(R-RH)/.10)
    V=np.stack([x,y,z],2).reshape(-1,3);i,j=np.meshgrid(np.arange(nr-1),np.arange(na),indexing='ij');p=i*na+j;q=i*na+(j+1)%na;F=np.stack([p,p+na,q+na,q],2).reshape(-1,4);o=mesh('land',V,F)
    w=N('grass');co=w.a('TexCoord').outputs['Object'];nz_=lambda s,d=4:w.a('TexNoise',{'Vector':co,'Scale':s,'Detail':d,'Roughness':.65}).outputs['Fac']
    pal=[(.3,(.035,.09,.012)),(.5,(.075,.17,.02)),(.7,(.13,.23,.035))] if nz else [(.3,(.09,.095,.02)),(.5,(.21,.18,.05)),(.7,(.34,.27,.09))]
    c=w.a('MixRGB',{0:.5,1:w.ramp(nz_(.35),pal),2:w.ramp(nz_(.02,5),pal)}).outputs[0]
    # bare soil at the rim, rock and snow on the peaks
    ln=w.a('VectorMath',{0:w.a('VectorMath',{0:co,1:(1,1,0)},operation='MULTIPLY').outputs[0]},operation='LENGTH').outputs['Value'];soil=w.math('SUBTRACT',1,w.math('DIVIDE',w.math('SUBTRACT',w.math('ADD',ln,w.math('MULTIPLY',nz_(2.5),.9,False),False),RH+.55,False),.35))
    c=w.a('MixRGB',{0:soil,1:c,2:(.10,.06,.035,1)}).outputs[0];h=w.a('SeparateXYZ',{0:co}).outputs['Z']
    if nz:
        s=w.math('DIVIDE',w.math('SUBTRACT',w.math('ADD',h,w.math('MULTIPLY',nz_(.03,5),90,False),False),95,False),40);c=w.a('MixRGB',{0:s,1:c,2:(.13,.13,.14,1)}).outputs[0];s2=w.math('DIVIDE',w.math('SUBTRACT',w.math('ADD',h,w.math('MULTIPLY',nz_(.02,5),120,False),False),200,False),25);c=w.a('MixRGB',{0:s2,1:c,2:(.85,.9,.97,1)}).outputs[0]
    hz=w.math('SUBTRACT',1,w.math('POWER',2.718,w.math('DIVIDE',w.a('CameraData').outputs['View Distance'],-900,False),False));w.l(c,w.b.inputs['Base Color']);w.b.inputs['Roughness'].default_value=.95;w.l(w.a('Bump',{'Strength':.7,'Distance':.06,'Height':nz_(9,5)}).outputs[0],w.b.inputs['Normal'])
    w.l(w.a('MixShader',{0:hz,1:w.b.outputs[0],2:w.a('Emission',{'Color':(.45,.62,.85,1),'Strength':.8}).outputs[0]}).outputs[0],w.out.inputs['Surface']);w.m.cycles.emission_sampling='NONE';o.data.materials.append(w.m)
    # blades of grass
    n=150000;rb=RH+.28+rr.rand(n)**1.7*17;ab=rr.rand(n)*6.283;bx,by=rb*np.cos(ab),rb*np.sin(ab);ix=np.clip(np.searchsorted(r,rb)-1,0,nr-2);ia=(ab/(2*np.pi)*na).astype(int)%na;u=(rb-r[ix])/(r[ix+1]-r[ix]);bz=z[ix,ia]*(1-u)+z[ix+1,ia]*u
    hh=(.05+.13*rr.rand(n))*(1.15 if nz else 1.)*np.clip((rb-RH)/.9,.35,1);wd=.006+.006*rr.rand(n)+rb*.0006;th=rr.rand(n)*6.283;le=hh*(.2+.5*rr.rand(n));lt=rr.rand(n)*6.283
    B=np.stack([bx,by,bz-.01],1);dw=np.stack([np.cos(th)*wd,np.sin(th)*wd,0*wd],1);tp=B+np.stack([np.cos(lt)*le,np.sin(lt)*le,hh],1);V=np.stack([B-dw,B+dw,tp],1).reshape(-1,3);g=mesh('blades',V,np.arange(n*3).reshape(-1,3),False)
    w=N('blade');oi=w.a('TexNoise',{'Vector':w.a('TexCoord').outputs['Object'],'Scale':2.2,'Detail':3}).outputs['Fac'];w.l(w.ramp(oi,[(p_,tuple(min(1,v*1.5) for v in c_)) for p_,c_ in pal]),w.b.inputs['Base Color']);w.b.inputs['Roughness'].default_value=.7;g.data.materials.append(w.m)
def shaft(fog,fd):
    nu,nv=160,420;u,v=np.meshgrid(np.arange(nu)/nu,np.arange(nv+1)/nv);d=v**1.6*90;n=fbm(u,v,6,24,5,3);rd=np.abs(fbm(u,v,8,30,4,5));a=u*2*np.pi;jag=(1+.030*np.sin(a*3+1)+.022*np.sin(a*7+2)+.014*np.sin(a*16)+.008*np.sin(a*29+1));k=np.clip(d/1.2,0,1);r=RH*(jag*(1-k)+k*(1+.30*n-.22*rd+.06))+.02
    V=np.stack([r*np.cos(a),r*np.sin(a),.0-d-.09],2).reshape(-1,3);i,j=np.meshgrid(np.arange(nu),np.arange(nv));p=j*nu+i;q=j*nu+(i+1)%nu;o=uvs(mesh('shaft',V,np.stack([p,q,q+nu,p+nu],2).reshape(-1,4)),np.stack([i,i+1,i+1,i],2)/nu,np.stack([d[j,0],d[j,0],d[j+1,0],d[j+1,0]],2)/22.);o.data.materials.append(wall('rock',fog,fd))
    r=np.arange(24)/24*6.283;c=mesh('cap',np.stack([5*np.cos(r),5*np.sin(r),0*r-88],1),np.arange(24)[None]);c.data.materials.append(emis(fog[:3],fog[3]));light('AREA',(0,0,-9),900,HOT,2.5,(0,0,0))
def keyp(v):
    """human root location for this frame and the next, for the blur"""
    f=S.frame_current;ROOT.animation_data_clear();ROOT.location=v[0];ROOT.keyframe_insert('location',frame=f);ROOT.location=v[1];ROOT.keyframe_insert('location',frame=f+1)
@shot
def jump():
    land(False);shaft((1,.38,.07,1.1),26);sky(.75,-2.1)
    def pos(t):
        q=t+.02;return Vector((.0,2.55-1.75*min(q,1.55),.90+2.5*q-3.9*q*q-.05))
    def up(t,u):
        k=ss(t,0,.35);q=flail(t*1.1+.4,.75);q['upperarm01.L']=rot(Z,lerp(60,95,k)+12*math.sin(t*9));q['upperarm01.R']=rot(Z,-lerp(50,88,k)+12*math.sin(t*8+1));q['upperleg01.L']=rot(X,-55+25*math.sin(t*4));q['upperleg01.R']=rot(X,-12-25*math.sin(t*4))
        person(q,SCREAM if t>.35 else AWE,t,.8);keyp((pos(t),pos(t+1/FPS)));ROOT.rotation_euler=(math.radians(6-16*u),0,math.radians(6))
        p=pos(t);zz=max(p.z,-3.6);camset(Vector((.55-.3*u,-4.4+2.2*ss(t,.45,1.7),1.75+3.0*ss(t,.4,1.7)))+shake(t,.4),(0,.5-.25*ss(t,.3,1.3),.95*(1-ss(t,.5,1.3))+zz*.55*ss(t,.5,1.3)),33)
    return up
@shot
def pop():
    land(True);shaft((1,.38,.07,1.1),26);sky(.7,-1.9)
    def pos(t):
        q=t-2.1;return Vector((0,.15,2.15-2.0*q*q if q<0 else 2.15-.55*q*q))
    def up(t,u):
        q=flail(t*.75+1,.85);l=ss(t,1.1,1.9);q['upperarm01.L']=rot(Z,lerp(112,58,l)+10*math.sin(t*7));q['upperarm01.R']=rot(Z,-lerp(104,52,l)+10*math.sin(t*6+1));q['neck02']=rot(X,-16*(1-l)+14*l)
        person(q,AWE,t,.8*(1-.7*ss(t,1,2)));keyp((pos(t),pos(t+1/FPS)));ROOT.rotation_euler=(math.radians(4*math.sin(t*2)),math.radians(5*math.sin(t*1.7)),math.radians(-14+22*u))
        camset(Vector((-1.5+.9*u,-4.7,1.2+.5*u))+shake(t,.4*(1-u)),(0,.1,lerp(.35,1.6,ss(t,.3,1.7))),32)
    return up
SLIP=1.45
@shot
def grab():
    land(True);shaft((1,.38,.07,1.2),22);sky(.8,-1.4);light('AREA',(.3,-3.0,1.9),20,(1,.95,.9),.8,(0,-1.6,-.5))
    def pos(t):
        q=max(0,t-SLIP);return Vector((.05*min(1,q*2),-1.78+1.1*min(1,q*1.2),-.57+.02*math.sin(t*9)-3.0*q*q))
    def up(t,u):
        k=ss(t,SLIP,SLIP+.3);w=math.sin(t*9)*3;q=flail(t+1,.8)
        a=dict(q);a.update({'clavicle.L':rot(Z,10),'clavicle.R':rot(Z,-10),'upperarm01.L':rot(Y,-58)@rot(Z,39+w),'upperarm01.R':rot(Y,58)@rot(Z,-39+w),'lowerarm01.L':rot(Y,14),'lowerarm01.R':rot(Y,-14),'wrist.L':rot(X,12),'wrist.R':rot(X,12),'neck02':rot(X,-20),'head':rot(X,-22),'upperleg01.L':rot(X,-12+14*math.sin(t*7)),'upperleg01.R':rot(X,-12-14*math.sin(t*7)),'lowerleg01.L':rot(X,25+14*math.sin(t*7+1)),'lowerleg01.R':rot(X,25-14*math.sin(t*7+1))})
        if k>=1:
            r=q;r['neck02']=rot(X,-20);r['head']=rot(X,-20);r['upperarm01.L']=rot(Z,90+14*math.sin(t*8));r['upperarm01.R']=rot(Z,-90+14*math.sin(t*8+1))
        elif k>0:
            r={b:(lambda M:M)(np.linalg.svd(a.get(b,np.eye(3))*(1-k)+q.get(b,np.eye(3))*k)) for b in set(a)|set(q)};r={b:m[0]@m[2] for b,m in r.items()}
        else:r=a
        person(r,SCREAM,t,.2+k);keyp((pos(t),pos(t+1/FPS)));ROOT.rotation_euler=(math.radians(-4-26*ss(t,SLIP,SLIP+1.2)),math.radians(w*.3),math.radians(4*w*.2+30*ss(t,SLIP,SLIP+2)))
        p=pos(t);j=ss(t,SLIP,SLIP+1.0);camset(Vector((.34-.3*j,-3.25+1.15*j,.95+2.5*j))+shake(t,.5),(0,-1.85+1.7*j,-.02-3.0*j),43-15*j)
    return up
def lerp(a,b,k):return a+(b-a)*k
