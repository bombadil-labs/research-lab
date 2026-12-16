"""Check the integer circulation obstruction without an LP solver.

Author check, not independent review. The proof connecting circulations to
all-height potential inequalities is in README.md. No generator is imported.
"""
from collections import defaultdict
from copy import deepcopy
import json
from pathlib import Path


def need(condition, message):
    if not condition:
        raise ValueError(message)


def transition(state, bit):
    a,b,c,d = ((state >> shift) & 1 for shift in (3,2,1,0))
    # Solve the two literal Rule 30 truth-table equations.
    x = [v for v in (0,1) if ((30 >> (4*v+2*b+a)) & 1) == bit]
    y = [v for v in (0,1) if ((30 >> (4*v+2*d+c)) & 1) == b]
    need(len(x) == len(y) == 1, 'inverse is not unique')
    return 8*b+4*x[0]+2*d+y[0]


def next_phase(phase, bit, top):
    if phase == 0:
        return 1 if bit else None
    if phase == 1:
        return 2+bit if not (bit and not ((top >> 3) & 1)) else None
    if phase in (2,3):
        return 4+bit if bit == phase-2 else None
    return 4+bit


def image_core(s):
    return not ((s >> 1) & 1) or (s & 1) == 1-((s >> 3) & 1)


def image_pair(s,u):
    return not ((u >> 3) & 1) or ((u >> 2) & 1) != ((s >> 1) & 1)


def graph(phase, bit, one_step_image=False):
    cores = (3,7) if phase == 0 else tuple(range(16))
    if one_step_image:
        cores = tuple(s for s in cores if image_core(s))
    starts = {(s,transition(s,bit)) for s in cores
              if next_phase(phase,bit,s) is not None}
    need(bool(starts), 'empty start set')
    destination = next_phase(phase,bit,next(iter(starts))[0])
    edges, reachable, todo = set(), set(starts), list(starts)
    while todo:
        pair = todo.pop()
        s,t = pair
        for u in cores:
            if phase == 0 and s == u == 3:
                continue
            if one_step_image and not image_pair(s,u):
                continue
            nxt = (u,transition(u,s & 1))
            if one_step_image:
                need(image_core(t) and image_core(nxt[1]) and image_pair(t,nxt[1]),
                     'image restriction not preserved')
            edges.add((pair,nxt))
            if nxt not in reachable:
                reachable.add(nxt)
                todo.append(nxt)
    return destination, edges


def verify(certificate, one_step_image=False):
    total = defaultdict(int)
    initial_balance = defaultdict(int)
    initial_mass = 0
    for s,t,m in certificate['initial_edges']:
        need(s in (3,7) and t in (3,7) and (s,t) != (3,3), 'illegal initial edge')
        need(type(m) is int and m > 0, 'nonpositive or noninteger weight')
        initial_balance[s] -= m
        initial_balance[t] += m
        total[0,s,t] -= m
        initial_mass += m
    need(not any(initial_balance.values()) and initial_mass == 4, 'bad initial circulation')
    count, groups = 0, set()
    for flow in certificate['transition_flows']:
        phase,bit = flow['phase'],flow['input']
        need(type(phase) is int and 0 <= phase <= 5 and bit in (0,1), 'invalid monitor')
        need((phase,bit) not in groups, 'duplicate flow group')
        groups.add((phase,bit))
        destination, edges = graph(phase,bit,one_step_image)
        balance = defaultdict(int)
        for s,t,u,z,m in flow['edges']:
            need(type(m) is int and m > 0, 'nonpositive or noninteger weight')
            need(((s,t),(u,z)) in edges, 'illegal or unreachable vertical edge')
            balance[s,t] -= m
            balance[u,z] += m
            total[phase,s,u] += m
            total[destination,t,z] -= m
            count += 1
        need(not any(balance.values()), 'transition flow is not a circulation')
    need(certificate['terminal_edges'] == [[5,1,4]], 'unexpected terminal condition')
    total[5,0,0] += 4
    need(not any(total.values()), 'B coefficients do not cancel')
    need(count == 42 and len(groups) == 8, 'unexpected certificate size')
    return {'passed':True, 'transition_edges':count, 'transition_flows':len(groups),
            'initial_mass':initial_mass, 'identity':'sum(flow changes) = I - 4*B_done1(0,0)',
            'class':'one-step-image restricted' if one_step_image else 'all-state',
            'conclusion':'The declared potential class cannot have any positive initial slope.'}


def main():
    certificate = json.loads(Path(__file__).with_name('certificate.json').read_text(encoding='utf-8'))
    result = verify(certificate)
    result['one_step_image'] = verify(certificate,one_step_image=True)
    for restricted in (False,True):
        for fault in ('weight','wiring'):
            broken = deepcopy(certificate)
            edge = broken['transition_flows'][0]['edges'][0]
            if fault == 'weight':
                edge[-1] += 1
            else:
                edge[3] ^= 1
            try:
                verify(broken,restricted)
            except ValueError:
                pass
            else:
                raise RuntimeError('corrupted '+fault+' certificate accepted')
    result['corruption_controls'] = ['changed weight rejected in both classes',
                                     'changed wiring rejected in both classes']
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
