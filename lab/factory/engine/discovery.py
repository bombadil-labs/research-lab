"""Pure, proposal-only literature discovery records and explainable triage.

These are attributed observations, not scientific admissions or graph claims.
The host verifies immutable scan provenance; this module never fetches a source,
runs an experiment, grants authority, or writes a file. Ordinal annotations and
Pareto tiers are a configurable triage heuristic, not a measurement of wetness.
"""
from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
import hashlib
import re
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit, unquote

from machine import ID, SHA, canonical, digest, dt, require

SCAN_SCHEMA = 'lab-discovery-scan-v1'
BACKLOG_SCHEMA = 'lab-discovery-backlog-v1'
AXES = ('memory_futurity', 'remainder_closure', 'observer_representation',
        'compositional_structure', 'cross_domain_transfer')
EXCLUSIONS = ('frozen_short_cycle', 'noise', 'ahistorical', 'trivial_reencoding')
SOURCE_STATES = {'preprint', 'published', 'unverified-announcement', 'disputed', 'retracted'}
READ_STATES = {'full-text', 'abstract-only', 'unavailable'}
CONFIDENCE = {'primary-inspected', 'corroborated', 'uncertain', 'disputed'}
DISPOSITIONS = {'candidate', 'watch', 'archived', 'retracted'}
ARXIV = re.compile(r'(?P<work>(?:\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7}))(?P<version>v[1-9]\d*)?$', re.I)
DOI = re.compile(r'10\.\d{4,9}/\S+$', re.I)


def _text(value, label, limit=4000):
    require(isinstance(value, str) and 0 < len(value.strip()) <= limit,
            label + ' must be bounded nonempty text')
    return value.strip()


def _strings(value, label, *, maximum=32, nonempty=False):
    require(isinstance(value, list) and len(value) <= maximum and (value or not nonempty),
            label + ' must be a bounded list')
    for entry in value:
        _text(entry, label, 2000)


def _timestamp(value, label):
    _text(value, label, 64)
    try:
        return dt(value).astimezone(timezone.utc)
    except (ValueError, TypeError, OverflowError):
        require(False, label + ' needs an ISO timestamp with timezone')


def _date_or_timestamp(value, label):
    _text(value, label, 64)
    try:
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
            return datetime.combine(date.fromisoformat(value), datetime.min.time(), timezone.utc)
        return _timestamp(value, label)
    except (ValueError, TypeError, OverflowError):
        require(False, label + ' needs an ISO date or timestamp')


def _url(value):
    _text(value, 'Source URL', 2000)
    try:
        p = urlsplit(value)
        require(p.scheme == 'https' and bool(p.hostname) and not p.username and not p.password,
                'Public HTTPS source URL without credentials required')
        require(p.hostname not in {'localhost', '127.0.0.1', '::1'}, 'Public source required')
        require(p.port in {None, 443}, 'Unexpected source URL port')
        return p
    except ValueError:
        require(False, 'Malformed source URL')


def _arxiv_parts(value):
    text = value.strip()
    if text.lower().startswith('arxiv:'):
        text = text[6:]
    elif text.startswith('https://'):
        p = _url(text)
        if p.hostname.lower() not in {'arxiv.org', 'www.arxiv.org', 'export.arxiv.org'}:
            return None
        text = re.sub(r'^/(?:abs|pdf|html)/', '', p.path).removesuffix('.pdf')
    else:
        return None
    return ARXIV.fullmatch(text)


def canonical_source_id(value):
    """Normalize explicit identifiers; no fuzzy title-based identity inference."""
    value = _text(value, 'Source ID', 2000)
    arxiv = _arxiv_parts(value)
    if arxiv:
        return 'arxiv:' + arxiv.group('work').lower()
    if value.lower().startswith('arxiv:'):
        require(False, 'Invalid arXiv identifier')
    doi = value[4:] if value.lower().startswith('doi:') else None
    if value.startswith('https://'):
        p = _url(value)
        if p.hostname.lower() in {'doi.org', 'dx.doi.org'}:
            doi = unquote(p.path.lstrip('/'))
        elif p.hostname.lower() in {'arxiv.org', 'www.arxiv.org', 'export.arxiv.org'}:
            require(False, 'Invalid arXiv work URL')
        else:
            query = [(k, v) for k, v in parse_qsl(p.query, keep_blank_values=True)
                     if not k.lower().startswith('utm_') and k.lower() not in {'fbclid', 'gclid'}]
            return urlunsplit(('https', p.hostname.lower(), p.path.rstrip('/') or '/',
                               urlencode(sorted(query)), ''))
    require(doi is not None and DOI.fullmatch(doi), 'Use an explicit arXiv, DOI or HTTPS work ID')
    return 'doi:' + doi.lower()


