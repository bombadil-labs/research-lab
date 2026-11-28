"""Read-only worker handoff helpers; no admission or scheduler authority.

The same timing and resumption contract is used by connector-based workers in
WORKER_HANDOFF.md. Callers supply actual receipt/runtime readbacks. These helpers
do not authenticate the external scheduler or infer process liveness from a lease.
"""
from copy import deepcopy
from datetime import timedelta
import math
import time

from machine import require, dt, iso, task, live_owners, capacity, digest, ID, SHA


RECEIPT_CHECK_SECONDS = (30, 120, 300)
COORDINATION_BRANCH = 'research/project-coordination'
POOL_PATH = 'lab/factory/POOL.json'


def wait_for_receipt(read, *, monotonic=time.monotonic, sleep=time.sleep,
                     pushed_at=None):
    """Three paced checks from confirmed push; stop at accepted/rejected.

    read() returns the exact receipt or None for known absence. Errors propagate:
    authentication, rate limiting and unreadable state are not missing receipts.
    A connector worker implements the same clock offsets with its own tools.
    pushed_at is the monotonic time of the confirmed push; legacy callers start
    the window on entry. No individual wait exceeds 60 seconds. This never
    submits another command.
    """
    current = monotonic()
    start = current if pushed_at is None else pushed_at
    require(type(start) in {int, float} and math.isfinite(start) and start <= current,
            'Confirmed push time must be a past monotonic timestamp')
    for index, offset in enumerate(RECEIPT_CHECK_SECONDS):
        # A delayed caller need not spend all three checks on already-past
        # deadlines. Always retain the final check, never return pending early.
        if (index + 1 < len(RECEIPT_CHECK_SECONDS)
                and monotonic() >= start + RECEIPT_CHECK_SECONDS[index + 1]):
            continue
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


