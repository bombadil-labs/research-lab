"""Trusted ingestion of proposal-only literature observations, outside POOL.

The scout writes immutable scan files. This host alone writes the backlog and
receipts. It never executes source code, fetches publication URLs, changes a
research task, or promotes a claim into the scientific graph.
"""
from copy import deepcopy
import hashlib
import json
from pathlib import PurePosixPath
from urllib.parse import quote

from machine import ID, SHA, Rejected, canonical, digest, dt, require
from repository_identity import CANONICAL_REPOSITORY

POLICY_PATH = 'lab/factory/DISCOVERY.json'
BACKLOG_PATH = 'lab/factory/discovery/BACKLOG.json'
RECEIPT_PREFIX = 'lab/factory/discovery/receipts/'
SCAN_PREFIX = 'lab/factory/discovery/scans/'
SCOUT_BRANCH = 'research/discovery-scout'
COORD = 'research/project-coordination'


def validate_policy(policy):
    require(isinstance(policy, dict) and policy.get('schema') == 'lab-discovery-policy-v1',
            'Discovery policy schema required')
    require(policy.get('proposal_only') is True and policy.get('experiments_allowed') is False,
            'Discovery cannot authorize experimental work')
    require(policy.get('worker_id') == 'SCOUT' and policy.get('branch') == SCOUT_BRANCH,
            'Unexpected discovery identity or branch')
    require(policy.get('backlog_path') == BACKLOG_PATH, 'Unexpected discovery projection path')
    for key, maximum in [('max_candidates_per_scan', 5), ('max_primary_sources_per_scan', 15),
                         ('max_pending_scans_per_wake', 20)]:
        require(type(policy.get(key)) is int and 0 < policy[key] <= maximum,
                'Invalid discovery bound: ' + key)
    return policy


def publication_allowed(state, control, admission):
    return (control.get('enabled') is True and admission.get('enabled') is True
            and state.get('_engine', {}).get('mode') in {'running', 'ideating', 'awaiting_approval'})