def candidate_id(value):
    return 'discovery:' + hashlib.sha256(canonical_source_id(value).encode('utf-8')).hexdigest()[:24]


def _evidence(records, label, *, require_accessed=False):
    require(isinstance(records, list) and 0 < len(records) <= 8, label + ' requires bounded source evidence')
    for record in records:
        require(isinstance(record, dict), label + ' evidence must be an object')
        _url(record.get('url'))
        _text(record.get('locator'), label + ' exact locator')
        if require_accessed:
            _timestamp(record.get('accessed_at'), label + ' access date')


def _candidate(candidate, scan_time, now):
    require(isinstance(candidate, dict), 'Candidate must be an object')
    require(not any(k in candidate for k in ('approved', 'research_authorized', 'scientific_verdict',
                                            'experiments_performed', 'lab_verified', 'wetness_score')),
            'Discovery cannot assert scientific admission, validation or intrinsic wetness')
    c = deepcopy(candidate)
    source = c.get('source')
    require(isinstance(source, dict), 'Candidate primary source required')
    original_id = source.get('id')
    source['id'] = canonical_source_id(original_id)
    for key in ('version', 'title', 'locator'):
        _text(source.get(key), 'Source ' + key, 2000)
    source_url = _url(source.get('url'))
    if source_url.hostname.lower() in {'doi.org', 'dx.doi.org'}:
        require(canonical_source_id(source['url']) == source['id'], 'Source DOI ID/URL mismatch')
    for value in (original_id, source['url']):
        parts = _arxiv_parts(value)
        if parts:
            require('arxiv:' + parts.group('work').lower() == source['id'], 'Source work ID/URL mismatch')
            require(not parts.group('version') or parts.group('version').lower() == source['version'].lower(),
                    'Source URL/declared version mismatch')
    if source['id'].startswith('arxiv:'):
        require(re.fullmatch(r'v[1-9]\d*', source['version']) is not None
                or (source['version'] == 'unverified' and c.get('disposition') in {'watch', 'archived', 'retracted'}),
                'Exact arXiv version required for a candidate; unverifiable versions stay on watch')
    published = _date_or_timestamp(source.get('published_at'), 'Source publication date')
    accessed = _timestamp(source.get('accessed_at'), 'Source access date')
    require(accessed <= min(now, scan_time) + timedelta(minutes=5), 'Source observation is in the future')
    require(published <= accessed + timedelta(days=1), 'Publication date is after source access')
    if 'version_date' in source:
        version_date = _date_or_timestamp(source['version_date'], 'Source version date')
        require(published <= version_date <= accessed + timedelta(days=1), 'Invalid source version chronology')
    require(source.get('primary_read') in READ_STATES, 'Explicit primary-source reading status required')
    require(source.get('confidence') in CONFIDENCE, 'Explicit source confidence required')
    if source['confidence'] == 'corroborated':
        _evidence(source.get('corroboration'), 'Corroboration')
    require(c.get('claim_status') in SOURCE_STATES, 'Publication/claim status required; discovery does not certify truth')
    for key in ('source_claim', 'lab_inference', 'prior_art_baseline', 'update_reason'):
        _text(c.get(key), key)
    require(c['source_claim'].strip() != c['lab_inference'].strip(), 'Attribute source claims separately from lab inference')
    require(c.get('contribution_kind') in {'result', 'method', 'negative-result', 'correction'},
            'Contribution kind required')
    for key in ('concepts', 'algorithm_anchors', 'standing_question_ids'):
        _strings(c.get(key, []), key)
        c.setdefault(key, [])
    mappings = c.get('mappings', [])
    require(isinstance(mappings, list) and len(mappings) <= 8, 'Bounded candidate mappings required')
    for mapping in mappings:
        require(isinstance(mapping, dict), 'Mapping must be an object')
        for key in ('from', 'to', 'relation'):
            _text(mapping.get(key), 'Mapping ' + key, 1000)
        for key in ('preconditions', 'losses'):
            _strings(mapping.get(key), 'Mapping ' + key, nonempty=True)
    c.setdefault('mappings', [])
    wet = c.get('wetness')
    require(isinstance(wet, dict) and set(wet) == {'axes', 'exclusions'}, 'Explained wetness profile and exclusion sieve required')
    require(isinstance(wet['axes'], dict) and set(wet['axes']) == set(AXES), 'All wetness axes required')
    for axis, value in wet['axes'].items():
        require(isinstance(value, dict) and set(value) == {'level', 'rationale'}, 'Axis needs level and rationale')
        require(value['level'] is None or (type(value['level']) is int and 0 <= value['level'] <= 3),
                'Axis level is an ordinal 0..3 or null for unknown')
        _text(value['rationale'], axis + ' rationale', 2000)
    require(isinstance(wet['exclusions'], dict) and set(wet['exclusions']) == set(EXCLUSIONS),
            'All exclusion checks required')
    for exclusion, value in wet['exclusions'].items():
        require(isinstance(value, dict) and set(value) == {'status', 'rationale'}, 'Exclusion needs status and rationale')
        require(value['status'] in {'pass', 'fail', 'unknown', 'not-applicable'}, 'Invalid exclusion status')
        _text(value['rationale'], exclusion + ' rationale', 2000)
    first = c.get('first_test')
    require(isinstance(first, dict), 'A bounded proposed test is required')
    for key in ('question', 'test', 'control', 'falsifier', 'cost_estimate'):
        _text(first.get(key), 'Proposed test ' + key, 3000)
    require(c.get('disposition') in DISPOSITIONS, 'Candidate disposition required')
    aliases = c.get('aliases', [])
    _strings(aliases, 'Explicit aliases', maximum=8)
    aliases = sorted(set(canonical_source_id(a) for a in aliases) - {source['id']})
    if aliases:
        evidence = c.get('alias_evidence')
        _evidence(evidence, 'Cross-work alias')
        evidence_ids = {canonical_source_id(e.get('id')) for e in evidence}
        require(set(aliases) <= evidence_ids, 'Each cross-work alias needs explicit source evidence')
        require(source['primary_read'] == 'full-text', 'Cross-work identity requires primary-text inspection')
    c['aliases'] = aliases
    if 'reopening_evidence' in c:
        _evidence(c['reopening_evidence'], 'Reopening', require_accessed=True)
        require(all(_timestamp(e['accessed_at'], 'Reopening access') <= min(now, scan_time) + timedelta(minutes=5)
                    for e in c['reopening_evidence']), 'Reopening evidence is in the future')
    return c


