"""Offline design-plan validation, not runtime or aesthetic certification."""
import json
import math
import sys

GRAMMARS = {'filmic-one-shot','chaptered-editorial','live-surface','continuous-world','typographic-poster','gallery-catalog','split-stage','rhythmic-cutlist','static'}
DEVICES = {'scrub','pin','pan','reveal','kinetic','parallax','count','flow','pointer','drift','worldflight'}
BANNED = {'chaptered-editorial': {'drift','pin'}, 'live-surface': {'scrub','kinetic','worldflight'}, 'typographic-poster': {'scrub','pan','parallax','worldflight'}, 'gallery-catalog': {'kinetic','worldflight'}, 'split-stage': {'pan','drift','worldflight'}, 'rhythmic-cutlist': {'pin','parallax','worldflight'}, 'continuous-world': DEVICES-{'worldflight'}, 'static': DEVICES-{'flow'}}
SURFACES = {'marketing','editorial','portfolio','education','demo','operate','checkout','settings','native'}

def validate(plan):
    if not isinstance(plan, dict): raise ValueError('expected JSON object')
    surface, grammar = plan.get('surface'), plan.get('grammar')
    if not isinstance(surface,str) or surface not in SURFACES: raise ValueError('unknown surface')
    if not isinstance(grammar,str) or grammar not in GRAMMARS: raise ValueError('unknown grammar')
    beats = plan.get('beats')
    if not isinstance(beats,list) or not beats or len(beats)>100: raise ValueError('beats must contain 1–100 entries')
    errors, warnings, ids, devices, feelings = [], [], [], [], []
    if surface in {'operate','checkout','settings','native'} and grammar!='static': errors.append('critical/task-first surface requires static grammar')
    for i, b in enumerate(beats):
        if not isinstance(b,dict): raise ValueError(f'beat {i} must be object')
        for key in ('id','feeling','content','device','mobile','fallback','verify'):
            if not isinstance(b.get(key),str) or not b[key].strip(): raise ValueError(f'beat {i}: missing {key}')
        name, device = b['id'], b['device']; span=b.get('span')
        if type(span) not in (int,float) or not math.isfinite(span) or span<=0 or span>20: raise ValueError(f'{name}: invalid span')
        if name in ids: errors.append(f'{name}: duplicate ID')
        ids.append(name)
        if device not in DEVICES: raise ValueError(f'{name}: unknown device')
        if device in BANNED.get(grammar,set()) or (device=='worldflight' and grammar!='continuous-world'): errors.append(f'{name}: device conflicts with grammar')
        if surface in {'operate','checkout','settings','native'} and device!='flow': errors.append(f'{name}: scroll motion in critical flow')
        if grammar=='rhythmic-cutlist' and span>1.4: warnings.append(f'{name}: review long cut')
        if devices and devices[-1]==device and device!='flow' and grammar!='continuous-world': warnings.append(f'{name}: adjacent repeated device')
        feeling=b['feeling'].strip().casefold()
        if feelings and feelings[-1]==feeling: warnings.append(f'{name}: adjacent repeated feeling')
        devices.append(device); feelings.append(feeling)
    if grammar!='static':
        if not isinstance(plan.get('signature'),str) or not plan['signature'].strip(): errors.append('missing product-specific signature')
        if not isinstance(plan.get('peak'),str) or plan['peak'] not in ids: errors.append('peak must identify one beat')
    if devices.count('scrub')>2: warnings.append('more than two scrub beats: review media budget')
    if grammar=='filmic-one-shot' and len(beats)>=5 and len(set(devices))<4: warnings.append('long filmic plan has fewer than four device families')
    return {'status':'fail' if errors else 'pass','errors':errors,'warnings':warnings,'beats':len(beats),'device_families':len(set(devices)),'scope':'plan only; runtime, accessibility and aesthetic quality unverified'}

def main():
    try:
        raw=sys.stdin.read(1_000_001)
        if len(raw)>1_000_000: raise ValueError('input too large')
        result=validate(json.loads(raw))
    except (ValueError, TypeError, OverflowError) as exc:
        print(json.dumps({'status':'invalid','error':str(exc)},ensure_ascii=False)); return 2
    print(json.dumps(result,ensure_ascii=False,indent=2)); return 1 if result['errors'] else 0

if __name__=='__main__': sys.exit(main())
