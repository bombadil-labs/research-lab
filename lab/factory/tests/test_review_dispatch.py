"""Ready exact reviews use fresh visitor capacity without inventing a blocker.

Synthetic engineering fixtures only. Scientific review obligations below are
created by real accepted research completions, not hand-edited terminal state.
"""
from copy import deepcopy
from dataclasses import replace
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'engine'))
from machine import PARALLEL_PROPOSALS, Rejected, apply, capacity, replay, task
from test_admission_v4 import initial, migrate, facts, cmd, principal, T0, T3, SHA
from test_visitors import setup as legacy_setup, admit as legacy_admit
import visitors


V = 'VISITOR-backlog-1'
DISPATCH = {'version': 1, 'enabled': True, 'mode': 'visitor-first',
            'resident_fallback': 'visitor-unavailable',
            'decision_ref': 'fixture-user-backlog-dispatch'}


def ready_reviews(count=1, extra_research=0, contributors=(), completion_order=None):
    """Complete ordinary research through apply and retain its exact reviews."""
    base = initial()
    template = deepcopy(base['tasks'][0])
    base['tasks'] = []
    for n in range(1, count + extra_research + 1):
        source = deepcopy(template)
        source.update(id='R' + str(n), resource_keys=['research:unit-' + str(n)],
                      dedupe_key='unit:' + str(n))
        if contributors:
            source['contributor_exclusions'] = list(contributors)
        base['tasks'].append(source)
    state = migrate(base)
    f = facts(T0, token='fixture-source-token')
    f.control['budgets'].update(max_running_visitor_tasks=3,
                                max_running_maintenance_tasks=1)
    f.control['visitor_policy'] = {
        'enabled': True, 'max_concurrent': 3,
        'review_dispatch': deepcopy(DISPATCH), 'assignments': {},
        'review_exclusions': {},
        'resident_contexts': {w: 'context-' + w for w in ('W1', 'W2', 'W3')},
        'standing_authorization': {'enabled': True,
            'delegated_provisioners': ['FRONT_DESK', 'W1', 'W2', 'W3']}}
    for minute, n in enumerate(completion_order or range(1, count + 1)):
        f = replace(f, now=f'2026-11-15T01:{minute:02d}:00Z')
        tid = 'R' + str(n)
        aid = 'source-attempt-' + str(n)
        state, receipt = apply(state, cmd(state, 'claim', 'source-claim-' + str(n),
            task_id=tid, attempt_id=aid), principal('W1'), f)
        ref = {'branch': 'research/factory-work', 'commit': f'{n:040x}',
               'report_path': 'lab/factory/work/' + tid + '/REPORT.md',
               'result_path': 'lab/factory/work/' + tid + '/RESULT.json',
               'bundle_path': 'lab/factory/work/' + tid + '/BUNDLE.json'}
        artifact = {'ref': ref, 'task_id': tid, 'attempt_id': aid,
                    'bundle_validated': True, 'evidence_class': 'exact-finite-test',
                    'scientific_verdict': 'negative-result'}
        complete = cmd(state, 'complete', 'source-complete-' + str(n),
            task_id=tid, attempt_id=aid,
            generation=receipt['response']['owner']['generation'],
            lease_token='fixture-source-token', data={'artifact': ref})
        state, _ = apply(state, complete, principal('W1'), replace(f, artifact=artifact))
    reviews = [t['id'] for t in state['tasks'] if t['kind'] == 'review']
    return state, f, reviews


def grant(f, review, worker=V):
    """Fixture counterpart of a trusted, separately observed fresh spawn."""
    suffix = worker[len('VISITOR-'):].lower().replace('-', '_')
    target = {k: deepcopy(review[k]) for k in ('target_commit', 'target_task')}
    record = {'task_id': review['id'], 'review_kind': 'result', **target,
        'run_id': 'run-' + worker, 'provider': 'openai', 'provisioned_by': 'W2',
        'runtime_ref': {'adapter': 'codex-fresh-subagent',
            'task_name': '/root/' + suffix, 'fork_turns': 'none',
            'fresh_context': True, 'spawn_ref': {'repository': 'test/repository',
                'commit': SHA, 'path': 'lab/factory/visitors/spawns/' + suffix + '.json'}}}
    f.control['visitor_policy']['assignments'][worker] = record
    return record


