"""Read-only worker handoff helpers; no admission or scheduler authority.

The same timing and resumption contract is used by connector-based workers in
WORKER_HANDOFF.md. Callers supply actual receipt/runtime readbacks. These helpers
do not authenticate the external scheduler or infer process liveness from a lease.
"""
from datetime import timedelta
import time

from machine import require, dt, iso, task, live_owners, capacity


RECEIPT_CHECK_SECONDS = (30, 120, 300)


def wait_for_receipt(read, *, monotonic=time.monotonic, sleep=time.sleep):
    """Three paced checks from confirmed push; stop at accepted/rejected.

    read() returns the exact receipt or None for known absence. Errors propagate:
    authentication, rate limiting and unreadable state are not missing receipts.
    A connector worker implements the same clock offsets with its own tools.
    No individual wait exceeds 60 seconds. This never submits another command.
    """
    start = monotonic()
    for offset in RECEIPT_CHECK_SECONDS:
        remaining = start + offset - monotonic()
        while remaining > 0:
            sleep(min(60, remaining))
            remaining = start + offset - monotonic()
        receipt = read()
        if receipt is None:
            continue
        require(receipt.get('schema') == 'lab-command-receipt-v1'
                and receipt.get('status') in {'accepted', 'rejected'},
                'Unreadable or nonterminal command receipt')
        return receipt
    return None


def resume_existing(pool, receipt, *, worker_id, command_id, now, control,
                    admission_enabled, automation_enabled, previous_run_terminal):
    """Verify a still-valid existing admission without changing it.

    previous_run_terminal is a caller's actual recorded runtime observation,
    never a fact inferred from POOL or elapsed time. Use this across wakes only;
    acceptance within the current wake needs no second handshake. The returned
    identity omits the token: retain it privately from the exact receipt.
    """
    require(control.get('enabled') is True and admission_enabled is True
            and automation_enabled is True, 'A disabled lab or job cannot resume')
    require(pool.get('_engine', {}).get('mode') == 'running', 'Lab hold prohibits resumption')
    require(previous_run_terminal is True, 'Prior runtime must be recorded terminal; unknown is not quiet')
    require(receipt.get('schema') == 'lab-command-receipt-v1'
            and receipt.get('status') == 'accepted'
            and receipt.get('type') in {'claim', 'speculate'}
            and receipt.get('id') == command_id
            and receipt.get('worker_id') == worker_id, 'Exact accepted own claim required')
    response = receipt.get('response') or {}
    admitted = response.get('owner') or {}
    t = task(pool, response.get('task_id'))
    require(t.get('status') == 'running', 'Admission is no longer running')
    require(pool.get('workers', {}).get(worker_id, {}).get('current_task') == t['id'],
            'Worker current-task pointer changed')
    require((t['kind'] == 'maintenance') == (worker_id == 'CURATOR'),
            'Maintenance and ordinary identities cannot exchange work')
    aid = response.get('attempt_id')
    if 'attempts_v4' in t:
        matches = [a for a in t['attempts_v4'] if a.get('id') == aid]
        # A pre-migration v3 receipt may have no attempt ID. Match its original
        # exact identity only; never choose the latest attempt by convenience.
        if aid is None:
            matches = [a for a in t['attempts_v4'] if a.get('migrated_from_v3')
                       and all(a.get(k) == admitted.get(k)
                               for k in ('worker_id', 'run_id', 'token', 'generation'))]
        require(len(matches) == 1 and matches[0].get('state') == 'running'
                and not t.get('winning_attempt_id'), 'Original attempt lost admission')
        owner = matches[0]
        expiry = dt(owner['heartbeat_at']) + timedelta(minutes=control['budgets']['lease_minutes'])
        aid = owner['id']
    else:
        owner = t.get('owner') or {}
        require(isinstance(owner.get('lease_expires_at'), str), 'Missing original lease expiry')
        expiry = dt(owner['lease_expires_at'])
    require(owner.get('worker_id') == worker_id
            and all(owner.get(k) == admitted.get(k) and owner.get(k) is not None
                    for k in ('worker_id', 'run_id', 'token', 'generation')),
            'Claim owner, run, token or generation changed')
    require(expiry > dt(now), 'Lease expired: use the existing recovery gates')
    remaining = (expiry - dt(now)).total_seconds()
    return {'action': 'resume-existing', 'task_id': t['id'], 'kind': t['kind'],
            'worker_id': worker_id, 'run_id': owner['run_id'], 'attempt_id': aid,
            'generation': owner['generation'], 'lease_expires_at': iso(expiry),
            'heartbeat_before_work': remaining <= 30 * 60,
            'new_attempt': False, 'new_scientific_unit': False}


def admission_summary(pool, control=None):
    """Project admissions and accepted checkpoints without asserting live work."""
    rows = []
    for t, owner in live_owners(pool):
        checkpoints = len(owner.get('checkpoints', []))
        admission_pool = 'maintenance' if t['kind'] == 'maintenance' else 'ordinary'
        if control and capacity(pool,t,control,owner['worker_id'])[2] == 'visitor':
            admission_pool = 'visitor'
        rows.append({'task_id': t['id'], 'worker_id': owner['worker_id'],
                     'pool': admission_pool,
                     'kind': t['kind'], 'admission_status': 'held',
                     'accepted_checkpoints': checkpoints,
                     'progress_status': 'checkpoint-recorded' if checkpoints else 'no-checkpoint-recorded',
                     'runtime_status': 'not-established-by-admission'})
    return {'ordinary': sum(r['pool'] == 'ordinary' for r in rows),
            'maintenance': sum(r['pool'] == 'maintenance' for r in rows),
            'visitor': sum(r['pool'] == 'visitor' for r in rows),
            'with_accepted_checkpoints': sum(r['accepted_checkpoints'] > 0 for r in rows),
            'ready_tasks': sum(t['status'] == 'ready' for t in pool['tasks']),
            'admissions': rows}
