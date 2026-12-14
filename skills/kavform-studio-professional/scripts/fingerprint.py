#!/usr/bin/env python3
"""Offline descriptor comparison; no screenshots, external calls or originality scoring."""
import json, sys
AXES=('composition','navigation','regions','components','density','typography','geometry','order','data','material','journey','motion','cards')
STRUCTURAL={'composition','navigation','regions','components','order','journey','data'}
WEIGHTS={k:(2 if k in STRUCTURAL else 1) for k in AXES}

def validate(d):
    if not isinstance(d,dict) or d.get('schema')!=1 or type(d.get('schema')) is not int: raise ValueError('schema 1 object required')
    items=d.get('fingerprints')
    if not isinstance(items,list) or not 2<=len(items)<=20: raise ValueError('2–20 fingerprints required')
    ids=set()
    for x in items:
        if not isinstance(x,dict) or not all(isinstance(x.get(k),str) and x[k].strip() for k in ('id','product','state','viewport','reference')): raise ValueError('Nonempty id, product, state, viewport, reference required')
        if x['id'] in ids: raise ValueError('Duplicate fingerprint id')
        ids.add(x['id'])
        if x.get('evidence') not in ('rendered','source','concept'): raise ValueError('Invalid evidence type')
        a=x.get('axes')
        if not isinstance(a,dict) or set(a)!=set(AXES): raise ValueError('All axes required; use null for unknown')
        for k,v in a.items():
            if v is not None and (not isinstance(v,dict) or set(v)!={'value','basis'} or not all(isinstance(v[t],str) and v[t].strip() for t in ('value','basis'))): raise ValueError('Each known axis requires value and basis')
    return items

def compare(d):
    xs=validate(d); pairs=[]
    for i,a in enumerate(xs):
        for b in xs[i+1:]:
            known=[k for k in AXES if a['axes'][k] is not None and b['axes'][k] is not None]
            same=[k for k in known if a['axes'][k]['value'].strip().casefold()==b['axes'][k]['value'].strip().casefold()]
            dif=[k for k in known if k not in same]; structural=sorted(set(dif)&STRUCTURAL)
            comparable=a['viewport']==b['viewport'] and a['state']==b['state']
            enough=len(known)>=8 and len(set(known)&STRUCTURAL)>=4 and comparable
            pairs.append({'pair':[a['id'],b['id']],'same_product':a['product']==b['product'],'matched_view_state':comparable,'evidence':[a['evidence'],b['evidence']],'known_axes':len(known),'unknown_axes':[k for k in AXES if k not in known],'matching_axes':same,'different_axes':dif,'structural_differences':structural,'descriptor_match_fraction':round(sum(WEIGHTS[k] for k in same)/sum(WEIGHTS[k] for k in known),3) if enough else None,'review':'insufficient comparable evidence' if not enough else 'inspect structural repetition and task fit' if len(structural)<3 else 'structural differences described; assess quality separately'})
    return {'pairs':pairs,'limits':'Declared categories, not computer vision, quality, originality, AI authorship or independent evaluation. Same-product consistency may be desirable.'}

def main():
    try: print(json.dumps(compare(json.load(sys.stdin)),ensure_ascii=False,indent=2));return 0
    except (ValueError,TypeError,KeyError) as e: print(json.dumps({'error':str(e)}));return 2
if __name__=='__main__': sys.exit(main())