def spawn_facts(f, worker=V):
    runtime = f.control['visitor_policy']['assignments'][worker]['runtime_ref']
    return replace(f, lease_token='fixture-' + worker,
        visitor_runtime={'verified': True, **{k: deepcopy(runtime[k]) for k in
            ('task_name', 'fork_turns', 'fresh_context', 'spawn_ref')}})


def visitor_claim(state, f, worker=V, action='claim', cid=None):
    record = f.control['visitor_policy']['assignments'][worker]
    return cmd(state, action, cid or 'claim-' + worker,
        task_id=record['task_id'], run_id=record['run_id'])


def admit(state, f, worker=V, action='claim', cid=None):
    return apply(state, visitor_claim(state, f, worker, action, cid),
                 principal(worker), spawn_facts(f, worker))


def owner_command(state, typ, tid, worker=V, cid=None, data=None):
    t = task(state, tid)
    owner = t['owner']
    attempt = next(a for a in t['attempts_v4']
                   if a['worker_id'] == worker and a['state'] == 'running')
    return cmd(state, typ, cid or typ + '-' + worker, task_id=tid,
        run_id=owner['run_id'], attempt_id=attempt['id'],
        generation=attempt['generation'], lease_token=attempt['token'],
        data=data or {})


def review_completion(state, f, tid, worker=V, target_commit=None):
    c = owner_command(state, 'complete', tid, worker)
    ref = {'branch': 'research/new-project-review', 'commit': 'd' * 40,
        'report_path': 'lab/factory/reviews/' + tid + '/' + worker + '/REPORT.md',
        'result_path': 'lab/factory/reviews/' + tid + '/' + worker + '/RESULT.json'}
    c['data'] = {'artifact': ref}
    artifact = {'ref': ref, 'task_id': tid, 'attempt_id': c['attempt_id'],
        'target_commit': target_commit or task(state, tid)['target_commit'],
        'scientific_verdict': 'correct-with-scope', 'narrative_verdict': 'faithful',
        'evidence_class': 'existing-evidence-review'}
    return c, replace(f, artifact=artifact)


