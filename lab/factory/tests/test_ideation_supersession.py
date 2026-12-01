"""Explicit portfolio intake must release obsolete ideation without approving it.

The legacy fixtures intentionally recreate the stranded W2 state. New behavior
is selected only by a recorded policy so historical authorization replay remains
unchanged. Artifact inventories here are trusted-host fixtures, not commands.
"""
from copy import deepcopy
from dataclasses import replace
from unittest import TestCase

from test_engine import FACT, HEALTH, W1, W2, cmd, exhausted
from test_parallel_ideation import setup as parallel_setup, PROPOSAL, REF as PROPOSAL_REF
from test_cultivation import open_claim
from test_outbox_reconcile_portfolio import FRONT, REF as PACKET_REF
from machine import apply, task, Rejected, replay, resources
from state_store import pack, unpack


POLICY = 'explicit-portfolio-v1'
SOURCE_RUN = 'original-proposal-run'
AUTH_ID = 'frontdesk:authorize-new-portfolio'
RECOVERY_ID = 'frontdesk:supersede-old-ideation'
OBSERVED = 'd' * 40


def configured(facts, enabled=True):
    control = deepcopy(facts.control)
    settings = control.setdefault('on_exhaustion', {})
    if enabled:
        settings['ideation_supersession'] = POLICY
    else:
        settings.pop('ideation_supersession', None)
    return replace(facts, control=control)


def preparing(*, enabled=True, parallel=True, background=False):
    state, facts = parallel_setup() if parallel else (exhausted(), FACT)
    facts = configured(facts, enabled)
    if background:
        state, _ = open_claim(state)
    state['_engine']['attempt_mode'] = 'v4'
    command = cmd(state, 'ideate', None, cid='original-ideation')
    command['run_id'] = SOURCE_RUN
    state, _ = apply(state, command, W2, facts)
    return state, facts, state['approval_gate']['task_id']


def namespace(state, tid):
    target = task(state, tid)
    owner = target['owner']
    runs = sorted({owner['run_id']} | {
        attempt['run_id'] for attempt in target.get('attempt_history', [])
        if attempt and attempt.get('run_id')
    })
    return {
        'task_id': tid, 'worker_id': owner['worker_id'],
        'run_id': owner['run_id'], 'generation': owner['generation'],
        'branch': 'research/project-coordination', 'observed_commit': OBSERVED,
        'run_ids': runs, 'disposition': 'preserved-deferred-unapproved',
        'artifacts': [
            {'path': 'lab/factory/proposals/frozen-epoch/' + run + '/' + filename,
             'sha': ('a' if filename.endswith('.md') else 'b') * 40,
             'mode': '100644', 'type': 'blob', 'size': 120}
            for run in runs for filename in ('PROPOSALS.md', 'PROPOSALS.json')
        ],
    }


def authorization(state, facts, tid, *, evidence=True, cid=AUTH_ID):
    items = [{'question_id': 'ar26', 'domain': 'finite observers',
              'question': 'Does this specified observer close?',
              'first_test': 'Check only the frozen finite baseline',
              'stop': 'Stop at the exact unit ceiling'}]
    data = {'program_id': 'AR26', 'target_hours': 24,
            'packet_ref': PACKET_REF, 'questions': items}
    command = cmd(state, 'authorize_portfolio', None, data, cid=cid)
    artifact = {'program_packet_ref': PACKET_REF}
    if evidence:
        artifact['ideation_supersession'] = namespace(state, tid)
    facts = replace(facts, now='2026-11-15T04:05:00Z', artifact=artifact,
                    user_decision={'decision_ref': 'user:choose-ar26',
                                   'question_ids': ['ar26']})
    return command, facts


def stranded():
    state, facts, tid = preparing(enabled=False)
    command, auth_facts = authorization(state, facts, tid, evidence=False)
    state, _ = apply(state, command, FRONT, auth_facts)
    return state, configured(facts), tid