def validate_scan(document, now, policy):
    require(isinstance(document, dict) and document.get('schema') == SCAN_SCHEMA, 'Discovery scan schema required')
    require(document.get('worker_id') == 'SCOUT', 'Only the registered SCOUT source lane may scan')
    require(isinstance(document.get('id'), str) and ID.fullmatch(document['id']), 'Stable scan ID required')
    instant = _timestamp(now, 'Gateway time')
    scanned = _timestamp(document.get('scanned_at'), 'Scan time')
    require(scanned <= instant + timedelta(minutes=5), 'Scan is in the future')
    coverage = document.get('coverage')
    require(isinstance(coverage, dict), 'Discovery coverage required')
    start = _timestamp(coverage.get('window_start'), 'Coverage start')
    end = _timestamp(coverage.get('window_end'), 'Coverage end')
    require(start <= end <= scanned + timedelta(minutes=5), 'Invalid discovery coverage window')
    require(coverage.get('status') in {'complete', 'partial'}, 'Explicit coverage status required')
    query_limit = policy.get('max_search_queries_per_scan', 12)
    require(type(query_limit) is int and 1 <= query_limit <= 32, 'Invalid search-query scan budget')
    _strings(coverage.get('queries'), 'Coverage queries', maximum=query_limit, nonempty=True)
    _strings(coverage.get('limitations'), 'Coverage limitations', maximum=16, nonempty=True)
    checked = coverage.get('primary_sources_checked')
    limit = policy.get('max_primary_sources_per_scan', 15)
    require(type(limit) is int and 1 <= limit <= 30, 'Invalid primary-source scan budget')
    require(type(checked) is int and 0 <= checked <= limit, 'Primary-source count exceeds scan budget')
    candidates = document.get('candidates')
    maximum = policy.get('max_candidates_per_scan', 5)
    require(type(maximum) is int and 1 <= maximum <= 5, 'Invalid candidate scan budget')
    require(isinstance(candidates, list) and len(candidates) <= maximum, 'Too many candidate updates')
    require(checked >= len(candidates), 'Candidate records exceed inspected source count')
    require(len(canonical(document).encode('utf-8')) <= 100_000, 'Discovery scan exceeds bounded size')
    result = deepcopy(document)
    result['candidates'] = [_candidate(c, scanned, instant) for c in candidates]
    identifiers = [c['source']['id'] for c in result['candidates']]
    require(len(set(identifiers)) == len(identifiers), 'One update per canonical work per scan')
    require(not any(k in document for k in ('tasks', 'commands', 'approval', 'experiments', 'methods')),
            'Scan records cannot carry executable research or authority payloads')
    return result