class ReviewDispatch(unittest.TestCase):
    def assert_replay(self, anchor, state):
        tail = state['_engine']['journal'][len(anchor['_engine']['journal']):]
        self.assertEqual(replay(anchor, tail, state['_engine']['contexts']), state)

    def assert_rejected_pure(self, state, command, who, verified):
        before = deepcopy(state)
        with self.assertRaises(Rejected):
            apply(state, command, principal(who), verified)
        self.assertEqual(state, before)

    def test_ready_result_review_finishes_without_invented_blocker(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        anchor = deepcopy(state)
        claim = visitor_claim(state, f)
        state, receipt = admit(state, f)
        self.assertEqual(state['workers'][V]['admission_basis'], 'ready-backlog-v1')
        self.assertEqual(f.control['visitor_policy']['review_exclusions'], {})
        self.assertNotIn('review_blocks', f.control['visitor_policy'])
        self.assertEqual(apply(state, claim, principal(V), spawn_facts(f)),
                         (state, receipt))

        # Ready status and dispatch policy may change after accepted admission;
        # neither should strand the admitted owner before its exact completion.
        f = replace(f, control=deepcopy(f.control), visitor_runtime=None)
        f.control['visitor_policy']['review_dispatch']['enabled'] = False
        state, _ = apply(state, owner_command(state, 'heartbeat', tid), principal(V), f)
        c = owner_command(state, 'checkpoint', tid)
        ref = {'branch': 'research/new-project-review', 'commit': 'c' * 40,
               'path': 'lab/factory/reviews/' + tid + '/checkpoint.json'}
        checkpoint = {'ref': ref, **ref, 'task_id': tid, 'attempt_id': c['attempt_id'],
            'stage': 1, 'progress_summary': 'Checked the exact source claim and controls',
            'remaining_work': 'Record the qualified independent verdict'}
        c['data'] = {'artifact': ref}
        state, _ = apply(state, c, principal(V), replace(f, checkpoint=checkpoint))
        c, verified = review_completion(state, f, tid)
        state, receipt = apply(state, c, principal(V), verified)
        self.assertEqual(task(state, tid)['status'], 'completed')
        self.assertEqual(task(state, 'R1')['result']['review_status'], 'correct-with-scope')
        self.assertEqual(task(state, tid)['authored_by'], [V])
        self.assertEqual(task(state, tid + '-S')['status'], 'ready')
        self.assertIsNone(state['workers'][V]['current_task'])
        self.assertIn('retired_at', state['workers'][V])
        self.assertEqual(apply(state, c, principal(V), verified), (state, receipt))
        self.assert_replay(anchor, state)

    def test_dispatch_requires_explicit_versioned_opt_in(self):
        for value in (None, {}, {**DISPATCH, 'enabled': False},
                      {**DISPATCH, 'version': True}, {**DISPATCH, 'version': 2},
                      {**DISPATCH, 'mode': 'more-workers'},
                      {**DISPATCH, 'decision_ref': ''}):
            with self.subTest(dispatch=value):
                state, f, (tid,) = ready_reviews()
                f.control['visitor_policy']['review_dispatch'] = value
                grant(f, task(state, tid))
                self.assertFalse(visitors.backlog_dispatch_enabled(f.control))
                self.assertEqual(visitors.backlog_candidates(state, f.control), [])
                self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))

    def test_retained_backlog_basis_preserves_frozen_grant_and_global_disable_gates(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        state, _ = admit(state, f)
        c = owner_command(state, 'heartbeat', tid)
        for change in ('run', 'context', 'removed-grant', 'lab-disabled', 'visitors-disabled'):
            verified = replace(f, control=deepcopy(f.control), visitor_runtime=None)
            cfg = verified.control['visitor_policy']
            if change == 'run':
                cfg['assignments'][V]['run_id'] = 'different-run'
            elif change == 'context':
                cfg['assignments'][V]['runtime_ref']['task_name'] = '/root/different_child'
            elif change == 'removed-grant':
                cfg['assignments'].pop(V)
            elif change == 'lab-disabled':
                verified.control['enabled'] = False
            else:
                cfg['enabled'] = False
            self.assert_rejected_pure(state, c, V, verified)

    def test_legacy_deadlock_admission_retains_its_original_path(self):
        state, f = legacy_setup()
        anchor = deepcopy(state)
        state, receipt = legacy_admit(state, f)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertNotIn('admission_basis', state['workers']['VISITOR-pilot-01'])
        self.assert_replay(anchor, state)

    def test_grant_cannot_change_the_review_or_source_pin(self):
        for field, value in [('task_id', 'R1'), ('target_task', 'another-source'),
                             ('target_commit', 'b' * 40), ('review_kind', 'research'),
                             ('target_methods', [{'method_id': 'unrelated'}])]:
            with self.subTest(field=field):
                state, f, (tid,) = ready_reviews()
                record = grant(f, task(state, tid))
                record[field] = value
                self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))

    def test_claim_payload_cannot_substitute_for_actual_fresh_spawn_facts(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        valid = spawn_facts(f)
        for change in (None, {'verified': False}, {'task_name': '/root/not_the_child'},
                       {'fork_turns': 'all'}, {'fresh_context': False},
                       {'spawn_ref': {'commit': 'f' * 40}}):
            with self.subTest(change=change):
                observed = None if change is None else {**valid.visitor_runtime, **change}
                c = visitor_claim(state, f)
                c['data']['visitor_runtime'] = deepcopy(valid.visitor_runtime)
                self.assert_rejected_pure(state, c, V, replace(valid, visitor_runtime=observed))

    def test_fresh_context_grant_cannot_relabel_a_resident_or_reuse_identity(self):
        for field, value in [('task_name', 'context-W1'),
                             ('fork_turns', 'all'), ('fresh_context', False)]:
            state, f, (tid,) = ready_reviews()
            grant(f, task(state, tid))['runtime_ref'][field] = value
            self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))
        state, f, reviews = ready_reviews(2)
        first = grant(f, task(state, reviews[0]))
        second = grant(f, task(state, reviews[1]), 'VISITOR-backlog-2')
        second['runtime_ref'] = deepcopy(first['runtime_ref'])
        self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))

    def test_ready_backlog_preserves_actual_contributor_exclusions(self):
        state, f, (tid,) = ready_reviews(contributors=[V, 'W3'])
        grant(f, task(state, tid))
        self.assertEqual(set(task(state, tid)['target_authors']), {'W1', 'W3', V})
        for worker in (V, 'W1', 'W3'):
            verified = spawn_facts(f) if worker == V else f
            c = visitor_claim(state, f) if worker == V else cmd(
                state, 'claim', 'resident-' + worker, task_id=tid)
            self.assert_rejected_pure(state, c, worker, verified)
        state, receipt = apply(state, cmd(state, 'claim', 'independent-fallback', task_id=tid),
                               principal('W2'), f)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(task(state, tid)['owner']['worker_id'], 'W2')

    def test_review_completion_still_requires_exact_target_artifact(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        state, _ = admit(state, f)
        c, verified = review_completion(state, f, tid, target_commit='e' * 40)
        self.assert_rejected_pure(state, c, V, verified)
        self.assertIsNone(task(state, tid).get('winning_attempt_id'))
        c, verified = review_completion(state, f, tid)
        state, _ = apply(state, c, principal(V), verified)
        self.assertEqual(task(state, tid)['status'], 'completed')

    def test_another_admission_requires_current_revision_and_fresh_retry(self):
        state, f, reviews = ready_reviews(2)
        grant(f, task(state, reviews[0]))
        grant(f, task(state, reviews[1]), 'VISITOR-backlog-2')
        second = visitor_claim(state, f, 'VISITOR-backlog-2')
        anchor = deepcopy(state)
        state, _ = admit(state, f)
        self.assert_rejected_pure(state, second, 'VISITOR-backlog-2',
                                 spawn_facts(f, 'VISITOR-backlog-2'))
        state, _ = admit(state, f, 'VISITOR-backlog-2', cid='fresh-second-claim')
        self.assertEqual({task(state, tid)['owner']['worker_id'] for tid in reviews},
                         {V, 'VISITOR-backlog-2'})
        self.assert_replay(anchor, state)

    def test_duplicate_target_grant_cannot_replace_a_live_or_completed_review(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        grant(f, task(state, tid), 'VISITOR-backlog-2')
        state, _ = admit(state, f)
        self.assertEqual(visitors.backlog_candidates(state, f.control), [])
        for action in ('claim', 'speculate'):
            self.assert_rejected_pure(state, visitor_claim(state, f, 'VISITOR-backlog-2',
                action), 'VISITOR-backlog-2', replace(spawn_facts(f, 'VISITOR-backlog-2'), now=T3))
        c, verified = review_completion(state, f, tid)
        state, _ = apply(state, c, principal(V), verified)
        self.assertFalse(visitors.backlog_ready(state, task(state, tid)))
        self.assert_rejected_pure(state, visitor_claim(state, f, 'VISITOR-backlog-2'),
                                 'VISITOR-backlog-2', spawn_facts(f, 'VISITOR-backlog-2'))

    def test_interrupted_review_uses_existing_explicit_recovery_route(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        state, _ = admit(state, f)
        anchor = deepcopy(state)
        c = owner_command(state, 'interrupt', tid,
                          data={'evidence_ref': 'fixture-real-child-interruption'})
        state, _ = apply(state, c, principal(V), f)
        self.assertEqual(task(state, tid)['status'], 'needs_recovery')
        self.assertIn('retired_at', state['workers'][V])
        self.assertEqual(visitors.backlog_candidates(state, f.control), [])
        replacement = 'VISITOR-backlog-2'
        record = grant(f, task(state, tid), replacement)
        c = visitor_claim(state, f, replacement, 'speculate')
        self.assert_rejected_pure(state, c, replacement, spawn_facts(f, replacement))
        f.control['visitor_policy']['review_blocks'] = {tid: {
            k: deepcopy(record[k]) for k in ('task_id', 'target_task', 'target_commit', 'review_kind')}}
        f.control['visitor_policy']['review_blocks'][tid].update(
            reason='interrupted-review', evidence_ref='fixture-accepted-interruption-receipt')
        state, _ = admit(state, f, replacement, 'speculate')
        c, verified = review_completion(state, f, tid, replacement)
        state, _ = apply(state, c, principal(replacement), verified)
        self.assertEqual(task(state, tid)['authored_by'], [replacement])
        self.assertEqual(len(task(state, tid)['attempts_v4']), 2)
        self.assert_replay(anchor, state)

    def test_pending_review_never_becomes_research_exhaustion(self):
        for parallel in (False, True):
            state, f, (tid,) = ready_reviews()
            grant(f, task(state, tid))
            if parallel:
                f.control['on_exhaustion'] = {'proposal_preparation': PARALLEL_PROPOSALS}
            self.assertEqual(visitors.backlog_candidates(state, f.control), [])
            self.assert_rejected_pure(state, cmd(state, 'ideate', 'not-exhausted'), 'W2', f)
            state, _ = apply(state, cmd(state, 'claim', 'real-unavailable-fallback', task_id=tid),
                             principal('W2'), f)
            c, verified = review_completion(state, f, tid, 'W2')
            state, _ = apply(state, c, principal('W2'), verified)
            self.assertEqual(task(state, tid + '-S')['status'], 'ready')
            self.assert_rejected_pure(state, cmd(state, 'ideate', 'pending-synthesis'), 'W2', f)

    def test_candidates_are_oldest_ready_exact_reviews_and_do_not_mutate_state(self):
        state, f, reviews = ready_reviews(3, extra_research=1, completion_order=(3, 1, 2))
        before = deepcopy(state)
        candidates = visitors.backlog_candidates(state, f.control)
        self.assertEqual([t['id'] for t in candidates], reviews)
        self.assertTrue(all(visitors.backlog_ready(state, t) for t in candidates))
        self.assertTrue(all(t['kind'] == 'review' for t in candidates))
        self.assertEqual(state, before)
        self.assertEqual(f.control['visitor_policy']['assignments'], {})

    def test_pending_grants_reserve_global_capacity_and_their_exact_targets(self):
        state, f, reviews = ready_reviews(4)
        grant(f, task(state, reviews[0]))
        candidates = visitors.backlog_candidates(state, f.control)
        self.assertEqual([t['id'] for t in candidates], reviews[1:3])
        grant(f, task(state, reviews[1]), 'VISITOR-backlog-2')
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                         [reviews[2]])
        state, _ = admit(state, f)
        # A registered owner replaces its pending reservation; it is not counted twice.
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                         [reviews[2]])
        grant(f, task(state, reviews[2]), 'VISITOR-backlog-3')
        self.assertEqual(visitors.backlog_candidates(state, f.control), [])

    def test_authorized_pending_recovery_also_reserves_a_visitor_slot(self):
        state, f, reviews = ready_reviews(4)
        tid = reviews[0]
        grant(f, task(state, tid))
        state, _ = admit(state, f)
        c = owner_command(state, 'interrupt', tid,
                          data={'evidence_ref': 'fixture-accepted-child-interruption'})
        state, _ = apply(state, c, principal(V), f)
        record = grant(f, task(state, tid), 'VISITOR-recovery')
        # A grant alone cannot reserve an inadmissible recovery execution.
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                         reviews[1:])
        block = {k: deepcopy(record[k]) for k in
                 ('task_id', 'target_task', 'target_commit', 'review_kind')}
        block.update(reason='interrupted-review', evidence_ref='fixture-accepted-interruption-receipt')
        f.control['visitor_policy']['review_blocks'] = {tid: block}
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                         reviews[1:3])
        self.assertFalse(visitors.backlog_ready(state, task(state, tid)))
        state, _ = admit(state, f, 'VISITOR-recovery', 'speculate')
        self.assertEqual(task(state, tid)['owner']['worker_id'], 'VISITOR-recovery')

    def test_unusable_or_wrong_target_grants_do_not_hide_ready_backlog(self):
        for field, value in [('target_commit', 'e' * 40), ('target_task', 'wrong-source'),
                             ('review_kind', 'research')]:
            state, f, (tid,) = ready_reviews()
            grant(f, task(state, tid))[field] = value
            self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                             [tid])
        state, f, (tid,) = ready_reviews()
        record = grant(f, task(state, tid))
        record['runtime_ref']['fresh_context'] = False
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)], [tid])

    def test_candidate_and_admission_recheck_current_source_and_dependencies(self):
        # Corrupt references are intentional adversarial inputs, never admitted results.
        for change in ('source-commit', 'unfinished-dependency', 'missing-source'):
            state, f, (tid,) = ready_reviews(extra_research=1)
            grant(f, task(state, tid))
            if change == 'source-commit':
                task(state, 'R1')['result']['commit'] = 'f' * 40
            elif change == 'unfinished-dependency':
                task(state, tid)['depends_on'].append('R2')
            else:
                task(state, tid)['target_task'] = 'absent-source'
            self.assertFalse(visitors.backlog_ready(state, task(state, tid)))
            self.assertEqual(visitors.backlog_candidates(state, f.control), [])
            self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))

    def test_hold_and_disabled_lab_prevent_dispatch_without_stranding_legacy_defaults(self):
        state, f, (tid,) = ready_reviews()
        grant(f, task(state, tid))
        state, _ = apply(state, cmd(state, 'pause', 'actual-pause'), principal('FRONT_DESK'),
                         replace(f, user_decision={'decision_ref': 'fixture-user-pause'}))
        self.assertEqual(visitors.backlog_candidates(state, f.control), [])
        self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))
        for field in ('enabled', 'visitor-enabled'):
            state, f, (tid,) = ready_reviews()
            grant(f, task(state, tid))
            if field == 'enabled':
                f.control['enabled'] = False
            else:
                f.control['visitor_policy']['enabled'] = False
            self.assertEqual(visitors.backlog_candidates(state, f.control), [])
            self.assert_rejected_pure(state, visitor_claim(state, f), V, spawn_facts(f))

    def test_three_visitors_leave_ordinary_research_and_planning_capacity_intact(self):
        for visitors_first in (False, True):
            state, f, reviews = ready_reviews(4, extra_research=2)
            planner = deepcopy(task(state, 'R5'))
            planner.update(id='plan-Q1', kind='plan', resource_keys=['publication'],
                           dedupe_key='fixture-planner')
            state['tasks'].append(planner)
            for n, tid in enumerate(reviews, 1):
                grant(f, task(state, tid), 'VISITOR-backlog-' + str(n))
            anchor = deepcopy(state)
            if visitors_first:
                for n in (1, 2, 3):
                    state, _ = admit(state, f, 'VISITOR-backlog-' + str(n))
            for tid, who in [('R5', 'W1'), ('R6', 'W2'), ('plan-Q1', 'W3')]:
                state, _ = apply(state, cmd(state, 'claim', 'ordinary-' + tid, task_id=tid),
                                 principal(who), f)
            if not visitors_first:
                for n in (1, 2, 3):
                    state, _ = admit(state, f, 'VISITOR-backlog-' + str(n))
            self.assertEqual(capacity(state, task(state, reviews[0]), f.control, V),
                             (3, 3, 'visitor'))
            self.assertEqual(capacity(state, task(state, 'R5'), f.control, 'W1'),
                             (3, 3, 'ordinary'))
            fourth = 'VISITOR-backlog-4'
            self.assert_rejected_pure(state, visitor_claim(state, f, fourth), fourth,
                                     spawn_facts(f, fourth))
            self.assertNotIn(fourth, state['workers'])
            self.assert_replay(anchor, state)

    def test_completed_visitor_releases_capacity_without_recycling_identity(self):
        state, f, reviews = ready_reviews(4)
        for n, tid in enumerate(reviews[:3], 1):
            worker = 'VISITOR-backlog-' + str(n)
            grant(f, task(state, tid), worker)
            state, _ = admit(state, f, worker)
        self.assertEqual(visitors.backlog_candidates(state, f.control), [])
        c, verified = review_completion(state, f, reviews[0])
        state, _ = apply(state, c, principal(V), verified)
        self.assertEqual([t['id'] for t in visitors.backlog_candidates(state, f.control)],
                         [reviews[3]])
        old_grant = deepcopy(f.control['visitor_policy']['assignments'][V])
        next_worker = 'VISITOR-backlog-4'
        record = grant(f, task(state, reviews[3]), next_worker)
        record['runtime_ref'] = deepcopy(old_grant['runtime_ref'])
        self.assert_rejected_pure(state, visitor_claim(state, f, next_worker), next_worker,
                                 spawn_facts(f, next_worker))
        self.assertEqual(f.control['visitor_policy']['assignments'][V], old_grant)

    def test_exact_method_backlog_requires_valid_immutable_method_pins(self):
        from test_methods import MREF
        state, f = legacy_setup()
        cfg = f.control['visitor_policy']
        cfg['review_dispatch'] = deepcopy(DISPATCH)
        cfg['review_exclusions'] = {}
        tid, worker = 'review-1', 'VISITOR-pilot-01'
        for record in (task(state, tid), cfg['assignments'][worker]):
            record.update(target_commit=MREF['commit'], target_methods=[deepcopy(MREF)])
        self.assertTrue(visitors.backlog_ready(state, task(state, tid)))
        for field, value in [('repository', 'other/repository'), ('commit', 'main'),
                             ('path', 'outside.json'), ('method_sha256', 'not-a-digest')]:
            broken, verified = deepcopy(state), replace(f, control=deepcopy(f.control))
            task(broken, tid)['target_methods'][0][field] = value
            verified.control['visitor_policy']['assignments'][worker]['target_methods'][0][field] = value
            self.assertFalse(visitors.backlog_ready(broken, task(broken, tid)))
            with self.assertRaises(Rejected):
                legacy_admit(broken, verified)
        anchor = deepcopy(state)
        state, receipt = legacy_admit(state, f)
        self.assertEqual(receipt['status'], 'accepted')
        self.assertEqual(state['workers'][worker]['admission_basis'], 'ready-backlog-v1')
        c, verified = review_completion(state, f, tid, worker)
        state, _ = apply(state, c, principal(worker), verified)
        self.assertEqual(task(state, tid)['status'], 'completed')
        self.assertFalse(any(t['kind'] == 'synthesis' for t in state['tasks']))
        self.assert_replay(anchor, state)


if __name__ == '__main__':
    unittest.main()
