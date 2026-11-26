"""Discovery triage contracts; synthetic records are not scientific findings."""
from copy import deepcopy
from pathlib import Path
import sys
from unittest import TestCase

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import Rejected
from discovery import (AXES, EXCLUSIONS, SCAN_SCHEMA, canonical_source_id,
                       candidate_id, empty_backlog, ingest, ranked_candidates,
                       validate_scan, backlog_digest)

NOW = '2026-11-26T20:00:00Z'
LATER = '2026-11-27T20:00:00Z'
POLICY = {'max_candidates_per_scan': 5, 'max_primary_sources_per_scan': 15}


def candidate(work='2611.00001', *, levels=(2, 2, 2, 2, 2), version='v1', accessed=NOW):
    return {
        'source': {'id': 'arxiv:' + work, 'version': version,
                   'url': 'https://arxiv.org/abs/' + work,
                   'title': 'Synthetic source fixture; not an actual literature claim',
                   'published_at': '2026-11-01', 'accessed_at': accessed,
                   'locator': 'Fixture section 2', 'primary_read': 'full-text',
                   'confidence': 'primary-inspected'},
        'claim_status': 'preprint',
        'source_claim': 'The fixture author reports a restricted representation correspondence.',
        'lab_inference': 'A bounded composition control might distinguish retained information.',
        'prior_art_baseline': 'No novelty assessment; fixture only.',
        'contribution_kind': 'method',
        'concepts': ['representation', 'memory'], 'algorithm_anchors': [], 'mappings': [],
        'standing_question_ids': [], 'aliases': [],
        'wetness': {'axes': {axis: {'level': level, 'rationale': 'Synthetic triage rationale.'}
                             for axis, level in zip(AXES, levels)},
                    'exclusions': {key: {'status': 'not-applicable',
                                         'rationale': 'This fixture tests the ingestion contract.'}
                                   for key in EXCLUSIONS}},
        'first_test': {'question': 'Which information survives the declared composition?',
                       'test': 'Propose a fixed two-map finite example.',
                       'control': 'Compare the full representation on the same example.',
                       'falsifier': 'Stop if the proposed distinction already follows from the source.',
                       'cost_estimate': 'Unknown until the source-defined design is frozen.'},
        'disposition': 'candidate', 'update_reason': 'Initial synthetic fixture.'}


def scan(identifier='SCOUT-test-1', candidates=None, at=NOW, status='complete'):
    candidates = [candidate(accessed=at)] if candidates is None else candidates
    return {'schema': SCAN_SCHEMA, 'id': identifier, 'worker_id': 'SCOUT',
            'scanned_at': at,
            'coverage': {'window_start': '2026-11-01T00:00:00Z', 'window_end': at,
                         'queries': ['Synthetic query; no live search asserted.'],
                         'limitations': ['A deterministic schema evaluation only.'],
                         'status': status, 'primary_sources_checked': len(candidates)},
            'candidates': candidates}


def source_ref(document):
    return {'repository': 'bombadil-labs/research-lab', 'branch': 'research/discovery-scout',
            'commit': 'a' * 40, 'path': 'lab/factory/discovery/scans/' + document['id'] + '.json',
            'blob_sha': 'b' * 40}


def add(backlog, document, now=None):
    return ingest(backlog, document, source_ref(document), now or document['scanned_at'], POLICY)


