"""Offline design-contract checker. JSON stdin -> JSON stdout; no external I/O."""
import json
import math
import sys


def require(ok, message):
    if not ok:
        raise ValueError(message)


def name(value):
    return isinstance(value, str) and bool(value.strip())


def scalar(value):
    return name(value) or (type(value) in (int, float) and math.isfinite(value))


def mapping(value, label):
    require(isinstance(value, dict), label + ' must be an object')
    return value


def rows(value, label):
    require(isinstance(value, list) and all(isinstance(r, dict) for r in value), label + ' must be a list of objects')
    return value


def names(value, label):
    require(isinstance(value, list) and all(name(v) for v in value), label + ' must contain nonblank names')
    require(len(value) == len(set(value)), label + ' contains duplicates')
    return value


def same(a, b):
    return type(a) is type(b) and a == b or type(a) in (int, float) and type(b) in (int, float) and a == b


def evaluate(payload):
    mapping(payload, 'input')
    c = mapping(payload.get('contract'), 'contract')
    e = mapping(payload.get('evidence'), 'evidence')
    tokens = mapping(c.get('tokens'), 'tokens')
    require(all(name(k) and scalar(v) for k,v in tokens.items()), 'token names/values invalid')
    components = mapping(c.get('components'), 'components')
    expected = set()
    for comp, variants in components.items():
        require(name(comp), 'invalid component name')
        for variant, states in mapping(variants, 'variants').items():
            require(name(variant), 'invalid variant name')
            for state in names(states, 'states'):
                expected.add((comp,variant,state))
    gates = names(c.get('gates'), 'gates')
    require(bool(tokens or expected or gates), 'contract must specify coverage')
    exceptions = rows(c.get('exceptions', []), 'exceptions')
    for x in exceptions:
        require(name(x.get('role')) and x['role'] in tokens and scalar(x.get('value')) and name(x.get('location')) and name(x.get('reason')), 'invalid exception')
    findings, gaps, approved = [], [], []
    seen_tokens, seen_states, seen_gates = set(), set(), set()
    for r in rows(e.get('tokens'), 'evidence.tokens'):
        role, value, loc = r.get('role'), r.get('value'), r.get('location')
        require(name(role) and scalar(value) and name(loc), 'invalid token observation')
        if role not in tokens:
            findings.append({'kind':'unknown-token','role':role,'location':loc}); continue
        seen_tokens.add(role)
        if not same(value,tokens[role]):
            x = next((x for x in exceptions if x['role']==role and same(x['value'],value) and x['location']==loc), None)
            if x:
                approved.append({'role':role,'location':loc,'reason':x['reason']})
            else:
                findings.append({'kind':'token-drift','role':role,'location':loc,'expected':tokens[role],'observed':value})
    for r in rows(e.get('components'), 'evidence.components'):
        key = tuple(r.get(k) for k in ('component','variant','state'))
        require(all(name(v) for v in key) and name(r.get('location')), 'invalid state observation')
        if key not in expected:
            findings.append({'kind':'unknown-component-state','component':key[0],'variant':key[1],'state':key[2],'location':r['location']})
        else:
            seen_states.add(key)
    for r in rows(e.get('gates'), 'evidence.gates'):
        ident, status, evidence = r.get('id'), r.get('status'), r.get('evidence')
        require(name(ident) and name(status) and status in ('pass','fail','not-tested','not-applicable') and name(evidence), 'invalid gate observation')
        require(ident not in seen_gates, 'duplicate gate '+ident)
        seen_gates.add(ident)
        if ident not in gates:
            findings.append({'kind':'unknown-gate','id':ident})
        elif status=='fail':
            findings.append({'kind':'gate-fail','id':ident,'evidence':evidence})
        elif status=='not-tested':
            gaps.append({'kind':'gate-not-tested','id':ident,'evidence':evidence})
    gaps += [{'kind':'token-not-observed','role':role} for role in sorted(set(tokens)-seen_tokens)]
    gaps += [{'kind':'state-not-observed','component':k[0],'variant':k[1],'state':k[2]} for k in sorted(expected-seen_states)]
    gaps += [{'kind':'gate-not-observed','id':ident} for ident in sorted(set(gates)-seen_gates)]
    return {'status':'findings-or-incomplete' if findings or gaps else 'declared-checks-clear', 'findings':findings,'coverage_gaps':gaps,'approved_exceptions':approved,'limitation':'Checks declared evidence only; not browser, accessibility, or release certification.'}


def main():
    try:
        raw=sys.stdin.read(2_000_001)
        require(len(raw)<=2_000_000,'input too large')
        result=evaluate(json.loads(raw))
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return int(result['status']!='declared-checks-clear')
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        print(json.dumps({'status':'invalid-input','error':str(exc)}))
        return 2

if __name__=='__main__':
    sys.exit(main())