def empty_backlog():
    return {'schema': BACKLOG_SCHEMA, 'authority': 'proposal-only', 'version': 0,
            'updated_at': None, 'items': {}, 'receipts': {}}


def backlog_digest(backlog):
    content = deepcopy(backlog)
    content.pop('digest', None)
    return digest(content)


def _version_order(new, old):
    """Return order, or None when different version labels cannot be ordered."""
    a, b = new['source'], old['source']
    if a['version'] == b['version']:
        return 0
    if b['version'] == 'unverified' and a['version'] != 'unverified':
        return 1
    if a['version'] == 'unverified':
        return -1
    if a['id'] == b['id']:
        av = re.fullmatch(r'v?(\d+(?:\.\d+)*)', a['version'])
        bv = re.fullmatch(r'v?(\d+(?:\.\d+)*)', b['version'])
        if av and bv:
            aa, bb = tuple(map(int, av[1].split('.'))), tuple(map(int, bv[1].split('.')))
            return (aa > bb) - (aa < bb)
    if a.get('version_date') and b.get('version_date'):
        aa = _date_or_timestamp(a['version_date'], 'Version date')
        bb = _date_or_timestamp(b['version_date'], 'Version date')
        return (aa > bb) - (aa < bb) if aa != bb else None
    return None


def _closed(candidate):
    return candidate['disposition'] in {'archived', 'retracted'} or candidate['claim_status'] == 'retracted'


def _adverse_status(candidate):
    if candidate['claim_status'] == 'retracted' or candidate['disposition'] == 'retracted':
        return 'retracted'
    if candidate['claim_status'] == 'disputed' or candidate['source']['confidence'] == 'disputed':
        return 'disputed'
    return None


def _notice(candidate, scan_id, source_ref, observed_at):
    source = candidate['source']
    return {'status': _adverse_status(candidate), 'scan_id': scan_id,
            'source_ref': deepcopy(source_ref), 'observed_at': observed_at,
            'accessed_at': source['accessed_at'], 'source_id': source['id'],
            'source_version': source['version'], 'source_url': source['url'],
            'locator': source['locator'], 'source_claim': candidate['source_claim'],
            'candidate_digest': digest(candidate), 'semantic_digest': _semantic_digest(candidate)}


def _fresh_reinstatement(candidate, boundary):
    """A new version alone cannot silently erase a retraction or dispute."""
    source = candidate['source']
    return (source['primary_read'] == 'full-text'
            and source['confidence'] in {'primary-inspected', 'corroborated'}
            and any(_timestamp(e['accessed_at'], 'Reinstatement access')
                    > _timestamp(boundary, 'Adverse notice access')
                    for e in candidate.get('reopening_evidence', [])))


def _semantic_digest(candidate):
    semantic = deepcopy(candidate)
    semantic.pop('update_reason', None)
    semantic['source'].pop('accessed_at', None)
    return digest(semantic)


def _source_ref(ref, scan_id):
    require(isinstance(ref, dict), 'Immutable scan source reference required')
    require(ref.get('repository') == 'bombadil-labs/research-lab'
            and ref.get('branch') == 'research/discovery-scout', 'Wrong discovery provenance lane')
    require(isinstance(ref.get('commit'), str) and SHA.fullmatch(ref['commit'])
            and isinstance(ref.get('blob_sha'), str) and SHA.fullmatch(ref['blob_sha']), 'Immutable scan commit/blob required')
    require(ref.get('path') == 'lab/factory/discovery/scans/' + scan_id + '.json', 'Scan ID/path mismatch')