def run(api, state, control, admission, now):
    """Process a bounded durable inbox; no research capacity or POOL mutation."""
    if not publication_allowed(state, control, admission):
        return {'status': 'paused', 'processed': 0}
    main = api.head('main')
    policy, policy_blob = api.json(main, POLICY_PATH)
    if policy is None or policy.get('enabled') is not True:
        return {'status': 'disabled', 'processed': 0}
    validate_policy(policy)
    policy_ref = {'repository': CANONICAL_REPOSITORY, 'commit': main, 'path': POLICY_PATH,
                  'blob_sha': policy_blob}
    from discovery import empty_backlog, ingest, ranked_candidates, backlog_digest
    backlog, old_sha = api.json(COORD, BACKLOG_PATH)
    backlog = empty_backlog() if backlog is None else backlog
    require(backlog.get('schema') == 'lab-discovery-backlog-v1'
            and backlog.get('authority') == 'proposal-only', 'Invalid discovery backlog')
    if old_sha is not None:
        require(backlog.get('digest') == backlog_digest(backlog),
                'Existing discovery backlog digest mismatch; preserve and reconcile')
    original = deepcopy(backlog)
    head = api.request('GET', 'git/ref/heads/' + quote(SCOUT_BRANCH, safe='/'))
    processed = []
    if head:
        commit = head.get('object', {}).get('sha')
        require(isinstance(commit, str) and SHA.fullmatch(commit), 'Invalid scout branch head')
        tree = api.request('GET', 'git/trees/' + commit + '?recursive=1')
        require(tree and not tree.get('truncated'), 'Discovery tree truncated; coverage unknown')
        items = [entry for entry in tree['tree'] if entry.get('path', '').startswith(SCAN_PREFIX)
                 and entry.get('path', '').endswith('.json')]
        for item in sorted(items, key=lambda entry: entry['path']):
            path = item['path']; sid = PurePosixPath(path).stem
            require(path == SCAN_PREFIX + sid + '.json' and ID.fullmatch(sid),
                    'Discovery scan must have a unique flat ID path')
            require(item.get('type') == 'blob' and item.get('mode') == '100644'
                    and SHA.fullmatch(item.get('sha', '')), 'Discovery scan must be regular text')
            prior = backlog['receipts'].get(sid)
            if prior:
                require(prior['source_ref']['blob_sha'] == item['sha'],
                        'Previously consumed discovery scan was modified')
                continue
            if len(processed) >= policy['max_pending_scans_per_wake']:
                break
            source_ref = {'repository': CANONICAL_REPOSITORY, 'branch': SCOUT_BRANCH,
                          'commit': commit, 'path': path, 'blob_sha': item['sha']}
            try:
                raw, blob = api.read(commit, path)
                require(blob == item['sha'] and isinstance(raw, str)
                        and len(raw.encode('utf-8')) <= 100_000, 'Invalid or oversized scan blob')
                scan = json.loads(raw)
                require(isinstance(scan, dict) and scan.get('id') == sid, 'Scan filename/ID mismatch')
                backlog = ingest(backlog, scan, source_ref, now, policy)
            except (Rejected, ValueError, TypeError, KeyError) as error:
                # Malformed observations are not research failures. Record their
                # exact input and reject once, leaving prior candidates intact.
                backlog = deepcopy(backlog)
                backlog['version'] += 1
                backlog['updated_at'] = now
                backlog['receipts'][sid] = {
                    'schema': 'lab-discovery-receipt-v1', 'scan_id': sid, 'status': 'rejected',
                    'reason': str(error), 'source_ref': source_ref, 'recorded_at': now,
                    'backlog_version': backlog['version']}
            backlog['receipts'][sid]['policy_ref'] = deepcopy(policy_ref)
            processed.append(sid)
    # The immutable main policy is the attribution for this triage heuristic,
    # not a scientific measurement or verification of the source's assertions.
    ranked = ranked_candidates(backlog)
    backlog['ranking'] = [{'id': row['id'], 'readiness': row['readiness'],
                           'pareto_scope': row.get('pareto_scope'),
                           'pareto_tier': row['pareto_tier']} for row in ranked]
    accepted = [r for r in backlog['receipts'].values() if r['status'] == 'accepted']
    successful = [r for r in accepted if r.get('coverage', {}).get('status') == 'complete']
    backlog['latest_successful_scan'] = (max(successful, key=lambda r: dt(r['coverage']['window_end']))['scan_id']
                                         if successful else None)
    backlog['ranking_policy'] = {'schema': 'lab-discovery-ranking-policy-v1',
                                  'policy_ref': policy_ref, 'policy_digest': digest(policy)}
    # Avoid a refresh solely because an unrelated main commit changed. The
    # existing policy pin remains valid when its content is identical.
    if original.get('ranking_policy', {}).get('policy_digest') == digest(policy):
        backlog['ranking_policy'] = original['ranking_policy']
    backlog['digest'] = backlog_digest(backlog)
    if backlog != original:
        require(len((json.dumps(backlog, indent=2) + '\n').encode('utf-8')) < 7_500_000,
                'Discovery backlog requires archival maintenance before growth')
        result = api.put(COORD, BACKLOG_PATH, backlog, old_sha,
                         'discovery: project source-backed candidates; no research authorization')
        committed = result.get('commit', {}).get('sha')
        require(isinstance(committed, str) and SHA.fullmatch(committed), 'Backlog commit missing')
        readback, _ = api.json(committed, BACKLOG_PATH)
        require(readback == backlog, 'Backlog publication uncertain; recover receipts before retrying')
    # Embedded receipts are canonical with the backlog transaction. Repair all
    # missing standalone receipts after a crash without reingesting a scan.
    # One tree read verifies existing receipt blobs, rather than one network
    # request per historical scan on every ordinary research wake.
    receipt_tree = api.request('GET', 'git/trees/' + api.head(COORD) + '?recursive=1')
    require(receipt_tree and not receipt_tree.get('truncated'), 'Receipt tree unavailable; retry exact scans')
    receipt_entries = {entry['path']: entry for entry in receipt_tree['tree']
                       if entry.get('path', '').startswith(RECEIPT_PREFIX)}
    repaired = 0
    for sid, receipt in sorted(backlog['receipts'].items()):
        path = RECEIPT_PREFIX + sid + '.json'
        entry = receipt_entries.get(path)
        if entry is None:
            if repaired >= policy['max_pending_scans_per_wake']:
                continue
            api.put(COORD, path, receipt,
                    message='discovery: publish exact ingestion receipt')
            repaired += 1
        else:
            raw = (json.dumps(receipt, indent=2) + '\n').encode('utf-8')
            expected = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
            require(entry.get('type') == 'blob' and entry.get('mode') == '100644'
                    and entry.get('sha') == expected, 'Conflicting discovery receipt')
    return {'status': 'processed', 'processed': len(processed), 'scan_ids': processed,
            'backlog_version': backlog['version'], 'candidates': len(backlog['items'])}


