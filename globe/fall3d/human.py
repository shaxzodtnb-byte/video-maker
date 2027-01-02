"""Posable clothed human from CC0 MakeHuman-derived data, skinned in numpy -> list of parts (verts,faces,uv,material)."""
import numpy as np,sys
import os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from pk2 import load
def rot(ax,deg):
    a=np.radians(deg);ax=np.asarray(ax,float);ax=ax/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]])
    return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
class Human:
    def __init__(s,outfit='outfit_male_casualsuit04',hair='hair_short02',shoes='shoes_shoes04',targets=None,brow='eyebrows_eyebrow001'):
        m,a=load('base.pack');s.m=m;s.a=a;s.P0=a['positions'].reshape(-1,3).astype(float)
        tm,ta=load('targets.pack');s.T=tm['targets'];s.ta=ta
        for k,w in (targets or {'macrodetails/caucasian-male-young':1,'macrodetails/universal-male-young-averagemuscle-averageweight':1,
            'macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions':.6}).items(): s.P0=s.P0+w*s.tgt(k)
        s.ex={k:s.tgt('expression/units/caucasian/'+k) for k in('mouth-open','eye-left-opened-up','eye-right-opened-up','eyebrows-left-up','eyebrows-right-up','eyebrows-left-inner-up','eyebrows-right-inner-up','mouth-retraction','eye-left-slit','eye-right-slit','mouth-corner-puller')}
        nv=len(s.P0);nb=len(m['bones']);W=np.zeros((nv,nb),np.float32);cnt=np.diff(a['wOff'].astype(int));W[np.repeat(np.arange(nv),cnt),a['wBone']]=a['wVal'];W/=np.maximum(W.sum(1,keepdims=True),1e-6);s.W=W
        s.names=[b['name'] for b in m['bones']];s.idx={n:i for i,n in enumerate(s.names)}
        s.par=[s.idx[b['parent']] if b['parent'] else -1 for b in m['bones']]
        s.order=[];seen=set()
        def add(i):
            if i in seen:return
            if s.par[i]>=0:add(s.par[i])
            seen.add(i);s.order.append(i)
        for i in range(nb):add(i)
        s.parts=[]
        dele=set()
        for f,tag in((outfit,'cloth'),(shoes,'shoes'),(hair,'hair'),(brow,'brow'),('eyelashes_eyelashes01','lash'),('eyes_high-poly','eye'),('teeth_teeth_base','teeth'),('tongue_tongue01','tongue')):
            if not f:continue
            pm,pa=load('proxies/'+f+'.pack')
            if 'deleteVerts' in pa and tag in('cloth','shoes'):dele|=set(pa['deleteVerts'].tolist())
            s.parts.append((tag,pm,pa))
        # body faces: keep skin only (drop helper geometry + covered)
        fv=a['faceVerts'].reshape(-1,4).astype(int);fu=a['faceUVs'].reshape(-1,4).astype(int)
        d=np.zeros(nv,bool);d[list(dele)]=True
        keep=(fv<13380).all(1)&~d[fv].any(1);s.fv=fv[keep];s.fu=fu[keep];s.uv=a['uvs'].reshape(-1,2)
    def tgt(s,k):
        o,n,sc=s.T[k];q=slice(o,o+n);d=np.zeros_like(s.P0);ix=np.cumsum(s.ta['idx'][q].astype(np.int64))
        g=lambda c:(s.ta[c+'lo'][q].astype(np.int32)|(s.ta[c+'hi'][q].astype(np.int32)<<8)).cumsum().astype(np.uint16).astype(np.int16)*sc
        d[ix]=np.stack([g('x'),g('y'),g('z')],1);return d
    def joint(s,P,n):return P[s.m['joints'][n]].mean(0)
    def pose(s,R,ex=None,root=np.eye(3)):
        """R: {bone: 3x3 rotation in world axes of rest pose, applied about bone head}"""
        P=s.P0.copy()
        for k,w in(ex or {}).items():P+=w*s.ex[k]
        nb=len(s.names);H=np.stack([s.joint(s.P0,b['head']) for b in s.m['bones']])
        G=np.zeros((nb,3,4))
        for i in s.order:
            r=R.get(s.names[i],np.eye(3));p=s.par[i]
            L=np.concatenate([r,(H[i]-r@H[i])[:,None]],1)
            if p<0:G[i]=L
            else:G[i,:,:3]=G[p,:,:3]@L[:,:3];G[i,:,3]=G[p,:,:3]@L[:,3]+G[p,:,3]
        M=np.einsum('vb,bij->vij',s.W,G);s.M=M
        return P,M
    def build(s,R,ex=None):
        P,M=s.pose(R,ex);ap=lambda P,M:np.einsum('vij,vj->vi',M[:,:,:3],P)+M[:,:,3]
        out=[('body',ap(P,M),s.fv,s.fu,s.uv,np.full(len(s.fv),4),None)]
        for tag,pm,pa in s.parts:
            rf=pa['refs'].reshape(-1,3).astype(int);w=pa['weights'].reshape(-1,3);of=pa['offsets'].reshape(-1,3)
            sc=np.ones(3)
            for k,e in enumerate(pm['scale'] or []):
                if e:sc[k]=abs(s.P0[e[0],k]-s.P0[e[1],k])/e[2]
            V=(P[rf]*w[:,:,None]).sum(1)+of*sc;Mv=(M[rf]*w[:,:,None,None]).sum(1)
            out.append((tag,ap(V,Mv),pa['faceVerts'].astype(int),pa['faceUVs'].astype(int),pa['uvs'].reshape(-1,2),pa['faceSizes'].astype(int),pm.get('material')))
        return out
if __name__=='__main__':
    h=Human();r=h.build({});
    for p in r:print(p[0],p[1].shape,p[1].min(0).round(2),p[1].max(0).round(2),p[6])
    for n in('upperarm01.L','lowerarm01.L','wrist.L','upperleg01.L','lowerleg01.L','foot.L','head','spine03'):print(n,h.joint(h.P0,n+'____head').round(2))
