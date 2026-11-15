"""Executable reference for the lab CONTROL statechart; NOT a live queue adapter.

Task/lease transitions remain in pool_rules.py until an explicitly tested migration.
The host must authenticate Principal and construct Facts from a fresh, verified repo
snapshot. Never trust authority flags copied from a worker, graph node or event body.
The reducer does no I/O, reads no clock and executes no returned effects.
"""
from __future__ import annotations
from copy import deepcopy
from dataclasses import dataclass
from hashlib import sha256
import json
from typing import Any

MODES = frozenset({'running', 'ideating', 'awaiting_approval', 'paused'})

class Rejected(ValueError):
    """Command is invalid in this state, context or authority."""

@dataclass(frozen=True)
class Principal:
    actor_id: str
    role: str  # front_desk, worker or health; supplied by trusted adapter

@dataclass(frozen=True)
class Facts:
    # Counts are pool-wide, not just caller-eligible work. They exclude ONLY
    # the singleton ideation task owned by this command, never other tasks.
    ready: int = 0
    running: int = 0
    pending_review: int = 0
    pending_synthesis: int = 0
    pending_intake: int = 0
    unresolved_operations: int = 0
    exhausted_by_synthesis: bool = False
    ideation_lease_owned: bool = False
    verified_proposal_commits: frozenset[str] = frozenset()
    registered_workers: tuple[str, ...] = ()
    gate_suspended_workers: tuple[str, ...] = ()
    continuation_verified: bool = False
    # IDs below come only from a genuine user decision verified by front desk.
    human_decision_ref: str | None = None
    human_selected_ids: tuple[str, ...] = ()
    human_proposal_commit: str | None = None
    human_request_id: str | None = None

    def exhausted(self) -> bool:
        counts = (self.ready, self.running, self.pending_review,
                  self.pending_synthesis, self.pending_intake,
                  self.unresolved_operations)
        return self.exhausted_by_synthesis and all(n == 0 for n in counts)


def initial() -> dict[str, Any]:
    return {'schema': 'lab-control-reference-v1', 'mode': 'running',
            'health': 'unknown', 'revision': 0, 'proposal': None,
            'paused_from': None, 'authorizations': [], 'journal': [],
            'processed': {}, 'outbox': []}


