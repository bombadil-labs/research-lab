"""Research-only routing hints. No command construction, writes or lease material."""
from dataclasses import dataclass
from machine import (ACTIVE, PARALLEL_PROPOSALS, Facts, Rejected, capacity, dt,
                     exhaustible, live_owners, require)
from standing_questions import REGISTRY_PATH, validate_registry

RESIDENTS = ('W1', 'W2', 'W3')


@dataclass(frozen=True)
class Hint:
    route: str
    reason: str
    tasks: tuple = ()


def screen(state, facts, registry):
    """Evaluate pool-wide checks once on a hydrated pinned snapshot."""
    control = facts.control
    mode = state['_engine']['mode']
    gate = state['approval_gate']['status']
    owners = live_owners(state)
    active = [t for t in state['tasks'] if t['status'] in ACTIVE]
    candidates = tuple(t['id'] for t in active if t['status'] == 'ready'
                       and t['kind'] in ('research', 'plan', 'synthesis'))
    policy = control.get('on_exhaustion', {})
    common = Hint('BLOCKED', 'Check mode, approval gate or recovery.')
    if control.get('enabled') is True and mode == 'running':
        if gate == 'awaiting_selection':
            common = Hint('CHOOSE', 'Check delegated selection of frozen options only.')
        elif gate == 'preparing_proposal':
            common = Hint('IDLE', 'Slate already in preparation. No second ideator.')
        elif gate == 'approved':
            if candidates:
                common = Hint('CHOOSE', 'Check live dependencies, priority and capacity.', candidates[:5])
            elif policy.get('proposal_preparation') == PARALLEL_PROPOSALS:
                try:
                    exhaustible(state, facts, parallel=True)
                    require(policy.get('standing_questions_path') == REGISTRY_PATH,
                            'Check standing question policy.')
                    validate_registry(registry)
                    require(any(q['status'] == 'open' for q in registry['questions']),
                            'No open standing question.')
                    common = Hint('EXPLORE', 'Pool exhaustion checks pass. Check artifact inventory before requesting ideate.')
                except Rejected as exc:
                    common = Hint('BLOCKED', str(exc))

    def route(worker):
        record = state['workers'].get(worker)
        if not record or control.get('enabled') is not True or mode != 'running':
            return Hint('BLOCKED', 'Check registration or hold. Preserve existing obligations.')
        own = [(t, a) for t, a in owners if a['worker_id'] == worker]
        if own:
            t, a = own[0]
            if len(own) != 1 or record.get('current_task') not in (None, t['id']):
                return Hint('BLOCKED', 'Reconcile ownership mismatch.')
            expiry = a.get('lease_expires_at')
            if expiry and dt(expiry) <= dt(facts.now):
                return Hint('RECOVER', 'Inspect expired admission. Do not renew.', (t['id'],))
            return Hint('RESUME', 'Check current owner, attempt, lease and previous invocation.', (t['id'],))
        if record.get('current_task'):
            return Hint('BLOCKED', 'Reconcile current task before starting.')
        if common.route == 'EXPLORE':
            candidate = dict(kind='ideate', resource_keys=['ideation'],
                             proposal_preparation=PARALLEL_PROPOSALS)
            used, limit, _ = capacity(state, candidate, control, worker)
            if used >= limit or any('ideation' in t.get('resource_keys', []) for t, _ in owners):
                return Hint('IDLE', 'No available proposal slot.')
        return common

    return {w: route(w) for w in RESIDENTS}


def render_mailboxes(api, state, main, coord, observed):
    from director_brief import clean
    control, _ = api.json(main, 'lab/factory/CONTROL.json')
    intake, _ = api.json(main, 'lab/factory/INBOX.json')
    registry, _ = api.json(main, REGISTRY_PATH)
    facts = Facts(now=observed, control=control, intake=tuple(intake['seeds']))
    rows = screen(state, facts, registry)
    lines = ['## Research mailboxes · advisory only', '',
             'Match the main pin and POOL revision above. Reconcile personal receipts first. '
             'Check live controls, artifacts and exclusions. Only a gateway receipt admits work.', '']
    if any(h.route == 'EXPLORE' for h in rows.values()):
        if inventory_matches(api, main, coord, state['revision']):
            lines.append('Director inventory matches all four artifact trees at observation. '
                         'Check changes since the pins in ops/RESEARCH_INVENTORY.json. '
                         'One slate only. Rotate first choice W1/W2/W3 by UTC hour modulo 3 (0/1/2).')
        else:
            lines.append('Inventory changed or not covered. Full normal check required. '
                         'Report the specific delta for director reconciliation.')
    for worker, hint in rows.items():
        names = ', '.join(clean(t, 140) for t in hint.tasks)
        lines.append(f'- {worker} · **{hint.route}** · {clean(hint.reason)} {names}'.rstrip())
    return '\n'.join(lines)


def inventory_matches(api, main, coord, revision):
    """Reuse the director's reviewed inventory only for the exact trees and epoch."""
    baseline, _ = api.json(main, 'ops/RESEARCH_INVENTORY.json')
    if baseline['revision'] != revision:
        return False
    lanes = {'research/factory-work': {'work'}, 'research/new-project-review': {'reviews'},
             'research/project-coordination': {'decisions', 'proposals'}}
    for lane, required in lanes.items():
        anchor = baseline['anchors'][lane]
        head = coord if lane == 'research/project-coordination' else api.head(lane)
        entries = api.request('GET', 'contents/lab/factory?ref=' + head)
        actual = {e['name']: e['sha'] for e in entries if e['type'] == 'dir'}
        if set(anchor['trees']) != required or any(
                actual.get(name) != anchor['trees'][name] for name in required):
            return False
    return True
