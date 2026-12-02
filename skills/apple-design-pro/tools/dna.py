#!/usr/bin/env python3
"""Validate a portable design contract; no file modifications."""
import json
import re
import sys
from pathlib import Path

def validate(data):
    if not isinstance(data, dict):
        return ['Contract must be an object']
    errors = []
    if data.get('schema') != 1: errors.append('schema must be 1')
    if not isinstance(data.get('product'), str) or not data['product'].strip(): errors.append('product is required')
    if data.get('purpose') not in ('operate','persuade','read','experience'): errors.append('invalid purpose')
    identity = data.get('identity')
    if not isinstance(identity,dict) or any(not isinstance(identity.get(k),list) or not identity[k] or not all(isinstance(x,str) and x.strip() for x in identity[k]) for k in ('traits','avoid')): errors.append('identity.traits and identity.avoid must be nonempty string lists')
    tokens = data.get('tokens')
    if not isinstance(tokens,dict): return errors+['tokens must be an object']
    for k in ('surface','text','accent'):
        if not isinstance(tokens.get(k),str) or not re.fullmatch(r'#[0-9a-fA-F]{6}',tokens[k]): errors.append(f'tokens.{k} must be a #RRGGBB color')
    for k in ('space','radius'):
        vals = tokens.get(k)
        if not isinstance(vals,list) or not vals or not all(type(v) is int and 0<=v<=256 for v in vals) or vals != sorted(set(vals)): errors.append(f'tokens.{k} must be an ascending unique integer scale')
    if not isinstance(data.get('rules'),dict): errors.append('rules must be an object')
    for k in ('critical_flows','exceptions'):
        if not isinstance(data.get(k),list): errors.append(f'{k} must be a list')
    if not errors:
        def luminance(h):
            rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
            linear=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in rgb]
            return sum(v*w for v,w in zip(linear,(.2126,.7152,.0722)))
        a,b=sorted([luminance(tokens['surface']),luminance(tokens['text'])]); ratio=(b+.05)/(a+.05)
        if ratio<4.5: errors.append(f'opaque surface/text contrast {ratio:.2f}:1 below 4.5:1 target')
    return errors

def main():
    if len(sys.argv)!=2: print('Usage: python tools/dna.py CONTRACT.json'); return 2
    try: errors=validate(json.loads(Path(sys.argv[1]).read_text(encoding='utf-8')))
    except (OSError,ValueError): print('Cannot read valid JSON contract'); return 2
    print('\n'.join(errors) if errors else 'Contract structure and opaque surface/text contrast passed; rendered UI not checked.')
    return int(bool(errors))
if __name__=='__main__': sys.exit(main())