def apply(state: dict[str, Any], event: dict[str, Any], actor: Principal,
          facts: Facts) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Return next state and durable effect INTENTS, or reject without mutation.

    Required event fields: id, type, expected_revision. Data is an optional dict.
    A repeated identical ID is a no-op even if the old expected_revision is stale.
    Different content/actor under the same ID is rejected, not deduplicated.
    """
    if state.get('schema') != 'lab-control-reference-v1' or state.get('mode') not in MODES:
        raise Rejected('Unknown model state/schema')
    if not isinstance(event.get('id'), str) or not event['id']:
        raise Rejected('Event ID required')
    if actor.role not in {'front_desk', 'worker', 'health'} or not actor.actor_id:
        raise Rejected('Trusted actor identity required')
    envelope = {'event': event, 'actor': {'id': actor.actor_id, 'role': actor.role}}
    digest = sha256(json.dumps(envelope, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    if event['id'] in state['processed']:
        if state['processed'][event['id']] != digest:
            raise Rejected('Idempotency ID reused for different event/actor')
        return deepcopy(state), []
    if type(event.get('expected_revision')) is not int or event['expected_revision'] != state['revision']:
        raise Rejected('Stale or absent expected revision')
    data = event.get('data', {})
    if not isinstance(data, dict):
        raise Rejected('Event data must be an object')
    s = deepcopy(state)
    effects: list[dict[str, Any]] = []
    kind, mode = event.get('type'), s['mode']

    def effect(name: str, **payload: Any) -> None:
        effects.append({'id': f"{event['id']}:{len(effects)}", 'kind': name,
                        'payload': payload, 'status': 'pending'})

    def user_decision() -> None:
        if actor.role != 'front_desk' or not facts.human_decision_ref:
            raise Rejected('Genuine front-desk user decision required')

    if kind == 'ExhaustionConfirmed':
        if mode != 'running' or actor.role != 'worker' or not facts.exhausted() or not facts.ideation_lease_owned:
            raise Rejected('Need pool-wide exhaustion and exclusive ideation lease')
        s['mode'] = 'ideating'
    elif kind == 'AuthorizedWorkArrived':
        if mode != 'ideating' or actor.role not in {'worker', 'front_desk'} or not facts.continuation_verified:
            raise Rejected('Only verified existing-scope work may abort ideation')
        s['mode'] = 'running'
        effect('DeferProposalSlate')
    elif kind == 'ProposalRecorded':
        options, commit = data.get('option_ids'), data.get('commit')
        if mode != 'ideating' or actor.role != 'worker' or not facts.ideation_lease_owned or not facts.exhausted():
            raise Rejected('Ideation owner must recheck exhaustion before proposal hold')
        if not isinstance(commit, str) or len(commit) != 40 or any(c not in '0123456789abcdef' for c in commit) or commit not in facts.verified_proposal_commits:
            raise Rejected('Proposal artifact must be read back at exact commit')
        if not isinstance(options, list) or not options or any(not isinstance(x, str) or not x for x in options) or len(set(options)) != len(options):
            raise Rejected('Stable unique proposal option IDs required')
        s['mode'] = 'awaiting_approval'
        s['proposal'] = {'commit': commit, 'option_ids': options, 'notification': 'pending'}
        effect('NotifyProposal', proposal_commit=commit, option_ids=options)
        effect('SuspendRegisteredWorkers', worker_ids=list(facts.registered_workers))
    elif kind == 'ProposalApproved':
        user_decision()
        selected = data.get('option_ids')
        proposal = s['proposal']
        if mode != 'awaiting_approval' or not proposal:
            raise Rejected('No active proposal gate')
        if data.get('commit') != proposal['commit'] or facts.human_proposal_commit != proposal['commit']:
            raise Rejected('User approval must bind exact proposal commit')
        if not isinstance(selected, list) or not selected or len(set(selected)) != len(selected) or set(selected) - set(proposal['option_ids']):
            raise Rejected('Approval must select valid proposal IDs')
        if set(selected) != set(facts.human_selected_ids):
            raise Rejected('Event scope exceeds or changes actual user approval')
        s['authorizations'].append({'commit': proposal['commit'], 'option_ids': selected,
                                    'decision_ref': facts.human_decision_ref})
        s['mode'] = 'running'
        effect('ActivateApprovedOptions', proposal_commit=proposal['commit'], option_ids=selected)
        effect('ResumeGateSuspendedWorkers', worker_ids=list(facts.gate_suspended_workers))
        s['proposal'] = None
    elif kind == 'UserRequestAuthorized':
        user_decision()
        if mode == 'paused' or not facts.human_request_id or data.get('request_id') != facts.human_request_id:
            raise Rejected('Explicit pause must be resolved; request must match real authorization')
        if s['proposal']:
            effect('ArchiveUnselectedProposals', proposal_commit=s['proposal']['commit'])
        s['authorizations'].append({'request_id': facts.human_request_id, 'decision_ref': facts.human_decision_ref})
        s['proposal'] = None
        s['mode'] = 'running'
        effect('ResumeGateSuspendedWorkers', worker_ids=list(facts.gate_suspended_workers))
    elif kind == 'UserPaused':
        user_decision()
        if mode != 'paused':
            s['paused_from'], s['mode'] = mode, 'paused'
            effect('SuspendRegisteredWorkers', worker_ids=list(facts.registered_workers))
    elif kind == 'UserResumed':
        user_decision()
        if mode != 'paused':
            raise Rejected('Lab is not user-paused')
        s['mode'] = s['paused_from'] or 'running'
        s['paused_from'] = None
        # A generic resume must not erase an earlier approval hold.
        if s['mode'] == 'running':
            effect('ResumeUserPausedWorkers')
    elif kind == 'HealthRecorded':
        if actor.role not in {'health', 'front_desk'} or data.get('health') not in {'healthy', 'degraded', 'needs_attention'}:
            raise Rejected('Invalid health observation/authority')
        s['health'] = data['health']  # Never implicitly changes dispatch/approval.
    else:
        raise Rejected('Unknown event; fail closed')

    s['revision'] += 1
    s['processed'][event['id']] = digest
    s['journal'].append({'event': deepcopy(event), 'actor_id': actor.actor_id,
                         'from': mode, 'to': s['mode'], 'revision': s['revision']})
    s['outbox'].extend(deepcopy(effects))
    return s, effects


def may_dispatch(state: dict[str, Any], task_kind: str) -> bool:
    """Only the LAB MODE guard. NOT dependency/authority/lease/resource admission."""
    if state['mode'] == 'running':
        return task_kind in {'research', 'discovery', 'review', 'synthesis', 'publish', 'plan', 'reconcile'}
    if state['mode'] == 'ideating':
        return task_kind == 'reconcile'  # Ideator continues under its existing lease.
    if state['mode'] == 'awaiting_approval':
        return task_kind in {'reconcile', 'notification_recovery'}
    return False  # User pause: read-only health is not a writable task dispatch.
