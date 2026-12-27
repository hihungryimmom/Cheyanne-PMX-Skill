"""Offline CheyanneSSR01 renderer, texture and PMX cross-reference."""
import argparse, json, sys
from pathlib import Path

def main():
    cli=argparse.ArgumentParser(description=__doc__)
    mode=cli.add_mutually_exclusive_group()
    mode.add_argument('--pmx',type=int,choices=range(35))
    mode.add_argument('--asset',help='Mesh, material, texture or shader number')
    mode.add_argument('--events',action='store_true')
    mode.add_argument('--audit',nargs='?',const='',metavar='PMX')
    args=cli.parse_args()
    d=json.loads((Path(__file__).resolve().parents[1]/'references/ssr01.json').read_text(encoding='utf8'))
    meshes,mats,tex=d['meshes'],d['materials'],d['textures']
    rows=[]
    for mid,m in meshes.items():
        assert len(m['palette'])==m['bones']
        assert len(m['materials'])==len(m['pmxGroups'])==len(m['triangles'])
        for j,key in enumerate(m['materials']):
            rows.append(dict(mesh=mid,slot=j,material=key,pmx=m['pmxGroups'][j],
                             triangles=m['triangles'][j],basis=m['basis']))
    assert (len(meshes),len(rows),len(mats),len(tex),len(d['shaders']))==(9,17,16,32,5)
    assert {r['material'] for r in rows}==set(mats)
    assert {a['shader'] for a in mats.values()}==set(d['shaders'])
    assert {t for a in mats.values() for t in a['textures'].values()}==set(tex)
    assert sum(m['bones'] for m in meshes.values())==325
    assert sum(r['triangles'] for r in rows)==82191
    assert {i for r in rows for i in r['pmx']}==set(range(33))
    assert d['unmapped']==[33,34]
    assert all(x['clip'] in d['clips'] for x in d['events'])
    old=d['localImages']
    assert len(old)==39 and all(t['candidate'] in old for t in tex.values() if 'candidate' in t)
    result=dict(draws=len(rows),materials=len(mats),textures=len(tex),clips=len(d['clips']),
                events=len(d['events']),without_local_candidate=[k for k,t in tex.items() if 'candidate' not in t])
    if args.pmx is not None:
        found=[r for r in rows if args.pmx in r['pmx']]
        result=dict(pmx=args.pmx,draws=found,unmapped=args.pmx in d['unmapped'],
                    material_names={r['material']:mats[r['material']]['name'] for r in found})
    elif args.asset is not None:
        k=args.asset.zfill(4)
        group=next((g for g in ('meshes','materials','shaders','textures') if k in d[g]),None)
        if not group:cli.error('Asset ID not indexed')
        result=dict(id=k,kind=group,data=d[group][k],draws=[])
        for r in rows:
            a=mats[r['material']]
            if k in (r['mesh'],r['material'],a['shader'],*a['textures'].values()):
                result['draws'].append(r)
        if group=='materials':
            result['textures']={prop:dict(id=t,**tex[t]) for prop,t in mats[k]['textures'].items()}
    elif args.events:
        result={k:d[k] for k in ('clips','events','capsules')}
    elif args.audit is not None:
        from inspect_pmx import inspect,DEFAULT
        pm=inspect(args.audit or DEFAULT)
        assert d['pmxSha256']==pm['sha256']
        current={r['file']:r['sha256'] for r in pm['images']}
        result.update(missing=sorted(old.keys()-current.keys()),extra=sorted(current.keys()-old.keys()),
                      changed=sorted(k for k in old.keys()&current.keys() if current[k]!=old[k]))
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return int(any(result.get(k) for k in ('missing','extra','changed')))

if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.exit(main())
