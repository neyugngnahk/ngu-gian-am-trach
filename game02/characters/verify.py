"""Read-only audit for data, dimensions, weights and animated transforms. Python >=3.9."""
import json,struct,math
from pathlib import Path
HERE=Path(__file__).parent
def glb(f):
    content=f.read_bytes()
    magic,version,length,n,tag=struct.unpack_from('<4sIII4s',content)
    assert (magic,version,length,tag)==(b'glTF',2,len(content),b'JSON')
    return json.loads(content[20:20+n]),memoryview(content)[28+n:]
def audit(f):
    d,blob=glb(f)
    src,_=glb(HERE.parents[1]/'exports'/'characters'/f.name)
    def read(i):
        acc=d['accessors'][i];view=d['bufferViews'][acc['bufferView']]
        n={'SCALAR':1,'VEC3':3,'VEC4':4,'MAT4':16}[acc['type']]
        fmt=struct.Struct('<'+{5121:'B',5123:'H',5126:'f'}[acc['componentType']]*n)
        off=view.get('byteOffset',0)+acc.get('byteOffset',0)
        for j in range(acc['count']):
            yield fmt.unpack_from(blob,off+j*view.get('byteStride',fmt.size))
    assert all('skin'in n for n in d['nodes'] if 'mesh'in n)
    names=lambda model:{o['name'] for o in model['nodes'] if 'mesh'in o}
    assert not names(src)-names(d)
    assert len(d['skins'])==1 and len(d['skins'][0]['joints'])==15
    assert len(d['animations'])==3
    assert {a['name'] for a in d['animations']}=={'Idle','Walk','Gesture'}
    for mesh in d['meshes']:
        names=mesh.get('extras',{}).get('targetNames',[])
        for primitive in mesh['primitives']:
            assert len(primitive.get('targets',[]))==len(names)
            for target in primitive.get('targets',[]):
                pos=d['accessors'][target['POSITION']]
                assert pos['count']==d['accessors'][primitive['attributes']['POSITION']]['count']
                assert all(math.isfinite(v) and abs(v)<.14 for v in pos['min']+pos['max']), (f.name,mesh['name'])
    moving=[]
    for anim in d['animations']:
        animated=0
        for sampler in anim['samplers']:
            keys=list(read(sampler['output']))
            assert all(math.isfinite(x) for row in keys for x in row)
            if any(abs(b-a)>.0001 for row in keys[1:] for a,b in zip(keys[0],row)):animated+=1
        assert animated>=1,(f.name,anim['name'])
        moving.append(animated)
    height=0
    for mesh in d['meshes']:
        for primitive in mesh['primitives']:
            attr=primitive['attributes']
            assert all(abs(sum(w)-1.)<.0001 for w in read(attr['WEIGHTS_0']))
            assert all(max(w)<15 for w in read(attr['JOINTS_0']))
            height=max(height,d['accessors'][attr['POSITION']]['max'][1])
    print(f.name,round(height,3),'m',moving)
if __name__=='__main__':
    db=json.loads((HERE/'audit.json').read_text('utf8'))
    assert len(db)==14
    for r in db:audit(HERE/r['file'])
    print('All 14 passed. Per actor output is height including headgear and number of varying channels per clip.')

