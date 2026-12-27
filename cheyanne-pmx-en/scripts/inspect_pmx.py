"""Read-only inspection for the known CheyanneDefault PMX 2.0. Python 3.9+, stdlib only."""
from pathlib import Path
from collections import Counter, defaultdict
import argparse, hashlib, json, math, struct, sys

DEFAULT = Path('GirlsFrontline CheyanneDefault.pmx')
SHA = '48650a04a35b40e0bfba74707a9a517a89aed2ec372f0d6c6f510cbef9f0ce55'

def inspect(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    if sha != SHA:
        raise ValueError('Different PMX revision. Re-index with a general PMX reader before using these IDs. SHA256 ' + sha)
    off = 0
    def get(fmt):
        nonlocal off
        record = struct.Struct('<' + fmt)
        values = record.unpack_from(data, off)
        off += record.size
        return values[0] if len(values)==1 else values
    def string():
        nonlocal off
        size = get('i')
        off += size
        return data[off-size:off].decode('utf-16-le')
    header = get('4sfB8B')
    if header != (b'PMX ',2.,8,0,1,4,1,1,2,1,2):
        raise ValueError(header)
    name, english, _, _ = [string() for _ in range(4)]
    styles, hist, hits = Counter(), Counter(), Counter()
    duplicate = 0
    bad_sum = 0
    weights, pos, uv2 = [], [], []
    for _ in range(get('i')):
        pos.append(get('3f'))
        get('5f')
        uv2.append(get('4f'))
        mode = get('B')
        styles[mode] += 1
        if mode == 0:
            pairs = [(get('h'),1.)]
        elif mode == 1:
            a,b,w = get('hhf')
            pairs = [(a,w),(b,1-w)]
        elif mode == 2:
            pairs = list(zip(get('4h'),get('4f')))
        else:
            raise ValueError(mode)
        get('f')
        merged = defaultdict(float)
        for bone,w in pairs:
            if w > 0:
                merged[bone] += w
        duplicate += sum(w > 0 for _,w in pairs) > len(merged)
        bad_sum += abs(sum(merged.values())-1)>1e-5
        hist[len(merged)] += 1
        hits.update(merged.keys())
        weights.append(merged)
    indices = get(str(get('i'))+'I')
    textures = [string() for _ in range(get('i'))]
    images = {f.relative_to(path.parent).as_posix().casefold():f for f in path.parent.rglob('*')
              if f.is_file() and f.suffix.lower() in ('.png','.bmp')}
    keys = [t.replace(chr(92),'/').casefold() for t in textures]
    def image_info(f):
        with f.open('rb') as fp:
            h = fp.read(32)
            digest = hashlib.sha256(h)
            for chunk in iter(lambda:fp.read(65536), b''):
                digest.update(chunk)
        size = None
        if h.startswith(b'\x89PNG') and len(h)>=24:
            size = struct.unpack_from('>II',h,16)
        elif h.startswith(b'BM') and len(h)>=26:
            size = tuple(map(abs,struct.unpack_from('<ii',h,18)))
        return dict(file=f.relative_to(path.parent).as_posix(),size=size,sha256=digest.hexdigest())
    inventory = {k:image_info(f) for k,f in images.items()}
    mats, members, active = [], [], set()
    start = 0
    for i in range(get('i')):
        label = string()
        english_name=string()
        rgba,specular,power,ambient=get('4f'),get('3f'),get('f'),get('3f')
        flags,edge_color,edge_size=get('B'),get('4f'),get('f')
        base,sphere,mode,shared = get('bbBB')
        toon = get('b')
        memo=string()
        size = get('i')
        ids = set(indices[start:start+size])
        members.append(ids)
        start += size
        active.update(n for n in (base,sphere if mode else -1,toon if not shared else -1) if n>=0)
        used = sorted(set().union(*(weights[j].keys() for j in ids)))
        tag={6:'body',7:'cloth1',11:'cloth2',12:'cloth3',13:'cloth3dianchi',
             15:'cloth5',16:'hair',18:'cloth4'}.get(base)
        companions = {}
        if tag:
            for suffix in (('spc',) if tag=='hair' else ('n','rmo')):
                matched = [inventory[k]['file'] for k in inventory if k.startswith('normalmap/')
                           and ('_'+tag+'_'+suffix) in ('_'+Path(k).stem+'_')]
                companions[suffix]=matched
        mats.append(dict(id=i,name=label,english_name=english_name,memo=memo,
                         faces=size//3,first_index=start-size,index_count=size,vertices=len(ids),bones=used,
                         diffuse=rgba,specular=specular,shininess=power,ambient=ambient,flags=flags,
                         double_sided=bool(flags&1),drop_shadow=bool(flags&2),self_shadow_map=bool(flags&4),
                         self_shadow=bool(flags&8),toon_edge=bool(flags&16),edge_color=edge_color,
                         edge_size=edge_size,shared_toon=bool(shared),companion_candidates=companions,
                         texture=base,sphere=sphere,sphere_mode=mode,toon=toon,
                         extra_uv_nonzero=sum(any(uv2[j]) for j in ids)))
    if start!=len(indices) or max(indices)>=len(pos):
        raise ValueError('index ranges')
    bones = []
    for i in range(get('i')):
        label = string()
        string()
        xyz, parent, order, flags = get('3f'),get('h'),get('i'),get('H')
        get('h' if flags&1 else '3f')
        inherit = get('hf') if flags&0x300 else None
        if flags&0x400: get('3f')
        if flags&0x800: get('6f')
        if flags&0x2000: get('i')
        ik = None
        if flags&32:
            target,loops,angle = get('hif')
            links = []
            for _ in range(get('i')):
                idx,limited = get('hB')
                links.append([idx,get('6f') if limited else None])
            ik = dict(target=target,loops=loops,angle=angle,links=links)
        bones.append(dict(id=i,name=label,parent=parent,rest=xyz,order=order,flags=flags,
                          inherit=inherit,ik=ik,weighted_vertices=hits[i]))
    morphs = []
    for i in range(get('i')):
        label = string()
        string()
        panel,mode,count = get('BBi')
        if mode==1:
            offsets = [get('I3f') for _ in range(count)]
            touched = {r[0] for r in offsets if any(r[1:])}
            extra = dict(nonzero=len(touched),by_material={j:len(ids & touched) for j,ids in enumerate(members) if ids & touched},
                         max_distance=max((math.dist((0,0,0),r[1:]) for r in offsets),default=0))
        elif mode==2:
            extra = dict(bone_offsets=[get('h7f') for _ in range(count)])
        else:
            raise ValueError(mode)
        morphs.append(dict(id=i,name=label,mode=mode,count=count,**extra))
    for _ in range(get('i')):
        string()
        string()
        get('B')
        for _ in range(get('i')):
            get('b' if get('B') else 'h')
    bodies, joints = [], []
    for i in range(get('i')):
        label = string()
        string()
        bone,group,mask,shape = get('hBHB')
        size,center,rot = get('3f'),get('3f'),get('3f')
        mass,linear,angular,bounce,friction,mode = get('5fB')
        bodies.append(dict(id=i,name=label,bone=bone,group=group,mask_raw=mask,
                           excluded_bits=mask^65535,shape=shape,size=size,center=center,rotation=rot,
                           mass=mass,linear_damping=linear,angular_damping=angular,
                           restitution=bounce,friction=friction,mode=mode))
    for i in range(get('i')):
        label = string()
        string()
        mode,a,b = get('Bhh')
        info = {k:get('3f') for k in ('center','rotation','linear_min','linear_max','angular_min','angular_max','spring_linear','spring_angular')}
        joints.append(dict(id=i,name=label,mode=mode,a=a,b=b,**info))
    if off!=len(data): raise ValueError('Incomplete parse')
    hair = members[29]|members[30]
    return dict(model=name,sha256=sha,vertices=len(pos),faces=start//3,
                bbox=[(min(x),max(x)) for x in zip(*pos)],weight_types=styles,
                merged_counts=hist,duplicate_positive_slots=duplicate,weight_sum_errors=bad_sum,
                hair_vertices=len(hair),tail_vertices=sum(bool(weights[i].keys() & {112,113,114,115}) for i in hair),
                textures=[dict(id=i,name=n,active=i in active,exists=keys[i] in images) for i,n in enumerate(textures)],
                images=list(inventory.values()),
                sidecars=sorted(v['file'] for k,v in inventory.items() if k.startswith('normalmap/')),
                unreferenced=sorted(v['file'] for k,v in inventory.items()
                                    if k not in keys and not k.startswith('normalmap/')),
                materials=mats,bones=bones,morphs=morphs,bodies=bodies,joints=joints)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('pmx',nargs='?',type=Path,default=DEFAULT)
    cli.add_argument('--json',action='store_true',help='Print indexed source metadata to stdout')
    args=cli.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    r=inspect(args.pmx)
    if not args.json:
        r['blink']=r['morphs'][12]
        r['missing_active']=[x['name'] for x in r['textures'] if x['active'] and not x['exists']]
        for k in ('materials','textures','images','sidecars','bones','morphs','bodies','joints'):
            r[k]=len(r[k])
    print(json.dumps(r,ensure_ascii=False,indent=2))