def recovery(state, facts, tid, *, cid=RECOVERY_ID):
    owner = task(state, tid)['owner']
    command = {
        'schema': 'lab-command-v1', 'id': cid, 'type': 'supersede_ideation',
        'expected_revision': state['revision'], 'task_id': tid,
        'data': {'source_run_id': owner['run_id'],
                 'source_generation': owner['generation'],
                 'superseding_authorization_id': AUTH_ID},
    }
    facts = replace(facts, now='2026-11-15T08:00:00Z',
                    artifact={'ideation_supersession': namespace(state, tid)},
                    user_decision={'decision_ref': 'user:repair-existing-stall',
                                   'task_id': tid,
                                   'superseding_authorization_id': AUTH_ID})
    return command, facts


class IdeationSupersession(TestCase):
    def assert_preserved_and_released(self, before, after, tid, inventory,
                                      command_id, auth_id=AUTH_ID):
        original = task(before, tid)
        cancelled = task(after, tid)
        self.assertEqual(cancelled['status'], 'cancelled')
        self.assertIsNone(cancelled['owner'])
        self.assertEqual(cancelled['generation'], original['generation'] + 1)
        self.assertEqual(cancelled['attempt'], original['attempt'])
        self.assertEqual(cancelled['deferred_namespace'], inventory)
        self.assertEqual(cancelled['superseded_by'], command_id)
        self.assertEqual(cancelled['superseding_authorization_id'], auth_id)
        self.assertEqual(cancelled['cancellation_reason'],
                         'superseded-by-explicit-user-portfolio')
        self.assertNotIn('result', cancelled)
        self.assertEqual(cancelled.get('authored_by'), original.get('authored_by'))
        self.assertIsNone(after['workers']['W2']['current_task'])
        self.assertEqual(after['_engine']['mode'], 'running')
        self.assertEqual(after['approval_gate']['status'],
                         'superseded-by-explicit-intake')
        self.assertEqual(after['approval_gate'].get('approved_ids', []), [])
        records = after['_engine']['deferred_proposals']
        deferred = [r for r in records if r['task_id'] == tid]
        self.assertEqual(len(deferred), 1)
        self.assertEqual(deferred[0]['status'], 'deferred-unapproved')
        self.assertEqual(deferred[0]['namespace'], inventory)
        self.assertEqual(deferred[0]['prior_gate'], before['approval_gate'])
        self.assertEqual(deferred[0]['source_worker_id'], 'W2')
        self.assertEqual(deferred[0]['source_run_id'], SOURCE_RUN)
        self.assertEqual(deferred[0]['source_generation'], original['generation'])
        # The new record revokes logical ownership; it does not infer death.
        previous = cancelled['attempt_history'][-1]
        self.assertEqual(previous['scheduler_liveness'], 'not-asserted')
        self.assertEqual(previous['run_id'], original['owner']['run_id'])
        self.assertEqual(previous['generation'], original['owner']['generation'])
        self.assertEqual(cancelled['attempt_history'][:-1],
                         original.get('attempt_history', []))

    def test_future_portfolio_atomically_preserves_proposal_and_releases_worker(self):
        state, facts, tid = preparing(background=True)
        before = deepcopy(state)
        command, auth_facts = authorization(state, facts, tid)
        out, receipt = apply(state, command, FRONT, auth_facts)
        self.assertEqual(state, before)
        self.assertEqual(receipt['status'], 'accepted')
        self.assert_preserved_and_released(state, out, tid,
            auth_facts.artifact['ideation_supersession'], AUTH_ID)
        for old_task in state['tasks']:
            if old_task['id'] != tid:
                self.assertEqual(task(out, old_task['id']), old_task)
        self.assertEqual(out['questions'][:-1], state['questions'])
        self.assertEqual(out['questions'][-1]['id'], 'ar26')
        self.assertEqual(out['_engine']['authorizations'][-1]['question_ids'], ['ar26'])
        self.assertNotIn('NEXT', str(out['_engine']['authorizations'][-1]))
        # Slot release is usable under normal admission, not just a display edit.
        planned = receipt['response']['task_ids'][0]
        admitted, _ = apply(out, cmd(out, 'claim', planned), W2, auth_facts)
        self.assertEqual(task(admitted, planned)['owner']['worker_id'], 'W2')

    def test_old_recorded_policy_retains_stranded_behavior_and_replays_exactly(self):
        state, facts, tid = preparing(enabled=False)
        command, auth_facts = authorization(state, facts, tid, evidence=False)
        out, _ = apply(state, command, FRONT, auth_facts)
        self.assertEqual(task(out, tid), task(state, tid))
        self.assertEqual(out['approval_gate'], state['approval_gate'])
        self.assertEqual(out['workers']['W2']['current_task'], tid)
        self.assertNotIn('deferred_proposals', out['_engine'])
        self.assertEqual(replay(state,
            out['_engine']['journal'][len(state['_engine']['journal']):],
            out['_engine']['contexts']), out)

    def test_legacy_global_ideator_releases_publication_only_with_new_policy(self):
        state, facts, tid = preparing(parallel=False)
        self.assertIn('publication', resources(task(state, tid)))
        command, auth_facts = authorization(state, facts, tid)
        out, receipt = apply(state, command, FRONT, auth_facts)
        self.assert_preserved_and_released(state, out, tid,
            auth_facts.artifact['ideation_supersession'], AUTH_ID)
        admitted, _ = apply(out, cmd(out, 'claim', receipt['response']['task_ids'][0]),
                            W2, auth_facts)
        self.assertEqual(admitted['workers']['W2']['current_task'],
                         receipt['response']['task_ids'][0])
        old_facts = configured(auth_facts, False)
        with self.assertRaises(Rejected): apply(state, command, FRONT, old_facts)

    def test_repair_preserves_existing_portfolio_and_does_not_need_to_repeat_work(self):
        state, facts, tid = stranded()
        command, repair_facts = recovery(state, facts, tid)
        before = deepcopy(state)
        out, receipt = apply(state, command, FRONT, repair_facts)
        self.assertEqual(state, before)
        self.assertEqual(receipt['status'], 'accepted')
        self.assert_preserved_and_released(state, out, tid,
            repair_facts.artifact['ideation_supersession'], RECOVERY_ID)
        self.assertEqual(out['questions'], state['questions'])
        self.assertEqual(out['_engine']['authorizations'], state['_engine']['authorizations'])
        self.assertEqual(out['_engine']['outbox'], state['_engine']['outbox'])
        self.assertEqual(len(out['tasks']), len(state['tasks']))
        self.assertEqual(apply(out, command, FRONT, repair_facts), (out, receipt))

    def test_new_transition_and_deferred_namespace_survive_replay_and_archive(self):
        state, facts, tid = stranded()
        command, repair_facts = recovery(state, facts, tid)
        out, _ = apply(state, command, FRONT, repair_facts)
        self.assertEqual(replay(state,
            out['_engine']['journal'][len(state['_engine']['journal']):],
            out['_engine']['contexts']), out)
        manifest, objects = pack(out)
        self.assertIn('_archive', task(manifest, tid))
        self.assertEqual(unpack(manifest, lambda path: objects[path]), out)

    def test_supersession_fences_original_callbacks_without_claiming_process_death(self):
        state, facts, tid = preparing()
        callbacks = [cmd(state, kind, tid, {'artifact': PROPOSAL_REF}, cid='late-' + kind)
                     for kind in ('propose', 'heartbeat', 'complete')]
        command, auth_facts = authorization(state, facts, tid)
        out, _ = apply(state, command, FRONT, auth_facts)
        for callback in callbacks:
            with self.subTest(type=callback['type']):
                callback['expected_revision'] = out['revision']
                before = deepcopy(out)
                with self.assertRaises(Rejected):
                    apply(out, callback, W2, replace(auth_facts, proposal=PROPOSAL))
                self.assertEqual(out, before)

    def test_authorization_failure_does_not_partially_release_original_ideator(self):
        for case in ('capacity', 'invalid-second-question', 'missing-packet',
                     'wrong-decision', 'missing-namespace', 'paused', 'disabled'):
            with self.subTest(case=case):
                state, facts, tid = preparing()
                command, auth_facts = authorization(state, facts, tid)
                if case == 'capacity':
                    control = deepcopy(auth_facts.control)
                    control['budgets']['max_active_questions'] = 0
                    auth_facts = replace(auth_facts, control=control)
                if case == 'invalid-second-question':
                    item = deepcopy(command['data']['questions'][0])
                    item.update(question_id='bad-second', first_test='')
                    command['data']['questions'].append(item)
                    auth_facts = replace(auth_facts, user_decision={
                        **auth_facts.user_decision, 'question_ids': ['ar26', 'bad-second']})
                if case == 'missing-packet':
                    artifact = deepcopy(auth_facts.artifact)
                    artifact.pop('program_packet_ref')
                    auth_facts = replace(auth_facts, artifact=artifact)
                if case == 'wrong-decision':
                    auth_facts = replace(auth_facts, user_decision={
                        **auth_facts.user_decision, 'question_ids': ['not-ar26']})
                if case == 'missing-namespace':
                    auth_facts = replace(auth_facts,
                        artifact={'program_packet_ref': PACKET_REF})
                if case == 'paused': state['_engine']['mode'] = 'paused'
                if case == 'disabled':
                    auth_facts = replace(auth_facts,
                        control={**auth_facts.control, 'enabled': False})
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, command, FRONT, auth_facts)
                self.assertEqual(state, before)

    def test_repair_rejects_wrong_authority_pause_disable_or_exact_binding(self):
        for case in ('worker', 'health', 'missing-authority', 'paused', 'disabled',
                     'no-policy', 'wrong-run', 'wrong-generation', 'wrong-task',
                     'wrong-user-task', 'wrong-user-authorization', 'missing-evidence'):
            with self.subTest(case=case):
                state, facts, tid = stranded()
                command, repair_facts = recovery(state, facts, tid)
                actor = FRONT
                if case == 'worker': actor = W2
                if case == 'health': actor = HEALTH
                if case == 'missing-authority': actor = replace(FRONT, authority_ref='')
                if case == 'paused': state['_engine']['mode'] = 'paused'
                if case == 'disabled':
                    repair_facts = replace(repair_facts,
                        control={**repair_facts.control, 'enabled': False})
                if case == 'no-policy': repair_facts = configured(repair_facts, False)
                if case == 'wrong-run': command['data']['source_run_id'] = 'different-run'
                if case == 'wrong-generation': command['data']['source_generation'] += 1
                if case == 'wrong-task': command['task_id'] = 'unknown-task'
                if case == 'wrong-user-task':
                    repair_facts = replace(repair_facts,
                        user_decision={**repair_facts.user_decision, 'task_id': 'different-task'})
                if case == 'wrong-user-authorization':
                    repair_facts = replace(repair_facts,
                        user_decision={**repair_facts.user_decision,
                                       'superseding_authorization_id': 'another-authorization'})
                if case == 'missing-evidence': repair_facts = replace(repair_facts, artifact=None)
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, command, actor, repair_facts)
                self.assertEqual(state, before)

    def test_recovery_needs_a_real_later_portfolio_event_not_a_named_receipt(self):
        for case in ('missing-event', 'wrong-event-type', 'unmatched-authorized-question',
                     'authorization-before-ideation', 'missing-original-ideation'):
            with self.subTest(case=case):
                state, facts, tid = stranded()
                command, repair_facts = recovery(state, facts, tid)
                event = next(e for e in state['_engine']['journal'] if e['id'] == AUTH_ID)
                if case == 'missing-event': state['_engine']['journal'].remove(event)
                if case == 'wrong-event-type': event['type'] = 'inspect'
                if case == 'unmatched-authorized-question':
                    state['_engine']['authorizations'][-1]['question_ids'] = ['unrelated']
                if case == 'authorization-before-ideation':
                    event['revision'] = next(e['revision'] for e in state['_engine']['journal']
                                             if e['type'] == 'ideate') - 1
                if case == 'missing-original-ideation':
                    state['_engine']['journal'] = [e for e in state['_engine']['journal']
                                                  if e['type'] != 'ideate']
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, command, FRONT, repair_facts)
                self.assertEqual(state, before)

    def test_unrelated_gate_or_worker_ownership_cannot_be_released(self):
        for case in ('different-gate', 'worker-busy-elsewhere', 'different-owner',
                     'ready-unowned', 'completed', 'different-kind'):
            with self.subTest(case=case):
                state, facts, tid = stranded()
                command, repair_facts = recovery(state, facts, tid)
                if case == 'different-gate': state['approval_gate']['task_id'] = 'newer-ideation'
                if case == 'worker-busy-elsewhere': state['workers']['W2']['current_task'] = 'other-task'
                if case == 'different-owner': task(state, tid)['owner']['worker_id'] = 'W1'
                if case == 'ready-unowned':
                    task(state, tid).update(status='ready', owner=None)
                    state['workers']['W2']['current_task'] = None
                if case == 'completed': task(state, tid)['status'] = 'completed'
                if case == 'different-kind': task(state, tid)['kind'] = 'research'
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, command, FRONT, repair_facts)
                self.assertEqual(state, before)

    def test_namespace_inventory_cannot_point_to_unrelated_or_unverified_files(self):
        for case in ('wrong-task', 'wrong-worker', 'wrong-run', 'wrong-generation',
                     'wrong-branch', 'bad-commit', 'omitted-run', 'foreign-run',
                     'substring-run', 'path-traversal', 'bad-sha', 'symlink',
                     'duplicate-path', 'negative-size', 'false-disposition'):
            with self.subTest(case=case):
                state, facts, tid = stranded()
                command, repair_facts = recovery(state, facts, tid)
                inv = deepcopy(repair_facts.artifact['ideation_supersession'])
                if case == 'wrong-task': inv['task_id'] = 'unrelated'
                if case == 'wrong-worker': inv['worker_id'] = 'W1'
                if case == 'wrong-run': inv['run_id'] = 'unrelated'
                if case == 'wrong-generation': inv['generation'] += 1
                if case == 'wrong-branch': inv['branch'] = 'main'
                if case == 'bad-commit': inv['observed_commit'] = 'not-a-commit'
                if case == 'omitted-run': inv['run_ids'] = []
                if case == 'foreign-run': inv['run_ids'].append('other-run')
                if case == 'substring-run':
                    inv['artifacts'][0]['path'] = inv['artifacts'][0]['path'].replace(
                        SOURCE_RUN + '/', SOURCE_RUN + '-other/')
                if case == 'path-traversal':
                    inv['artifacts'][0]['path'] = inv['artifacts'][0]['path'].replace(
                        '/PROPOSALS.md', '/../unrelated/PROPOSALS.md')
                if case == 'bad-sha': inv['artifacts'][0]['sha'] = 'short'
                if case == 'symlink': inv['artifacts'][0]['mode'] = '120000'
                if case == 'duplicate-path': inv['artifacts'].append(deepcopy(inv['artifacts'][0]))
                if case == 'negative-size': inv['artifacts'][0]['size'] = -1
                if case == 'false-disposition': inv['disposition'] = 'approved'
                repair_facts = replace(repair_facts, artifact={'ideation_supersession': inv})
                before = deepcopy(state)
                with self.assertRaises(Rejected): apply(state, command, FRONT, repair_facts)
                self.assertEqual(state, before)

    def test_prior_attempt_namespace_and_contributors_are_preserved(self):
        state, facts, tid = stranded()
        target = task(state, tid)
        prior = {'worker_id': 'W1', 'run_id': 'older-proposal-run', 'generation': 0,
                 'disposition': 'empty-ideation-fenced'}
        target['attempt_history'] = [prior]
        target['authored_by'] = ['W1']
        command, repair_facts = recovery(state, facts, tid)
        out, _ = apply(state, command, FRONT, repair_facts)
        self.assert_preserved_and_released(state, out, tid,
            repair_facts.artifact['ideation_supersession'], RECOVERY_ID)
        self.assertEqual(task(out, tid)['attempt_history'][0], prior)
        self.assertEqual(task(out, tid)['authored_by'], ['W1'])

    def test_known_empty_namespace_is_preserved_without_inventing_a_result(self):
        state, facts, tid = stranded()
        command, repair_facts = recovery(state, facts, tid)
        inv = deepcopy(repair_facts.artifact['ideation_supersession'])
        inv['artifacts'] = []
        repair_facts = replace(repair_facts, artifact={'ideation_supersession': inv})
        out, _ = apply(state, command, FRONT, repair_facts)
        self.assert_preserved_and_released(state, out, tid, inv, RECOVERY_ID)
        self.assertEqual(out['questions'], state['questions'])

    def test_authorization_cannot_supersede_a_later_resumed_attempt(self):
        state, facts, tid = preparing(enabled=False)
        owner = task(state, tid)['owner']
        command = cmd(state, 'fence_empty_ideation', tid,
            {'source_run_id': owner['run_id'], 'source_generation': owner['generation']})
        fence_facts = replace(facts, now='2026-11-15T08:00:00Z', artifact={
            'empty_ideation_namespace': {'task_id': tid,
                'run_id': owner['run_id'], 'generation': owner['generation']},
            'observed_commit': OBSERVED})
        state, _ = apply(state, command, HEALTH, fence_facts)
        command, auth_facts = authorization(state, facts, tid, evidence=False)
        state, receipt = apply(state, command, FRONT,
            replace(auth_facts, now='2026-11-15T08:01:00Z'))
        # Make this fixture's admitted bounded plan terminal before the next
        # valid exhaustion retry; no real scientific work is being executed.
        for plan_id in receipt['response']['task_ids']:
            task(state, plan_id).update(status='completed',
                completed_at='2026-11-15T08:02:00Z',
                result={'no_continuation': True, 'commit': 'f' * 40})
        command = cmd(state, 'resume_ideation', tid)
        command['run_id'] = 'later-resumed-proposal-run'
        state, _ = apply(state, command, W2,
            replace(facts, now='2026-11-15T08:03:00Z', lease_token='replacement-owner'))
        command, repair_facts = recovery(state, configured(facts), tid)
        repair_facts = replace(repair_facts, now='2026-11-15T08:04:00Z')
        before = deepcopy(state)
        with self.assertRaises(Rejected): apply(state, command, FRONT, repair_facts)
        self.assertEqual(state, before)

    def test_completed_accepted_slate_is_preserved_without_false_cancellation(self):
        state, facts, tid = preparing()
        state, _ = apply(state, cmd(state, 'propose', tid, {'artifact': PROPOSAL_REF}),
                         W2, replace(facts, proposal=PROPOSAL))
        source = deepcopy(task(state, tid))
        command, auth_facts = authorization(state, facts, tid, evidence=False)
        out, _ = apply(state, command, FRONT, auth_facts)
        self.assertEqual(task(out, tid), source)
        self.assertEqual(out['approval_gate']['status'], 'superseded-by-explicit-intake')
        self.assertEqual(out['approval_gate']['proposal_commit'], PROPOSAL_REF['commit'])
        self.assertEqual(out['approval_gate']['approved_ids'], [])
        self.assertIsNone(out['workers']['W2']['current_task'])