class Discovery(TestCase):
    def test_source_identity_normalizes_versions_and_url_forms_without_fuzzy_titles(self):
        forms = ['arxiv:2611.00001v2', 'https://arxiv.org/abs/2611.00001v2',
                 'https://arxiv.org/pdf/2611.00001v2.pdf',
                 'https://arxiv.org/html/2611.00001v2', 'arxiv:2611.00001']
        self.assertEqual({canonical_source_id(x) for x in forms}, {'arxiv:2611.00001'})
        self.assertEqual({candidate_id(x) for x in forms}, {candidate_id(forms[0])})
        self.assertEqual(canonical_source_id('https://doi.org/10.1234/ABC'), 'doi:10.1234/abc')
        self.assertEqual(canonical_source_id('https://Example.org/paper/?utm_source=feed&part=2#top'),
                         'https://example.org/paper?part=2')
        self.assertEqual(canonical_source_id('arxiv:math/0101022v2'), 'arxiv:math/0101022')
        with self.assertRaises(Rejected): canonical_source_id('A similar title')

    def test_ingest_is_pure_and_receipt_retry_is_idempotent_across_new_branch_heads(self):
        original = empty_backlog(); document = scan(); saved = deepcopy(document)
        admitted = add(original, document)
        self.assertEqual(original, empty_backlog())
        self.assertEqual(document, saved)
        self.assertEqual(admitted['receipts'][document['id']]['counts']['new'], 1)
        ref = {**source_ref(document), 'commit': 'c' * 40}
        self.assertEqual(ingest(admitted, document, ref, NOW, POLICY), admitted)
        self.assertEqual(backlog_digest(admitted), backlog_digest(deepcopy(admitted)))
        persisted = {**admitted, 'digest': backlog_digest(admitted)}
        self.assertEqual(backlog_digest(persisted), persisted['digest'])
        changed = deepcopy(document); changed['candidates'][0]['source_claim'] += ' Changed.'
        with self.assertRaises(Rejected): add(admitted, changed)
        changed_ref = {**ref, 'blob_sha': 'd' * 40}
        with self.assertRaises(Rejected): ingest(admitted, document, changed_ref, NOW, POLICY)

    def test_reread_and_duplicate_url_are_no_new_discovery(self):
        backlog = add(empty_backlog(), scan())
        same = candidate(accessed=LATER)
        same['source']['id'] = 'https://arxiv.org/pdf/2611.00001v1.pdf'
        same['source']['url'] = 'https://arxiv.org/abs/2611.00001'
        same['update_reason'] = 'Rechecked without a material change.'
        later = add(backlog, scan('SCOUT-repeat', [same], at=LATER))
        self.assertEqual(len(later['items']), 1)
        self.assertEqual(later['receipts']['SCOUT-repeat']['counts']['unchanged'], 1)
        item = next(iter(later['items'].values()))
        self.assertEqual(len(item['history']), 2)
        self.assertNotIn('candidate', item['history'][-1])
        self.assertEqual(item['source_ref'], next(iter(backlog['items'].values()))['source_ref'])

    def test_version_regression_and_out_of_order_observations_cannot_erase_current(self):
        first = add(empty_backlog(), scan(candidates=[candidate(version='v2')]))
        v3 = candidate(version='v3', accessed=LATER)
        newer = add(first, scan('SCOUT-v3', [v3], at=LATER))
        stale = candidate(version='v1', accessed=LATER)
        old_version = add(newer, scan('SCOUT-v1-late', [stale], at=LATER))
        self.assertEqual(next(iter(old_version['items'].values()))['current']['source']['version'], 'v3')
        self.assertEqual(old_version['receipts']['SCOUT-v1-late']['counts']['stale'], 1)
        old_observation = candidate(version='v3'); old_observation['lab_inference'] = 'An earlier inference.'
        older = add(old_version, scan('SCOUT-old-observation', [old_observation]), now=LATER)
        self.assertEqual(next(iter(older['items'].values()))['current'], v3)
        self.assertEqual(older['receipts']['SCOUT-old-observation']['counts']['stale'], 1)

    def test_unknown_version_is_visible_on_watch_and_later_verification_can_resolve_it(self):
        unresolved = candidate(version='unverified')
        unresolved['source'].update(primary_read='abstract-only', confidence='uncertain')
        unresolved['disposition'] = 'watch'
        backlog = add(empty_backlog(), scan(candidates=[unresolved]))
        self.assertEqual(ranked_candidates(backlog)[0]['readiness'], 'watch')
        verified = candidate(accessed=LATER)
        resolved = add(backlog, scan('SCOUT-verified', [verified], at=LATER))
        self.assertEqual(ranked_candidates(resolved)[0]['readiness'], 'ready-to-scope')
        unresolved['disposition'] = 'candidate'
        with self.assertRaises(Rejected): validate_scan(scan(candidates=[unresolved]), NOW, POLICY)

    def test_retractions_and_archive_require_material_evidence_before_reopening(self):
        for disposition in ('retracted', 'archived'):
            with self.subTest(disposition=disposition):
                closed = candidate(); closed['disposition'] = disposition
                if disposition == 'retracted': closed['claim_status'] = 'retracted'
                backlog = add(empty_backlog(), scan(candidates=[closed]))
                reopen = candidate(accessed=LATER)
                refused = add(backlog, scan('SCOUT-reopen', [reopen], at=LATER))
                self.assertEqual(refused['receipts']['SCOUT-reopen']['counts']['blocked_reopen'], 1)
                self.assertEqual(ranked_candidates(refused)[0]['readiness'], disposition)
                reopen['reopening_evidence'] = [{'url': 'https://example.org/correction',
                                                  'locator': 'Corrected version statement', 'accessed_at': LATER}]
                resolved = add(refused, scan('SCOUT-corrected', [reopen], at=LATER))
                self.assertEqual(ranked_candidates(resolved)[0]['readiness'], 'ready-to-scope')
                self.assertEqual(len(next(iter(resolved['items'].values()))['history']), 3)
                fresh = candidate(version='v2', accessed=LATER)
                new_version = add(backlog, scan('SCOUT-new-version', [fresh], at=LATER))
                self.assertEqual(ranked_candidates(new_version)[0]['readiness'],
                                 'ready-to-scope' if disposition == 'archived' else 'retracted')

    def test_newer_unverified_adverse_notice_quarantines_known_version_until_explicit_reinstatement(self):
        cheerful_at = '2026-11-28T20:00:00Z'
        reinstated_at = '2026-11-29T20:00:00Z'
        for adverse in ('retracted', 'disputed'):
            with self.subTest(adverse=adverse):
                original = add(empty_backlog(), scan(candidates=[candidate(version='v2')]))
                notice = candidate(version='unverified', accessed=LATER)
                notice['source'].update(primary_read='abstract-only', confidence='uncertain')
                notice.update(disposition='watch', claim_status=adverse,
                              source_claim='A newer primary notice reports a ' + adverse + ' status.')
                held = add(original, scan('SCOUT-adverse', [notice], at=LATER))
                record = next(iter(held['items'].values()))
                self.assertEqual(record['current']['source']['version'], 'v2')
                self.assertEqual(record['source_ref'], next(iter(original['items'].values()))['source_ref'])
                self.assertEqual(record['adverse_notice']['source_version'], 'unverified')
                self.assertEqual(record['adverse_notice']['source_ref']['path'],
                                 'lab/factory/discovery/scans/SCOUT-adverse.json')
                self.assertEqual(ranked_candidates(held)[0]['readiness'],
                                 'retracted' if adverse == 'retracted' else 'watch')
                self.assertEqual(held['receipts']['SCOUT-adverse']['counts']['updated'], 1)
                cheerful = candidate(version='v3', accessed=cheerful_at)
                unsubstantiated = add(held, scan('SCOUT-cheerful', [cheerful], at=cheerful_at))
                self.assertEqual(unsubstantiated['receipts']['SCOUT-cheerful']['counts']['blocked_reopen'], 1)
                self.assertEqual(next(iter(unsubstantiated['items'].values()))['current']['source']['version'], 'v2')
                cheerful['source']['accessed_at'] = reinstated_at
                cheerful['reopening_evidence'] = [{'url': 'https://example.org/reinstatement',
                    'locator': 'Explicit resolution of the prior adverse notice.', 'accessed_at': reinstated_at}]
                restored = add(unsubstantiated, scan('SCOUT-reinstated', [cheerful], at=reinstated_at))
                self.assertEqual(ranked_candidates(restored)[0]['readiness'], 'ready-to-scope')
                item = next(iter(restored['items'].values()))
                self.assertEqual(item['current']['source']['version'], 'v3')
                self.assertNotIn('adverse_notice', item)
                self.assertEqual(item['history'][-1]['cleared_adverse_notice']['status'], adverse)
                # A late arrival of an older observation cannot re-quarantine it.
                stale = add(restored, scan('SCOUT-stale-adverse', [notice], at=LATER), now=reinstated_at)
                self.assertEqual(stale['receipts']['SCOUT-stale-adverse']['counts']['stale'], 1)
                self.assertEqual(ranked_candidates(stale)[0]['readiness'], 'ready-to-scope')

    def test_resolvable_doi_url_must_agree_with_declared_work_identity(self):
        c = candidate()
        c['source'].update(id='doi:10.1234/source-a', url='https://doi.org/10.9999/source-b')
        with self.assertRaises(Rejected): validate_scan(scan(candidates=[c]), NOW, POLICY)
        c['source']['url'] = 'https://doi.org/10.1234/SOURCE-A'
        validate_scan(scan(candidates=[c]), NOW, POLICY)
        c['source']['url'] = 'https://publisher.example.org/paper/123'
        validate_scan(scan(candidates=[c]), NOW, POLICY)

    def test_repeated_adverse_notice_is_noop_and_later_dispute_cannot_weaken_retraction(self):
        next_day = '2026-11-28T20:00:00Z'
        last_day = '2026-11-29T20:00:00Z'
        prior = add(empty_backlog(), scan(candidates=[candidate(version='v2')]))
        notice = candidate(version='unverified', accessed=LATER)
        notice['source'].update(primary_read='abstract-only', confidence='uncertain')
        notice.update(claim_status='retracted', disposition='watch')
        held = add(prior, scan('SCOUT-retraction', [notice], at=LATER))
        notice['source']['accessed_at'] = next_day
        repeated = add(held, scan('SCOUT-repeated-notice', [notice], at=next_day))
        self.assertEqual(repeated['receipts']['SCOUT-repeated-notice']['counts']['unchanged'], 1)
        notice['claim_status'] = 'disputed'
        disputed = add(repeated, scan('SCOUT-later-dispute', [notice], at=next_day))
        self.assertEqual(ranked_candidates(disputed)[0]['readiness'], 'retracted')
        active = next(iter(disputed['items'].values()))['adverse_notice']
        self.assertEqual(active['scan_id'], 'SCOUT-retraction')
        self.assertEqual(active['latest_observation']['scan_id'], 'SCOUT-later-dispute')
        cheerful = candidate(version='v3', accessed=last_day)
        cheerful['reopening_evidence'] = [{'url': 'https://example.org/old-resolution',
            'locator': 'Evidence preceding the latest dispute.', 'accessed_at': LATER}]
        still_held = add(disputed, scan('SCOUT-old-reinstatement', [cheerful], at=last_day))
        self.assertEqual(still_held['receipts']['SCOUT-old-reinstatement']['counts']['blocked_reopen'], 1)
        self.assertEqual(ranked_candidates(still_held)[0]['readiness'], 'retracted')

    def test_explicit_alias_evidence_deduplicates_but_cannot_merge_two_existing_works(self):
        aliased = candidate(); aliased['aliases'] = ['https://doi.org/10.1234/TEST']
        with self.assertRaises(Rejected): add(empty_backlog(), scan(candidates=[aliased]))
        aliased['alias_evidence'] = [{'id': 'doi:10.1234/test', 'url': aliased['source']['url'],
                                    'locator': 'Publication identifier in the inspected source.'}]
        backlog = add(empty_backlog(), scan(candidates=[aliased]))
        doi = candidate(accessed=LATER)
        doi['source'].update(id='doi:10.1234/test', url='https://doi.org/10.1234/test')
        same = add(backlog, scan('SCOUT-doi', [doi], at=LATER))
        self.assertEqual(len(same['items']), 1)
        distinct = candidate('2611.00002')
        original = add(empty_backlog(), scan(candidates=[candidate(), distinct]))
        joined = candidate(accessed=LATER); joined['aliases'] = ['arxiv:2611.00002']
        joined['alias_evidence'] = [{'id': 'arxiv:2611.00002', 'url': joined['source']['url'],
                                     'locator': 'An asserted identity requiring reconciliation.'}]
        with self.assertRaises(Rejected): add(original, scan('SCOUT-merge', [joined], at=LATER))

    def test_pareto_tiers_preserve_alternatives_and_are_order_independent(self):
        a = candidate('2611.00001', levels=(3, 1, 1, 1, 1))
        b = candidate('2611.00002', levels=(1, 3, 1, 1, 1))
        c = candidate('2611.00003', levels=(1, 1, 1, 1, 1))
        speculative = candidate('2611.00004', levels=(3, 3, 3, 3, 3))
        speculative['source']['confidence'] = 'uncertain'
        records = [a, b, c, speculative]
        first = ranked_candidates(add(empty_backlog(), scan(candidates=records)))
        other = ranked_candidates(add(empty_backlog(), scan(candidates=list(reversed(records)))))
        self.assertEqual([(r['work_id'], r['pareto_tier']) for r in first],
                         [(r['work_id'], r['pareto_tier']) for r in other])
        self.assertEqual([r['pareto_tier'] for r in first], [1, 1, 2, 1])
        self.assertEqual(first[-1]['readiness'], 'watch')
        self.assertEqual(first[-1]['pareto_scope'], 'watch')
        self.assertFalse(any('wetness_score' in r for r in first))

    def test_hype_missing_text_and_failed_sieve_do_not_rank_as_ready(self):
        variants = []
        for i, scenario in enumerate(('announcement', 'unavailable', 'abstract', 'disputed', 'exclusion')):
            c = candidate('2611.0000' + str(i + 1), levels=(3, 3, 3, 3, 3))
            if scenario == 'announcement': c['claim_status'] = 'unverified-announcement'
            if scenario == 'unavailable': c['source']['primary_read'] = 'unavailable'
            if scenario == 'abstract': c['source']['primary_read'] = 'abstract-only'
            if scenario == 'disputed': c['source']['confidence'] = 'disputed'
            if scenario == 'exclusion': c['wetness']['exclusions']['noise']['status'] = 'fail'
            variants.append(c)
        rows = ranked_candidates(add(empty_backlog(), scan(candidates=variants)))
        self.assertTrue(all(r['readiness'] == 'watch' and r['pareto_scope'] == 'watch' for r in rows))
        self.assertTrue(all(r['readiness_reasons'] for r in rows))

    def test_unknown_axes_negative_findings_and_unmatched_standing_questions_are_honest(self):
        c = candidate(levels=(None, 2, None, 1, 0))
        c['contribution_kind'] = 'negative-result'
        c['source_claim'] = 'The fixture reports a failed unrestricted correspondence.'
        c['standing_question_ids'] = []
        c['wetness']['exclusions']['ahistorical']['status'] = 'unknown'
        rows = ranked_candidates(add(empty_backlog(), scan(candidates=[c])))
        self.assertEqual(rows[0]['readiness'], 'ready-to-scope')
        self.assertIsNone(rows[0]['wetness']['axes']['memory_futurity']['level'])
        self.assertEqual(rows[0]['standing_question_ids'], [])
        self.assertEqual(rows[0]['contribution_kind'], 'negative-result')

    def test_noop_and_partial_coverage_are_auditable_without_candidate_or_task_creation(self):
        for status in ('complete', 'partial'):
            with self.subTest(status=status):
                document = scan(candidates=[], status=status)
                out = add(empty_backlog(), document)
                self.assertEqual(out['items'], {})
                self.assertEqual(ranked_candidates(out), [])
                self.assertEqual(out['receipts'][document['id']]['coverage']['status'], status)
                self.assertEqual(sum(out['receipts'][document['id']]['counts'].values()), 0)
                self.assertNotIn('tasks', out)
                self.assertNotIn('questions', out)
                self.assertEqual(out['authority'], 'proposal-only')

    def test_bad_attribution_authority_payloads_budget_and_future_claims_are_rejected(self):
        for scenario in ('attribution', 'axis-bool', 'unverified-proof', 'executables',
                         'budget', 'query-budget', 'future', 'source-future', 'version-mismatch', 'identity-mismatch'):
            with self.subTest(scenario=scenario):
                document = scan(); c = document['candidates'][0]
                if scenario == 'attribution': c['lab_inference'] = c['source_claim']
                if scenario == 'axis-bool': c['wetness']['axes'][AXES[0]]['level'] = True
                if scenario == 'unverified-proof': c['scientific_verdict'] = 'proven'
                if scenario == 'executables': document['commands'] = [{'type': 'approve'}]
                if scenario == 'budget': document['coverage']['primary_sources_checked'] = 16
                if scenario == 'query-budget': document['coverage']['queries'] = ['Bounded query'] * 13
                if scenario == 'future': document['scanned_at'] = LATER
                if scenario == 'source-future': c['source']['accessed_at'] = LATER
                if scenario == 'version-mismatch': c['source']['url'] += 'v2'
                if scenario == 'identity-mismatch': c['source']['url'] = 'https://arxiv.org/abs/2611.00002'
                with self.assertRaises(Rejected): validate_scan(document, NOW, POLICY)

    def test_same_version_can_gain_evidence_and_an_unordered_version_cannot_replace_it(self):
        c = candidate(); c['source']['confidence'] = 'uncertain'
        backlog = add(empty_backlog(), scan(candidates=[c]))
        confirmed = candidate(accessed=LATER)
        updated = add(backlog, scan('SCOUT-confidence', [confirmed], at=LATER))
        self.assertEqual(updated['receipts']['SCOUT-confidence']['counts']['updated'], 1)
        self.assertEqual(ranked_candidates(updated)[0]['readiness'], 'ready-to-scope')
        doi = candidate(); doi['source'].update(id='doi:10.1234/test', url='https://doi.org/10.1234/test', version='accepted')
        original = add(empty_backlog(), scan('SCOUT-accepted', [doi]))
        doi['source'].update(version='published', accessed_at=LATER)
        unorderable = add(original, scan('SCOUT-published', [doi], at=LATER))
        self.assertEqual(unorderable['receipts']['SCOUT-published']['counts']['stale'], 1)

    def test_scan_provenance_must_be_immutable_and_in_the_exact_scout_namespace(self):
        document = scan()
        for key, value in (('branch', 'main'), ('commit', 'main'), ('blob_sha', ''),
                           ('path', 'lab/factory/POOL.json'), ('repository', 'other/repository')):
            with self.subTest(key=key):
                with self.assertRaises(Rejected):
                    ingest(empty_backlog(), document, {**source_ref(document), key: value}, NOW, POLICY)
