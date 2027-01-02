"""human parts -> Blender meshes with materials"""
import bpy,numpy as np,os
T=os.path.dirname(os.path.abspath(__file__))+'/a/tex/'
def img(f,nc=False):
    i=bpy.data.images.load(T+f,check_existing=True)
    if nc:i.colorspace_settings.name='Non-Color'
    return i
def mat(tag,m,skin):
    M=bpy.data.materials.new(tag);M.use_nodes=True;n=M.node_tree.nodes;l=M.node_tree.links;b=n['Principled BSDF'];t=n.new('ShaderNodeTexImage')
    df={'body':skin,'eye':'eyes_brown.png'}.get(tag) or m['diffuse'];t.image=img(df);l.new(t.outputs['Color'],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value={'body':.48,'eye':.08,'cloth':.85,'hair':.45,'shoes':.5}.get(tag,.5)
    if tag=='body':
        b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(1,.3,.15);b.inputs['Subsurface Scale'].default_value=.06
    if m and m.get('normal'):
        q=n.new('ShaderNodeTexImage');q.image=img(m['normal'],1);k=n.new('ShaderNodeNormalMap');l.new(q.outputs['Color'],k.inputs['Color']);l.new(k.outputs['Normal'],b.inputs['Normal'])
    if tag in('hair','brow','lash','teeth','eye'):
        l.new(t.outputs['Alpha'],b.inputs['Alpha'])
    return M
def make(parts,skin='skin_young_caucasian_male.jpg',S=.1):
    obs=[]
    for tag,V,fv,fu,uv,sz,m in parts:
        me=bpy.data.meshes.new(tag);fv=np.asarray(fv).reshape(-1);fu=np.asarray(fu).reshape(-1);sz=np.asarray(sz)
        # MakeHuman y up -> Blender z up ; metres
        W=np.stack([V[:,0],-V[:,2],V[:,1]],1)*S
        st=np.concatenate([[0],np.cumsum(sz)[:-1]])
        if len(fv)==4*len(sz) and (sz==3).any():  # padded quads
            k=(np.arange(4)[None]<sz[:,None]).ravel();fv=fv[k];fu=fu[k]
        me.vertices.add(len(W));me.vertices.foreach_set('co',W.astype('f4').ravel());me.loops.add(len(fv));me.loops.foreach_set('vertex_index',fv.astype('i4'))
        me.polygons.add(len(sz));me.polygons.foreach_set('loop_start',st.astype('i4'));me.update(calc_edges=True);me.validate()
        u=me.uv_layers.new();
        if len(u.data)==len(fu):u.data.foreach_set('uv',uv[fu].astype('f4').ravel())
        else:print('uv mismatch',tag,len(u.data),len(fu))
        me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
        me.materials.append(mat(tag,m,skin));o=bpy.data.objects.new(tag,me);bpy.context.collection.objects.link(o)
        if tag in('body','cloth','shoes'):
            q=o.modifiers.new('s','SUBSURF');q.levels=1;q.render_levels=1
        obs.append(o)
    return obs
def update(obs,parts,S=.1):
    for o,p in zip(obs,parts):
        V=p[1];W=np.stack([V[:,0],-V[:,2],V[:,1]],1)*S;o.data.vertices.foreach_set('co',W.astype('f4').ravel());o.data.update()