def ingest(backlog, scan, source_ref, now, policy):
    """Admit one immutable observation; return a new backlog with its receipt."""
    require(isinstance(backlog, dict) and backlog.get('schema') == BACKLOG_SCHEMA
            and backlog.get('authority') == 'proposal-only', 'Proposal-only backlog required')
    normalized = validate_scan(scan, now, policy)
    _source_ref(source_ref, scan['id'])
    fingerprint = digest(scan)
    previous = backlog['receipts'].get(scan['id'])
    if previous:
        stable_keys = ('repository', 'branch', 'path', 'blob_sha')
        require(previous['scan_digest'] == fingerprint
                and all(previous['source_ref'][key] == source_ref[key] for key in stable_keys),
                'Immutable scan ID reused with changed payload or provenance')
        return deepcopy(backlog)
    out = deepcopy(backlog)
    counts = dict.fromkeys(('new', 'updated', 'unchanged', 'stale', 'blocked_reopen'), 0)
    for c in normalized['candidates']:
        work = c['source']['id']
        explicit_ids = {work, *c['aliases']}
        matches = [item for item in out['items'].values()
                   if explicit_ids & {item['work_id'], *item['aliases']}]
        require(len(matches) <= 1, 'Alias would merge existing distinct candidates; front-desk reconciliation required')
        item = matches[0] if matches else None
        disposition = 'new'
        update_current = True
        new_notice = None
        cleared_notice = None
        if item:
            old = item['current']
            order = _version_order(c, old)
            observation_newer = (_timestamp(c['source']['accessed_at'], 'Source access')
                                 >= _timestamp(old['source']['accessed_at'], 'Previous source access')
                                 and _timestamp(normalized['scanned_at'], 'Scan observation')
                                 >= _timestamp(item['observed_at'], 'Previous observation'))
            notice = item.get('adverse_notice')
            if not notice and _adverse_status(old):
                notice = _notice(old, item['history'][-1]['scan_id'], item['source_ref'], item['observed_at'])
            notice_boundary = (notice.get('latest_observation', notice) if notice else None)
            notice_newer = (not notice or (
                _timestamp(c['source']['accessed_at'], 'Notice source access')
                >= _timestamp(notice_boundary['accessed_at'], 'Previous notice source access')
                and _timestamp(normalized['scanned_at'], 'Notice observation')
                >= _timestamp(notice_boundary['observed_at'], 'Previous notice observation')))
            adverse = _adverse_status(c)
            if adverse and observation_newer and notice_newer:
                # A newer allegation of retraction/dispute is operationally
                # relevant even when its exact paper version is unverified.
                # Quarantine it separately, preserving the known source version.
                if notice and notice_boundary.get('semantic_digest') == _semantic_digest(c):
                    disposition = 'unchanged'
                    update_current = False
                elif notice and notice['status'] == 'retracted' and adverse == 'disputed':
                    # Preserve the stronger retraction and the later dispute's
                    # own provenance/clock; clearing either needs newer evidence.
                    disposition = 'updated'
                    new_notice = deepcopy(notice)
                    new_notice['latest_observation'] = _notice(c, scan['id'], source_ref, normalized['scanned_at'])
                    update_current = False
                else:
                    disposition = 'updated'
                    new_notice = _notice(c, scan['id'], source_ref, normalized['scanned_at'])
                    update_current = order is not None and order >= 0
            elif not observation_newer or not notice_newer:
                disposition = 'stale'
            elif notice and not adverse:
                if order is None or order < 0:
                    disposition = 'stale'
                elif _fresh_reinstatement(c, notice_boundary['accessed_at']):
                    disposition = 'updated'
                    cleared_notice = deepcopy(notice)
                else:
                    disposition = 'blocked_reopen'
            elif _semantic_digest(c) == _semantic_digest(old):
                disposition = 'unchanged'
            elif order is None or order < 0:
                disposition = 'stale'
            elif _closed(old) and not _closed(c):
                evidence = c.get('reopening_evidence', [])
                new_evidence = any(_timestamp(e['accessed_at'], 'Reopening access')
                                   > _timestamp(old['source']['accessed_at'], 'Previous source access') for e in evidence)
                disposition = ('updated' if (order > 0 or new_evidence)
                               and c['source']['primary_read'] == 'full-text' else 'blocked_reopen')
            else:
                disposition = 'updated'
        else:
            identity = candidate_id(work)
            require(identity not in out['items'], 'Candidate identity collision')
            item = {'id': identity, 'work_id': work, 'aliases': [], 'history': []}
            out['items'][identity] = item
            if _adverse_status(c):
                new_notice = _notice(c, scan['id'], source_ref, normalized['scanned_at'])
        counts[disposition] += 1
        history = {'scan_id': scan['id'], 'observed_at': normalized['scanned_at'],
                   'source_ref': deepcopy(source_ref), 'candidate_digest': digest(c),
                   'source_id': work, 'source_version': c['source']['version'],
                   'claim_status': c['claim_status'], 'disposition': disposition}
        if new_notice:
            item['adverse_notice'] = new_notice
            history['adverse_notice_status'] = new_notice['status']
        if cleared_notice:
            item.pop('adverse_notice', None)
            history['cleared_adverse_notice'] = cleared_notice
        item['history'].append(history)  # Full text remains in the immutable source scan.
        if disposition in {'new', 'updated'} and update_current:
            item['current'] = c
            item['observed_at'] = normalized['scanned_at']
            item['source_ref'] = deepcopy(source_ref)
            item['aliases'] = sorted(({*item['aliases'], *explicit_ids}) - {item['work_id']})
    out['version'] += 1
    out['updated_at'] = now
    out['receipts'][scan['id']] = {
        'schema': 'lab-discovery-receipt-v1', 'scan_id': scan['id'], 'status': 'accepted',
        'scan_digest': fingerprint, 'source_ref': deepcopy(source_ref), 'recorded_at': now,
        'backlog_version': out['version'], 'counts': counts, 'coverage': deepcopy(normalized['coverage'])}
    return out


