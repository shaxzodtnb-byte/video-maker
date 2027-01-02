import gzip,json,struct,numpy as np
import os;D=os.path.dirname(os.path.abspath(__file__))+'/a/'
def load(f):
    b=gzip.decompress(open(D+f,'rb').read());n=struct.unpack('<I',b[4:8])[0];J=json.loads(b[8:8+n]);o=8+n;o+=(-o)%4
    T=dict(Float32Array='<f4',Uint32Array='<u4',Uint8Array='u1',Uint16Array='<u2',Int16Array='<i2',Int8Array='i1',Int32Array='<i4')
    return J['meta'],{a['name']:np.frombuffer(b,T[a['type']],a['length'],o+a['offset']) for a in J['arrays']}
if __name__=='__main__':
    m,a=load('base.pack');print({k:(v if len(str(v))<300 else (type(v).__name__,len(v),str(v)[:700])) for k,v in m.items()});print({k:(v.shape,v.dtype,v[:6]) for k,v in a.items()})
    m,a=load('targets.pack');print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v,str(v)[:500]) for k,v in m.items()});print({k:(v.shape,v.dtype,v[:6]) for k,v in a.items()})
    t=m.get('targets') or m.get('index') or {};n=[x if isinstance(x,str) else x.get('name',x.get('id')) for x in t];print([x for x in n if 'macro' in x or 'male-young' in x][:80]);print([x for x in n if 'mouth' in x and 'open' in x or 'expression' in x or 'units' in x][:60])