def resolve_receipt(api, *, worker_id, command):
    """Read one exact outcome at a newly resolved coordination head.

    api supplies runner.API's head/json/raw_pool contract. Its read path checks
    immutable Git blobs, including Contents responses with empty large-file
    content. Only a confirmed missing file returns None; read errors propagate.
    The fallback reads the manifest and at most one journal shard, not all state.
    This is an outcome lookup, not a claim or a full logical-state audit.
    """
    require(isinstance(command, dict) and command.get('schema') == 'lab-command-v1'
            and isinstance(command.get('id'), str) and ID.fullmatch(command['id'])
            and isinstance(worker_id, str) and ID.fullmatch(worker_id),
            'Exact command and worker identity required')
    cid = command['id']
    pinned = api.head(COORDINATION_BRANCH)
    require(isinstance(pinned, str) and SHA.fullmatch(pinned),
            'Fresh coordination commit required')
    role = 'maintenance' if worker_id == 'CURATOR' else 'health' if worker_id == 'HEALTH' else 'worker'
    fingerprint = digest({'command': command, 'principal': [worker_id, role]})

    def checked(receipt, *, standalone=False):
        require(isinstance(receipt, dict)
                and receipt.get('schema') == 'lab-command-receipt-v1'
                and receipt.get('id') == cid and receipt.get('worker_id') == worker_id
                and receipt.get('status') in {'accepted', 'rejected'},
                'Receipt identity or status mismatch')
        if standalone:
            require(receipt.get('command_hash') == digest(command),
                    'Receipt command hash mismatch')
        if receipt['status'] == 'accepted':
            require(receipt.get('type') == command.get('type')
                    and receipt.get('fingerprint') == fingerprint,
                    'Accepted receipt command/principal mismatch')
        return deepcopy(receipt)

    def observation(receipt, source):
        return {'receipt': receipt, 'coordination_commit': pinned, 'source': source}

    path = 'lab/factory/receipts/' + worker_id + '/' + cid + '.json'
    receipt, _ = api.json(pinned, path)
    if receipt is not None:
        return observation(checked(receipt, standalone=True), 'standalone')

    manifest, _, observed = api.raw_pool(pinned)
    require(observed == pinned and isinstance(manifest, dict)
            and isinstance(manifest.get('_engine'), dict)
            and type(manifest.get('revision')) is int, 'Canonical receipt state unavailable')
    engine = manifest['_engine']
    receipts, journal = engine.get('receipts'), engine.get('journal')
    require(isinstance(receipts, dict) and isinstance(journal, list)
            and all(isinstance(e, dict) and isinstance(e.get('id'), str) for e in journal),
            'Canonical receipt tail is unreadable')
    ids = [e['id'] for e in journal]
    require(len(set(ids)) == len(ids) and set(ids) == set(receipts),
            'Canonical receipt tail disagrees with its journal')
    meta = manifest.get('_storage')
    index = {}
    if '_storage' in manifest:
        from state_store import SCHEMA
        require(isinstance(meta, dict) and meta.get('schema') == SCHEMA
                and isinstance(meta.get('receipt_index'), dict)
                and isinstance(meta.get('journal_segments'), list),
                'Canonical receipt archive index is unreadable')
        index = meta['receipt_index']
        require(not set(index) & set(receipts)
                and meta.get('receipt_count') == len(index) + len(receipts)
                and meta.get('journal_count') == len(index) + len(journal),
                'Canonical receipt index/count mismatch')
    source = 'embedded-tail'
    if cid not in receipts:
        if cid not in index:
            return observation(None, 'absent')
        seq = index[cid]
        require(type(seq) is int and 0 <= seq < len(meta['journal_segments']),
                'Canonical receipt archive index is invalid')
        ref = meta['journal_segments'][seq]
        require(isinstance(ref, dict), 'Canonical receipt archive reference is invalid')
        key = ref.get('sha256')
        require(isinstance(key, str) and len(key) == 64
                and all(c in '0123456789abcdef' for c in key)
                and ref.get('path') == 'lab/factory/storage/journal/' + key + '.json',
                'Canonical receipt archive reference is invalid')
        segment, _ = api.json(pinned, ref['path'])
        require(isinstance(segment, dict) and digest(segment) == key
                and segment.get('schema') == 'lab-journal-segment-v1',
                'Canonical receipt archive is missing or corrupt')
        receipts, journal = segment.get('receipts'), segment.get('journal')
        require(isinstance(receipts, dict) and isinstance(journal, list) and journal
                and all(isinstance(e, dict) and isinstance(e.get('id'), str) for e in journal),
                'Canonical receipt archive is unreadable')
        ids = [e['id'] for e in journal]
        require(len(ids) == len(set(ids)) and set(ids) == set(receipts)
                and len(ids) == ref.get('count')
                and journal[0].get('revision') == ref.get('first_revision')
                and journal[-1].get('revision') == ref.get('last_revision')
                and journal[0].get('previous_hash') == ref.get('first_previous_hash')
                and journal[-1].get('hash') == ref.get('last_hash')
                and cid in receipts, 'Canonical receipt archive metadata mismatch')
        source = 'embedded-archive'
    receipt = checked(receipts[cid])
    event = next(e for e in journal if e['id'] == cid)
    require(receipt['status'] == 'accepted' and event.get('actor') == worker_id
            and event.get('role') == role and event.get('command') == command
            and event.get('type') == command.get('type')
            and type(receipt.get('revision')) is int
            and event.get('revision') == receipt['revision'] <= manifest['revision']
            and event.get('hash') == digest({k: v for k, v in event.items() if k != 'hash'}),
            'Embedded receipt does not match its accepted journal event')
    return observation(receipt, source)


def wait_for_command_receipt(api, *, worker_id, command, pushed_at,
                             monotonic=time.monotonic, sleep=time.sleep):
    """Compose fresh outcome reads with pacing and token-free check diagnostics.

    Keep the returned receipt private: it may contain owner credentials. checks
    is safe to report and records actual elapsed time, source and immutable head.
    """
    checks = []

    def read():
        observed = resolve_receipt(api, worker_id=worker_id, command=command)
        receipt = observed['receipt']
        checks.append({'elapsed_seconds': monotonic() - pushed_at,
                       'coordination_commit': observed['coordination_commit'],
                       'source': observed['source'],
                       'status': receipt['status'] if receipt is not None else 'missing'})
        return receipt

    receipt = wait_for_receipt(read, monotonic=monotonic, sleep=sleep, pushed_at=pushed_at)
    return {'status': receipt['status'] if receipt is not None else 'pending',
            'receipt': receipt, 'checks': checks}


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