def _readiness(c):
    reasons = []
    if c['claim_status'] == 'retracted' or c['disposition'] == 'retracted':
        return 'retracted', ['Retraction retained; not eligible for scoping.']
    if c['disposition'] == 'archived':
        return 'archived', ['Archived lead; reopening requires a new version or new source evidence.']
    if c['disposition'] != 'candidate':
        reasons.append('Scanner retained this lead on watch.')
    if c['source']['primary_read'] != 'full-text':
        reasons.append('Primary full text has not been inspected.')
    if c['source']['version'] == 'unverified':
        reasons.append('The exact source version has not been verified.')
    if c['source']['confidence'] not in {'primary-inspected', 'corroborated'}:
        reasons.append('Source confidence is uncertain or disputed.')
    if c['claim_status'] in {'unverified-announcement', 'disputed'}:
        reasons.append('The source claim remains an unverified announcement or disputed.')
    if any(v['status'] == 'fail' for v in c['wetness']['exclusions'].values()):
        reasons.append('At least one declared exclusion applies.')
    if not any((v['level'] or 0) > 0 for v in c['wetness']['axes'].values()):
        reasons.append('No affirmative conceptual potential has been identified.')
    return ('watch', reasons) if reasons else ('ready-to-scope', [])


def ranked_candidates(backlog):
    """Deterministic Pareto layers, without an aggregate scientific score.

    Unknown annotations are below a known ordinal only for triage ordering;
    the stored value remains null. Source confidence is a separate eligibility
    gate, not a numerical multiplier. Within a Pareto layer, IDs break ties.
    """
    result = []
    for item in backlog['items'].values():
        c = deepcopy(item['current'])
        readiness, reasons = _readiness(c)
        notice = item.get('adverse_notice')
        if notice:
            readiness = 'retracted' if notice['status'] == 'retracted' else 'watch'
            reasons = ['An unresolved ' + notice['status'] + ' notice holds this work pending explicit reinstatement evidence.']
            c['adverse_notice'] = deepcopy(notice)
        c.update(id=item['id'], work_id=item['work_id'], aliases=deepcopy(item['aliases']),
                 observed_at=item['observed_at'], source_ref=deepcopy(item['source_ref']),
                 readiness=readiness, readiness_reasons=reasons, pareto_tier=None)
        result.append(c)
    def vector(c):
        return tuple(-1 if c['wetness']['axes'][axis]['level'] is None
                     else c['wetness']['axes'][axis]['level'] for axis in AXES)
    def dominates(a, b):
        va, vb = vector(a), vector(b)
        return all(x >= y for x, y in zip(va, vb)) and any(x > y for x, y in zip(va, vb))
    # Watch leads still have useful conceptual order, without competing with
    # candidates that passed the source-reading and readiness gates.
    for scope in ('ready-to-scope', 'watch'):
        remaining = [c for c in result if c['readiness'] == scope]
        tier = 1
        while remaining:
            front = [c for c in remaining if not any(dominates(other, c) for other in remaining)]
            for c in front:
                c['pareto_tier'] = tier
                c['pareto_scope'] = scope
            selected = {c['id'] for c in front}
            remaining = [c for c in remaining if c['id'] not in selected]
            tier += 1
    buckets = {'ready-to-scope': 0, 'watch': 1, 'archived': 2, 'retracted': 3}
    return sorted(result, key=lambda c: (buckets[c['readiness']], c['pareto_tier'] or 0, c['work_id'], c['id']))
