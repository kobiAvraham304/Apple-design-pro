#!/usr/bin/env python3
"""Summarize complete, paired ratings. No model calls or automated judging."""
import json,sys
from pathlib import Path
from statistics import mean
WEIGHTS = {'usability': 20, 'visual_craft': 20, 'identity': 15, 'hierarchy': 10, 'functionality': 10, 'responsive': 10, 'accessibility': 10, 'motion': 5}
def summarize(d):
    if not isinstance(d,dict) or d.get('schema') != 1: raise ValueError('Invalid schema')
    arms=d.get('arms')
    if not isinstance(arms,list) or not all(isinstance(a,str) and a.strip() for a in arms) or len(set(arms))!=len(arms) or 'baseline' not in arms or 'skill' not in arms: raise ValueError('Need distinct baseline and skill arms')
    if d.get('rater_type') not in ('human','model-heuristic'): raise ValueError('Declare rater_type')
    ratings=d.get('ratings'); seen={a:{} for a in arms}; blockers={a:0 for a in arms}
    if not isinstance(ratings,list) or not ratings: raise ValueError('No ratings')
    for row in ratings:
        if not isinstance(row,dict): raise ValueError('Invalid rating')
        a=row.get('arm'); key=tuple(row.get(k) for k in ('task','run','rater'))
        if not isinstance(a,str) or a not in seen or not all(isinstance(k,str) and k.strip() for k in key): raise ValueError('Invalid arm/task/run/rater')
        if key in seen[a]: raise ValueError('Duplicate rating')
        scores=row.get('scores'); ev=row.get('evidence'); blocker=row.get('blocker')
        if not isinstance(scores,dict) or set(scores)!=set(WEIGHTS) or any(type(v) is not int or not 0<=v<=4 for v in scores.values()): raise ValueError('All eight integer scores 0–4 required')
        if not isinstance(ev,dict) or set(ev)!=set(WEIGHTS) or not all(isinstance(v,str) and v.strip() for v in ev.values()) or type(blocker) is not bool: raise ValueError('Evidence per dimension and blocker flag required')
        seen[a][key]=sum(WEIGHTS[k]*scores[k]/4 for k in WEIGHTS); blockers[a]+=int(blocker)
    base=seen['baseline']; keys=set(base)
    if any(set(rows)!=keys for rows in seen.values()): raise ValueError('Unpaired coverage')
    tasks=sorted({k[0] for k in keys})
    per_task={t:{a:round(mean(rows[k]-base[k] for k in sorted(keys) if k[0]==t),2) for a,rows in seen.items() if a!='baseline'} for t in tasks}
    return {'paired_records_per_arm':len(keys),'tasks':len(tasks),'rater_type':d['rater_type'],'mean_by_arm':{a:round(mean(rows.values()),2) for a,rows in seen.items()},'delta_by_task':per_task,'blocker_records':blockers,'limits':'Descriptive scores only; not independent proof, statistical significance, or release certification.'}
def main():
    if len(sys.argv)!=2: print('Usage: python tools/benchmark.py ratings.json',file=sys.stderr);return 2
    try: print(json.dumps(summarize(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))),indent=2));return 0
    except (OSError,ValueError,TypeError,KeyError) as e: print(f'Invalid input: {e}',file=sys.stderr);return 2
if __name__=='__main__': sys.exit(main())