def capture_context(api, main_commit, open_ids=None):
    """Pin external leads separately from reviewed internal scientific evidence."""
    policy, _ = api.json(main_commit, POLICY_PATH)
    if policy is None or policy.get('enabled') is not True:
        return None
    validate_policy(policy)
    coord = api.head(COORD)
    backlog, _ = api.json(coord, BACKLOG_PATH)
    if backlog is None:
        return {'schema': 'lab-discovery-context-v1', 'status': 'not-yet-projected',
                'proposal_only': True, 'candidates': []}
    from discovery import ranked_candidates, backlog_digest
    require(backlog.get('schema') == 'lab-discovery-backlog-v1'
            and backlog.get('authority') == 'proposal-only'
            and backlog.get('digest') == backlog_digest(backlog), 'Invalid discovery snapshot')
    rows = ranked_candidates(backlog)
    if open_ids is not None:
        # Keep genuine standing-question leads from being crowded out by a
        # larger unrelated neighborhood; all leads remain in the full backlog.
        rows.sort(key=lambda row: not bool(set(row.get('standing_question_ids', [])) & set(open_ids)))
    candidates = [{'id': row['id'], 'work_id': row['work_id'],
                   'source_version': row['source']['version'],
                   'source_ref': deepcopy(row['source_ref']),
                   'standing_question_ids': list(row.get('standing_question_ids', [])),
                   'readiness': row['readiness'], 'pareto_scope': row.get('pareto_scope'),
                   'pareto_tier': row['pareto_tier']}
                  for row in rows if row['readiness'] in {'ready-to-scope', 'watch'}]
    return {'schema': 'lab-discovery-context-v1', 'status': 'pinned', 'proposal_only': True,
            'backlog_ref': {'repository': CANONICAL_REPOSITORY, 'commit': coord, 'path': BACKLOG_PATH},
            'backlog_digest': backlog['digest'], 'candidates': candidates[:50]}


def verify_proposal_discoveries(result, context, open_ids):
    """External discovery never replaces required reviewed lab synthesis."""
    discovery = context.get('discovery_context')
    cited = any(option.get('discovery_candidate_ids') for option in result.get('options', []))
    if discovery is None:
        require(not cited, 'No discovery snapshot was pinned for this ideator')
        return
    require(discovery.get('proposal_only') is True, 'Invalid discovery authority')
    if cited:
        require(discovery.get('status') == 'pinned'
                and result.get('discovery_backlog_ref') == discovery['backlog_ref'],
                'Proposal must cite its original discovery snapshot')
    known = {candidate['id']: candidate for candidate in discovery['candidates']}
    for option in result.get('options', []):
        ids = option.get('discovery_candidate_ids', [])
        require(isinstance(ids, list) and len(ids) <= 5
                and all(isinstance(cid, str) for cid in ids) and len(set(ids)) == len(ids),
                'Invalid discovery references')
        for cid in ids:
            require(cid in known, 'Discovery candidate absent from admitted snapshot')
            require(set(known[cid]['standing_question_ids']) & set(option.get('standing_question_ids', [])) & open_ids,
                    'Discovery lead has no declared link to this open standing question')
        if ids:
            require(isinstance(option.get('discovery_rationale'), str)
                    and bool(option['discovery_rationale'].strip()),
                    'Explain the discovery contribution and remaining uncertainty')
