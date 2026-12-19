"""Deterministic v3 admission. No network, clocks, model calls, or side effects.
Principal and Facts are host-supplied; command JSON cannot grant authority.
Execution status is never a scientific truth assessment.
"""
from __future__ import annotations
from copy import deepcopy
from dataclasses import dataclass, field, asdict
from datetime import datetime, timedelta, timezone
import hashlib
import json
import re
from attempts import (AttemptRejected, ELIGIBLE_KINDS, migrate_v3_task,
    begin as begin_attempt, eligible as attempt_eligible, active as active_attempts,
    fence as fence_attempt, locate as locate_attempt, owner_id as attempt_owner_id,
    heartbeat as beat_attempt, checkpoint as record_checkpoint,
    adopt_checkpoint as reuse_checkpoint, complete as win_attempt,
    report_interruption as interrupt_attempt, late_evidence as record_late_evidence,
    diagnose as attempt_diagnose, recover_complete as recover_attempt)

def checked_attempt(fn, *args, **kwargs):
    try:
        return fn(*args, **kwargs)
    except AttemptRejected as e:
        raise Rejected(str(e)) from e

class Rejected(ValueError):
    pass

ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.:-]{0,150}$')
SHA = re.compile(r'^[0-9a-f]{40}$')
KINDS = {'research','discovery','review','synthesis','plan','publish','reconcile','ideate','maintenance'}
SCIENCE = {'research','discovery'}
ACTIVE = {'ready','running','blocked','needs_recovery'}
BOUNDED_FOLLOWON = 'bounded-slate-v1'
DESIGN_CONTRIBUTOR_POLICY = 'design-contributors-v1'
ATOMIC_RENEWAL_HANDOFF = 'atomic-descendants-v1'

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)

def digest(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()

def dt(s):
    x = datetime.fromisoformat(s.replace('Z','+00:00'))
    if x.tzinfo is None:
        raise Rejected('Timezone required')
    return x

def iso(t):
    return t.astimezone(timezone.utc).isoformat().replace('+00:00','Z')

def require(ok, message):
    if not ok:
        raise Rejected(message)


def preserve_design_exclusions(task, facts):
    """Carry declared design provenance into a newly created result review.

    The host records the version on fresh completions. Unversioned historical
    events retain their exact replay behavior. Designers are exclusions from
    independent review, not replacement execution authors or new result credit.
    """
    if (facts.command_ref.get('review_contributor_policy') != DESIGN_CONTRIBUTOR_POLICY
            or 'design_contributors' not in task):
        return
    designers = task['design_contributors']
    excluded = task.get('contributor_exclusions', [])
    for value, label in ((designers, 'Design contributors'), (excluded, 'Contributor exclusions')):
        require(isinstance(value, list) and all(isinstance(w, str) and w and w.strip() == w for w in value),
                label + ' must be a list of nonempty identities')
    if designers:
        task['contributor_exclusions'] = sorted(set(excluded) | set(designers))

@dataclass(frozen=True)
class Principal:
    worker: str
    role: str = 'worker'  # host binds worker/health/front_desk, never from command
    authority_ref: str = ''

@dataclass(frozen=True)
class Facts:
    now: str
    control: dict
    intake: tuple = ()
    artifact: dict | None = None  # adapter fetched report/result/bundle at exact commit
    proposal: dict | None = None
    terminal_run_ref: str | None = None
    user_decision: dict | None = None
    lease_token: str = ''
    command_ref: dict = field(default_factory=dict)
    checkpoint: dict | None = None  # adapter verified immutable checkpoint at exact commit
    cultivation: dict | None = None  # bounded graph/scheduler readbacks, never command-supplied authority
    ideation_context: dict | None = None  # trusted main registry pinned only on new ideation admission
    visitor_runtime: dict | None = None  # host-read immutable fresh-context spawn observation


def bootstrap(old, anchor):
    require(old.get('schema') == 'research-worker-pool-v2', 'Unsupported queue schema')
    require(not any(t['status']=='running' for t in old['tasks']), 'Drain running tasks before migration')
    s=deepcopy(old)
    require('_engine' not in s, 'Already migrated')
    mode = (s.get('approval_gate') or {}).get('status','running')
    if mode in {'open','none'}: mode='running'
    require(mode in {'running','ideating','awaiting_approval','paused'}, 'Unknown lab mode')
    s['_engine']={'schema':'research-admission-v3','mode':mode,'paused_from':None,
                  'anchor':anchor,'journal':[],'receipts':{},'outbox':[],
                  'health':'unknown','authorizations':[],'contexts':{}}
    return s


def task(s, tid):
    ts=[t for t in s['tasks'] if t['id']==tid]
    require(len(ts)==1, 'Missing or duplicate task')
    return ts[0]


def question(s,qid):
    qs=[q for q in s['questions'] if q['id']==qid]
    require(len(qs)==1, 'Unknown question')
    return qs[0]


def admitted_question(s,qid,f):
    q=question(s,qid)
    require(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused'}, 'Question not authorized for work')
    seeds={x['id']:x for x in f.intake}
    seed=seeds.get(qid)
    granted=any(qid in a.get('question_ids',[]) for a in s['_engine']['authorizations'])
    require((seed and seed.get('intent')=='research') or granted, 'No research intake/approval for question')
    return q


def completed_followon_prerequisites(s, record):
    """Check CLOSED, independently reviewed parent work; no truth or novelty upgrade."""
    qid=record['after_question_id']
    matches=[q for q in s['questions'] if q['id']==qid]
    if len(matches)!=1 or matches[0].get('status') not in {'stopped','completed','complete'}:
        return None
    relevant=[t for t in s['tasks'] if t.get('question_id')==qid]
    if not relevant or any(t.get('status') in {'ready','running','blocked','needs_recovery'} for t in relevant):
        return None
    if record.get('followon_policy') == BOUNDED_FOLLOWON:
        from standing_questions import independent_review
        relevant_ids={t['id'] for t in relevant}
        if any(e.get('kind') in {'ReviewLateEvidence','DecompositionNeeded'}
               and (e.get('payload') or {}).get('task_id') in relevant_ids
               and not e.get('resolution_ref') for e in s['_engine'].get('outbox',[])):
            return None
        science=[t for t in relevant if t.get('kind') in SCIENCE and t.get('status')=='completed']
        synth=[t for t in relevant if t.get('kind')=='synthesis' and t.get('status')=='completed']
        if not science or not synth:
            return None
        reviewed=[r for r in relevant if r.get('kind')=='review' and r.get('status')=='completed'
                  and any(independent_review(t,r,s) for t in science)]
        if any(not any(independent_review(t,r,s) for r in reviewed) for t in science):
            return None
        try:
            last=max(synth,key=lambda t:dt(t['completed_at']))
            inputs=[t for t in relevant if t.get('status')=='completed' and t.get('kind') in SCIENCE|{'review'}]
            if any(dt(t['completed_at']) > dt(last['completed_at']) for t in inputs):
                return None
        except (KeyError, TypeError, ValueError, OverflowError):
            return None
        if (last.get('result',{}).get('no_continuation') is not True
            or not ({r['id'] for r in reviewed} &
                    (set(last.get('depends_on',[])) | set(last.get('parent_task_ids',[]))))):
            return None
        evidence=science+reviewed+[last]
        if any(not isinstance(t.get('result',{}).get('commit'),str)
               or not SHA.fullmatch(t['result']['commit']) for t in evidence):
            return None
        refs=[{'task_id':t['id'],'kind':t['kind'],'commit':t['result']['commit'],
               'report_path':t['result'].get('report_path'),'result_path':t['result'].get('result_path')}
              for t in relevant if t.get('status')=='completed' and t.get('result',{}).get('commit')]
        return {'terminal_synthesis_task_id':last['id'],'terminal_synthesis_commit':last['result']['commit'],
                'reviewed_task_ids':[t['id'] for t in reviewed], 'source_artifacts':refs,
                'followon_policy':BOUNDED_FOLLOWON,
                'review_ordering_checked':True}
    synth=[t for t in relevant if t.get('kind')=='synthesis' and t.get('status')=='completed'
           and t.get('result',{}).get('no_continuation') is True and t.get('result',{}).get('commit')]
    if not synth:
        return None
    last=max(synth,key=lambda t:t.get('completed_at',''))
    reviewed=[t for t in relevant if t.get('kind')=='review' and t.get('status')=='completed'
              and t.get('result',{}).get('commit') and t.get('result',{}).get('target_commit')]
    if not reviewed:
        return None
    reviewed_targets={t['result']['target_commit'] for t in reviewed}
    science=[t for t in relevant if t.get('kind') in SCIENCE and t.get('status')=='completed']
    if any(not t.get('result',{}).get('commit') or
           t['result']['commit'] not in reviewed_targets for t in science):
        return None
    refs=[{'task_id':t['id'],'kind':t['kind'],'commit':t['result']['commit'],
           'report_path':t['result'].get('report_path'),'result_path':t['result'].get('result_path')}
          for t in relevant if t.get('status')=='completed' and t.get('result',{}).get('commit')]
    return {'terminal_synthesis_task_id':last['id'],'terminal_synthesis_commit':last['result']['commit'],
            'reviewed_task_ids':[t['id'] for t in reviewed], 'source_artifacts':refs}


def attempt_mode(s):
    return s.get('_engine', {}).get('attempt_mode') == 'v4'


def v4_task(s,t):
    return attempt_mode(s) and t.get('kind') in ELIGIBLE_KINDS


def attempt_identity(t,c,p):
    aid=checked_attempt(attempt_owner_id,t,p.worker,
                        c.get('lease_token'),c.get('generation'),
                        c.get('attempt_id'))
    a=checked_attempt(locate_attempt,t,aid,c.get('lease_token'))
    require(a['worker_id']==p.worker and a['generation']==c.get('generation'),
            'Lost attempt generation or owner')
    return a


def live_owners(s):
    """Count admitted attempts, not inferred live processes or task rows."""
    out=[]
    for t in s['tasks']:
        if t.get('status')!='running':continue
        if v4_task(s,t) and 'attempts_v4' in t:
            out.extend((t,a) for a in active_attempts(t))
        elif t.get('owner'):
            out.append((t,t['owner']))
    return out


def capacity(s, t, control, worker=None):
    """Legacy shared cap, with explicitly configured maintenance/visitor pools.

    The recorded CONTROL in historical replay retains the old shared policy.
    Maintenance classification is by task kind; identity_gate still forbids
    ordinary workers from using maintenance admissions and vice versa.
    The visitor pool is restricted to registered, exactly bound review grants;
    a visitor-looking label or an ordinary review never gains an extra slot.
    """
    budget = control['budgets']
    occupants = live_owners(s)
    limit = budget['max_running_tasks']
    if 'max_running_visitor_tasks' in budget:
        from visitors import bound_target
        visitor_limit = budget['max_running_visitor_tasks']
        require(type(visitor_limit) is int and 1 <= visitor_limit <= 3,
                'Only one to three separate visitor review slots are supported')
        from standing_reviewers import is_member as standing_member
        def visitor_review(candidate, identity):
            record = s['workers'].get(identity, {})
            return ((record.get('role') == 'visitor' and
                    bound_target(candidate, record.get('grant') or {})) or
                    (candidate.get('kind') == 'review' and standing_member(s,control,identity)))
        identity = worker if worker is not None else (t.get('owner') or {}).get('worker_id')
        if s['workers'].get(identity, {}).get('role') in {'visitor','standing-reviewer'}:
            require(visitor_review(t, identity), 'Visitor capacity is review-only and task-bound')
            used = sum(visitor_review(x, a.get('worker_id')) for x, a in occupants)
            return used, visitor_limit, 'visitor'
        occupants = [(x, a) for x, a in occupants
                     if not visitor_review(x, a.get('worker_id'))]
    if 'max_running_maintenance_tasks' not in budget:
        return len(occupants), limit, 'shared'
    maintenance_limit = budget['max_running_maintenance_tasks']
    require(type(maintenance_limit) is int and maintenance_limit == 1,
            'Only the authorized single maintenance slot is supported')
    maintenance = t['kind'] == 'maintenance'
    count = sum((x['kind'] == 'maintenance') == maintenance for x, _ in occupants)
    return count, maintenance_limit if maintenance else limit, 'maintenance' if maintenance else 'ordinary'


def owned(s,c,p,f):
    t=task(s,c.get('task_id'))
    if v4_task(s,t) and 'attempts_v4' in t:
        require(t['status']=='running','Not a running task')
        attempt_identity(t,c,p)
        return t
    o=t.get('owner') or {}
    require(t['status']=='running' and o.get('worker_id')==p.worker,
            'Not the running owner')
    require(c.get('lease_token')==o.get('token') and c.get('generation')==o.get('generation'),
            'Lost fencing token/generation')
    require(dt(o['lease_expires_at'])>dt(f.now), 'Lease expired: reconciliation required')
    return t


def enable_v4(s):
    """Authorized, journalled gateway migration; idempotent and safe with v3 owners."""
    require(s['_engine'].get('schema')=='research-admission-v3','Unknown source schema')
    if attempt_mode(s):
        return False
    for t in s['tasks']:
        if t.get('status')=='running' and t.get('kind') in ELIGIBLE_KINDS:
            checked_attempt(migrate_v3_task,t)
    s['_engine']['attempt_mode']='v4'
    return True


PLANNER_PUBLICATION_POLICY = 'atomic-finalize-v1'
PLANNER_KINDS = {'plan','synthesis'}


def split_planner(t, control=None):
    """An accepted admission retains its recorded contract across rollouts."""
    if t.get('kind') not in PLANNER_KINDS:
        return False
    if t.get('status') == 'running':
        return (t.get('owner') or {}).get('publication_policy') == PLANNER_PUBLICATION_POLICY
    return (t.get('status') == 'ready'
            and (control or {}).get('planner_publication_policy') == PLANNER_PUBLICATION_POLICY)


def resources(t, control=None):
    r=set(t.get('resource_keys',[]))
    if split_planner(t, control):
        r.discard('publication')
        r.add('planner-question:'+t['question_id'])
    elif (t['kind'] in {'synthesis','plan','publish','reconcile'} or
          (t['kind']=='ideate' and t.get('proposal_preparation')!=PARALLEL_PROPOSALS)):
        r.add('publication')
    if t['kind']=='ideate': r.add('ideation')
    return r


def planner_finalization(s,t, data, *, handoff=False):
    # Shared publication is serialized by the trusted gateway's revision/CAS.
    # Legacy owners of the exclusive publication resource still take precedence.
    if not split_planner(t):
        return
    require(not any(x['id'] != t['id'] and x.get('status') == 'running'
                    and 'publication' in resources(x) for x in s['tasks']),
            'Legacy publisher busy; retain draft and retry atomic finalization')
    if handoff:
        require(data.get('finalize') is True,
                'Split planner must publish handoff and finish in one atomic command')


PARALLEL_PROPOSALS = 'parallel-maintenance-v1'


def proposal_background(s,t):
    """Only installed maintenance and its exact nonexperimental method reviews.

    A Graph Validation experiment (or review/synthesis of its scientific result)
    remains ordinary work. This classification grants no work or review rights.
    """
    cultivation=s['_engine'].get('cultivation')
    if not cultivation:
        return False
    project=cultivation.get('config',{}).get('project_id')
    return bool(project and t.get('question_id')==project and
                (t.get('kind')=='maintenance' or
                 (t.get('kind')=='review' and t.get('nonexperimental') is True
                  and t.get('target_methods') and not t.get('target_task'))))


def proposal_obligations(s,exclude=None):
    """Keep deferred housekeeping visible; never mark it completed or assessed."""
    return [{'task_id':t['id'],'kind':t['kind'],'status':t['status'],
             'question_id':t.get('question_id'),'target_commit':t.get('target_commit'),
             'target_methods':deepcopy(t.get('target_methods',[]))}
            for t in s['tasks'] if t['id']!=exclude and t['status'] in ACTIVE
            and proposal_background(s,t)]


def parallel_proposal_gate(s,status):
    gate=s.get('approval_gate') or {}
    return gate.get('scope')=='new-research' and gate.get('status')==status


def pinned_standing_slate(s, gate):
    """Bind new delegated paths to a completed, host-verified proposal admission."""
    from standing_questions import validate_context
    commit=gate.get('proposal_commit')
    require(isinstance(commit,str) and SHA.fullmatch(commit)
            and gate.get('scope')=='new-research'
            and gate.get('proposal_preparation')==PARALLEL_PROPOSALS,
            'An accepted parallel proposal slate is required')
    ideators=[t for t in s['tasks'] if t.get('kind')=='ideate' and t.get('status')=='completed'
              and t.get('result',{}).get('commit')==commit
              and t.get('proposal_preparation')==PARALLEL_PROPOSALS]
    require(len(ideators)==1,'Exact completed proposal source required')
    context=ideators[0].get('ideation_context')
    validate_context(context)
    require(gate.get('standing_questions_ref')==context['registry_ref']
            and isinstance(gate.get('standing_synthesis'),dict)
            and gate['standing_synthesis'], 'Accepted standing-question synthesis required')
    return context


def exhaustible(s,f,exclude=None,*,parallel=False):
    cultivation=s['_engine'].get('cultivation')
    if cultivation and not parallel:
        require(cultivation.get('scheduler',{}).get('state')=='idle-exhausted'
                and not cultivation.get('pending_effect')
                and not cultivation.get('scheduler',{}).get('reconciliation_required'),
                'Installed cultivation must finish its bounded inventory before ideation')
    require(not any(t['id']!=exclude and t['status'] in ACTIVE
                    and not (parallel and proposal_background(s,t)) for t in s['tasks']),
            'Pending, running or blocked work is not exhaustion')
    if parallel:
        from standing_questions import independent_review
        require(not any(t.get('kind') in SCIENCE and t.get('status')=='completed'
                        and not any(independent_review(t,r,s) for r in s['tasks'])
                        for t in s['tasks']),
                'Unreviewed scientific results remain before proposal preparation')
    seen=set(s.get('processed_intake_ids',[]))
    require(not any(x.get('intent')=='research' and x['id'] not in seen for x in f.intake),
            'Unprocessed research intake remains')
    require(s['_engine']['health']!='needs_attention','Unresolved operational uncertainty')
    require(not any(x.get('status')=='armed' for x in s['_engine'].get('deferred_followons',[])),
            'Approved conditional follow-on must be activated before ideation')
    require(not any(x.get('kind') in {'ReviewLateEvidence','DecompositionNeeded'} and
                    not x.get('resolution_ref') for x in s['_engine'].get('outbox',[])),
            'Unresolved late scientific evidence or decomposition blocks ideation')
    candidates=[t for t in s['tasks'] if t['status']=='completed' and t['kind'] in {'synthesis','plan'}]
    require(candidates, 'Need a completed synthesis before exhaustion')
    last=max(candidates,key=lambda t:t.get('completed_at',''))
    require((last.get('result') or {}).get('no_continuation') is True,
            'Last synthesis did not justify exhaustion')


# A stale command is not a new request. Only these transitions have a
# reviewed current-state revalidation contract; everything else remains CAS.
_REBASE_WINDOW = 32
_REBASE_BACKGROUND = {
    'inspect', 'claim', 'heartbeat', 'checkpoint', 'complete', 'enqueue',
    'decision', 'ideate', 'propose', 'select_proposal',
}
_REBASE_OWNER_BACKGROUND = {'inspect', 'claim', 'heartbeat', 'checkpoint'}
_REBASE_SCHEDULE = {
    'cultivation_schedule_prepare', 'cultivation_schedule_ack',
    'cultivation_schedule_ack_matching',
}


def resident_rebase_scope(s, c, f):
    """Explicit opt-in; the normal transition still checks every admission guard.

    Scientific completion/publication is safe only across the narrow background
    events below. Different task IDs alone do not establish independence: review
    completion, for example, also changes its source task and question.
    """
    typ = c.get('type')
    if typ in {'claim', 'complete'}:
        return task(s, c.get('task_id'))['kind'] in SCIENCE | PLANNER_KINDS | {'review'}
    if typ in {'enqueue', 'decision'}:
        return (c.get('data', {}).get('finalize') is True
                and task(s, c.get('task_id'))['kind'] in PLANNER_KINDS)
    if typ == 'ideate':
        return f.control.get('on_exhaustion', {}).get('proposal_preparation') == PARALLEL_PROPOSALS
    if typ == 'propose':
        t = task(s, c.get('task_id'))
        return t['kind'] == 'ideate' and t.get('proposal_preparation') == PARALLEL_PROPOSALS
    if typ == 'select_proposal':
        gate = s.get('approval_gate') or {}
        return (gate.get('scope') == 'new-research'
                and gate.get('proposal_preparation') == PARALLEL_PROPOSALS)
    return False


def maintenance_rebase_background(s, event):
    """Prove an accepted CURATOR event did not change a resident's work basis.

    Use recorded host facts and the matching embedded receipt, never current
    scheduler state or a worker-authored claim that an old event was harmless.
    Missing historical facts fail closed for this newly supported crossing.
    """
    cultivation = s['_engine'].get('cultivation') or {}
    if (event.get('role') != 'maintenance' or event.get('actor') != 'CURATOR'
            or cultivation.get('config', {}).get('enabled') is not True):
        return False
    command = event['command']
    typ = event.get('type')
    receipt = s['_engine']['receipts'].get(event.get('id')) or {}
    if not (receipt.get('status') == 'accepted'
            and receipt.get('id') == command.get('id') == event.get('id')
            and receipt.get('type') == command.get('type') == typ
            and receipt.get('worker_id') == 'CURATOR'
            and receipt.get('revision') == event['revision']
            and receipt.get('fingerprint') == digest({
                'command': command, 'principal': ['CURATOR', 'maintenance']})):
        return False
    response = receipt.get('response') or {}
    verified = event.get('verified_inputs') or {}
    facts = verified.get('cultivation') or {}
    observed = facts.get('scheduler') or {}
    if typ in {'cultivation_open', 'claim', 'heartbeat'}:
        tid = response.get('task_id') if typ == 'cultivation_open' else command.get('task_id')
        matches = [t for t in s['tasks'] if t['id'] == tid]
        return (len(matches) == 1 and proposal_background(s, matches[0])
                and matches[0]['kind'] == 'maintenance'
                and (typ != 'cultivation_open' or observed.get('enabled') is True))
    if typ in _REBASE_SCHEDULE:
        if observed.get('enabled') is not True:
            return False
        # An idle-disable prepare also observes an enabled scheduler. Its
        # intended effect, not that preflight observation, decides eligibility.
        effect = response if typ == 'cultivation_schedule_prepare' else observed
        return (effect.get('enabled') is True and type(effect.get('hours')) is int
                and effect['hours'] in {1, 3, 6, 12}
                and (typ == 'cultivation_schedule_prepare'
                     or (response.get('acknowledged') is True
                         and response.get('stale') is False
                         and response.get('reconciliation_required') is False)))
    if typ == 'complete':
        artifact = verified.get('artifact') or {}
        ref = command.get('data', {}).get('artifact')
        published = response.get('artifact') or {}
        result = published.get('cultivation') or {}
        body = facts.get('pass') or {}
        return (isinstance(ref, dict) and bool(ref)
                and facts.get('pass_ref') == artifact.get('ref') == ref
                and all(published.get(k) == v for k, v in ref.items())
                and facts.get('inspection_only') is True
                and all(facts.get(k) == [] for k in
                        ('new_methods', 'amendments', 'assessments', 'review_requests', 'contributors'))
                and artifact.get('method_contributors') == []
                and artifact.get('method_assessments_verified') is False
                and body.get('experiments_performed') is False
                and body.get('new_derivations_performed') is False
                and body.get('outcome') == result.get('outcome') == 'inspected'
                and all(body.get(k, []) == [] for k in
                        ('experiment_requests', 'review_requests', 'amendments'))
                and result.get('useful') is False
                and result.get('experiment_tasks') == result.get('review_tasks') == []
                and type(result.get('hours')) is int and result['hours'] in {1, 3, 6, 12})
    return False


def revision_rebase(old, c, p, f):
    """Return audit metadata for a compatible stale command, or reject.

    The host has hydrated the journal and rebuilt verified facts from this
    exact state. This is an additional gate, not a substitute for any
    transition's authorization, artifact, dependency, or ownership checks.
    Replay uses the same original command and recorded facts.
    """
    expected = c.get('expected_revision')
    actual = old['revision']
    require(type(expected) is int, 'Stale expected revision')
    if expected == actual:
        return None
    require(0 < actual - expected <= _REBASE_WINDOW, 'Stale expected revision')
    engine = old['_engine']
    require(engine['mode'] == 'running' and f.control.get('enabled') is True,
            'Stale expected revision: lab not running')
    typ = c.get('type')
    maintenance = (p.role == 'maintenance' and p.worker == 'CURATOR'
                   and typ in ({'cultivation_open', 'claim', 'heartbeat', 'complete'}
                               | _REBASE_SCHEDULE | {'cultivation_fence_empty'}))
    ordinary_owner = (p.role == 'worker' and p.worker in f.control.get('workers', {})
                      and typ in {'heartbeat', 'checkpoint'})
    resident = (p.role == 'worker' and p.worker in {'W1', 'W2', 'W3'}
                and p.worker in f.control.get('workers', {})
                and resident_rebase_scope(old, c, f))
    require(maintenance or ordinary_owner or resident,
            'Stale expected revision: operation requires exact revision')
    if maintenance:
        require(engine.get('cultivation', {}).get('config', {}).get('enabled') is True,
                'Stale expected revision: cultivation not enabled')
        if typ in {'claim', 'heartbeat', 'complete'}:
            require(task(old, c.get('task_id'))['kind'] == 'maintenance',
                    'Stale expected revision: not a maintenance task')
        if typ == 'complete':
            # Quiescence/idle-disable decisions retain strict CAS. Ordinary
            # inspection completions still validate their exact admitted
            # snapshot against a newly computed current dependency view.
            result = (f.cultivation or {}).get('pass') or {}
            require(result and result.get('outcome') != 'no-op',
                    'Stale expected revision: no-op completion needs exact revision')
        if typ == 'cultivation_fence_empty':
            # Only the exact expired admission and a fresh empty-namespace
            # proof may cross unrelated activity. The host binds this proof
            # and the state to one branch head and CAS-publishes against that
            # head, so a newly written partial artifact forces revalidation.
            from cultivation import recoverable
            current = recoverable(old, c, p, f)
            owner = current['owner']; data = c.get('data', {})
            require(type(data.get('source_generation')) is int
                    and data['source_generation'] == owner['generation'] == current['generation']
                    and data.get('source_run_id') == owner['run_id'],
                    'Stale expected revision: exact maintenance source identity required')
            verified = f.cultivation or {}
            observed = verified.get('empty_namespace')
            pinned = verified.get('state_snapshot_commit')
            namespace = 'lab/factory/cultivation/runs/' + current['id'] + '/' + owner['run_id']
            require(isinstance(pinned, str) and SHA.fullmatch(pinned)
                    and isinstance(observed, dict) and observed.get('commit') == pinned
                    and observed.get('path') == namespace
                    and observed.get('run_id') == owner['run_id']
                    and observed.get('generation') == owner['generation'],
                    'Stale expected revision: exact snapshot empty-namespace proof required')
        if typ in _REBASE_SCHEDULE or typ == 'cultivation_open':
            observed = (f.cultivation or {}).get('scheduler') or {}
            from repository_identity import same_ref
            require(observed.get('artifact_ref') and c.get('data', {}).get('scheduler_ref')
                    and same_ref(observed['artifact_ref'], c['data']['scheduler_ref']),
                    'Stale expected revision: exact scheduler observation required')
            try:
                age = (dt(f.now) - dt(observed['observed_at'])).total_seconds()
            except (KeyError, ValueError, TypeError, AttributeError, OverflowError):
                raise Rejected('Stale expected revision: invalid scheduler observation time')
            require(0 <= age <= 600 and observed.get('enabled') is True,
                    'Stale expected revision: scheduler observation must be fresh and enabled')
            if typ in _REBASE_SCHEDULE:
                cultivation = engine['cultivation']
                effect = cultivation.get('pending_effect') or {}
                generation = c['data'].get('generation')
                require(type(generation) is int and generation == effect.get('generation')
                        == cultivation.get('effect_generation')
                        and effect.get('enabled') is True and effect.get('hours') in {1,3,6,12},
                        'Stale expected revision: changed or non-enabled scheduler effect')
                statuses = {'intent'} if typ == 'cultivation_schedule_prepare' else (
                    {'prepared'} if typ == 'cultivation_schedule_ack' else {'intent','prepared'})
                require(effect.get('status') in statuses,
                        'Stale expected revision: scheduler phase changed')
                boundary = effect.get('prepared_at') if effect['status'] == 'prepared' else effect.get('created_at')
                require(boundary and dt(observed['observed_at']) >= dt(boundary),
                        'Stale expected revision: observation predates scheduler effect')
                require(cultivation['scheduler'].get('state') in {'registered','enabled'}
                        and not cultivation['scheduler'].get('reconciliation_required'),
                        'Stale expected revision: scheduler requires reconciliation')
    # Require the base event as well as every subsequent revision. Unknown
    # history, migration gaps, control/intake changes and holds fail closed.
    # The segmented store hydrates the full logical journal before apply().
    history = [j for j in engine['journal'] if expected <= j['revision'] <= actual]
    require([j['revision'] for j in history] == list(range(expected, actual + 1)),
            'Stale expected revision: incomplete intervening history')
    context = digest({'control': f.control, 'intake': list(f.intake)})
    require(all(j.get('context_hash') == context for j in history),
            'Stale expected revision: control or intake changed')
    require(history[0].get('to') == 'running',
            'Stale expected revision: base was not running')
    allowed = _REBASE_BACKGROUND if maintenance else _REBASE_OWNER_BACKGROUND
    extended = resident
    for event in history[1:]:
        require(event.get('from') == event.get('to') == 'running',
                'Stale expected revision: intervening hold or mode change')
        require(event.get('actor') != p.worker,
                'Stale expected revision: intervening command by same actor')
        require(isinstance(event.get('command'), dict),
                'Stale expected revision: missing intervening command')
        background = (event.get('type') == 'reconcile_outbox' and event.get('role') == 'projector'
                      and event.get('actor') == 'GATEWAY' or
                      event.get('role') == 'worker' and event.get('actor') in f.control.get('workers', {})
                      and event.get('type') in allowed)
        if not background and not maintenance:
            background = maintenance_rebase_background(old, event)
            extended = extended or background
        require(background, 'Stale expected revision: incompatible intervening operation')
        if c.get('task_id') is not None:
            require(event['command'].get('task_id') != c['task_id'],
                    'Stale expected revision: intervening operation on same task')
    return {'expected_revision': expected, 'applied_on_revision': actual,
            'policy': ('guarded-maintenance-fence-v1' if typ == 'cultivation_fence_empty'
                       else 'guarded-resident-v1' if extended else 'guarded-operation-v1')}


def apply(old,c,p,f):
    """Return atomic state/journal/receipt/outbox snapshot. Persistence is adapter CAS."""
    require(old.get('_engine',{}).get('schema')=='research-admission-v3','Not migrated')
    require(isinstance(c,dict) and c.get('schema')=='lab-command-v1','Unknown command schema')
    require(ID.fullmatch(c.get('id','')) is not None,'Invalid command ID')
    require(not any(k in c for k in ('actor','principal','role','facts','control','user_decision')),
            'Command cannot supply authority/facts')
    require(p.role in {'worker','health','front_desk','projector','maintenance'},'Invalid host principal')
    if p.role=='projector':
        require(p.worker=='GATEWAY' and c.get('type')=='reconcile_outbox',
                'Projector can only reconcile effects')
    else:
        from visitors import known as known_worker
        require(p.role=='front_desk' or known_worker(old,f.control,p.worker),'Unregistered worker')
    fp=digest({'command':c,'principal':[p.worker,p.role]})
    prior=old['_engine']['receipts'].get(c['id'])
    if prior:
        require(prior['fingerprint']==fp,'Command ID collision with changed payload/actor')
        return deepcopy(old),deepcopy(prior)
    require(isinstance(c.get('data', {}), dict), 'Data must be object')
    rebase = revision_rebase(old,c,p,f)
    require(f.control.get('enabled') or p.role=='front_desk','Lab disabled')
    from cultivation import identity_gate
    identity_gate(old,c,p)
    from visitors import gate as visitor_gate, retire as retire_visitors
    visitor_registration=visitor_gate(old,c,p,f)
    s=deepcopy(old); m=s['_engine']; typ=c.get('type'); now=dt(f.now)
    if visitor_registration: s['workers'][p.worker]=visitor_registration
    from standing_reviewers import gate as standing_gate
    standing_registration=standing_gate(old,c,p,f)
    if standing_registration: s['workers'][p.worker]=standing_registration
    before=m['mode']; data=c.get('data',{})
    require(isinstance(data,dict),'Data must be object')
    effects=[]; response={}
    def emit(kind,**payload):
        effects.append({'id':c['id']+':'+str(len(effects)), 'kind':kind,
                        'payload':payload,'status':'pending'})
    def human():
        require(p.role=='front_desk' and p.authority_ref and f.user_decision,
                'Explicit authenticated front-desk approval required')
    def done(t,result,credit_current_worker=True):
        owner=t.get('owner')
        t.setdefault('attempt_history',[]).append(deepcopy(owner))
        t.update(status='completed',owner=None,result=result,completed_at=f.now)
        t['authored_by']=sorted(set(t.get('authored_by',[]))|
                              ({p.worker} if credit_current_worker else set()))
        if t['kind']=='reconcile':
            s['last_daily_scan']=f.now
            due=s.get('weekly_review_due_at')
            if due and dt(due)<=now:
                s['weekly_review_due_at']=iso(dt(due)+timedelta(days=7))
        if p.worker in s['workers']: s['workers'][p.worker]['current_task']=None
    def add(t):
        require(ID.fullmatch(t.get('id','')) is not None and t.get('kind') in KINDS,'Invalid new task')
        require(not any(x['id']==t['id'] or x.get('dedupe_key')==t.get('dedupe_key') for x in s['tasks']),
                'Duplicate task/dedupe key')
        s['tasks'].append(t)
    def enqueue_descendants(parent,items,*,renewal_review=None):
        require(isinstance(items,list) and 0<len(items)<=4,'One to four bounded descendants')
        for raw in items:
            if renewal_review is not None:
                require(isinstance(raw,dict),'Renewal descendant must be an object')
                parents=raw.get('parent_task_ids');commits=raw.get('parent_result_commits')
                require(isinstance(parents,list) and isinstance(commits,list) and
                        renewal_review['id'] in parents and renewal_review.get('result',{}).get('commit') in commits,
                        'Renewal descendants must retain the reviewed progress')
            require(raw.get('question_id')==parent['question_id'],'New agenda needs user authority')
            admitted_question(s,raw['question_id'],f)
            require(raw.get('origin')=='continuation' and raw.get('lineage_reason'),'Continuation provenance required')
            first_plan=renewal_review is None and parent['kind']=='plan' and (parent.get('dedupe_key','').startswith('intake:') or parent.get('origin') in {'user-approved-proposal','user-approved-conditional-followon','user-explicit-intake','delegated-proposal-selection','bounded-proposal-followon'})
            if not first_plan:
                require(raw.get('parent_task_ids') and raw.get('parent_result_commits'),'Immutable parent refs required')
                for pid in raw['parent_task_ids']:
                    pt=task(s,pid)
                    require(pt.get('question_id')==parent['question_id'] and pt['status']=='completed' and pt.get('result',{}).get('commit') in raw['parent_result_commits'],'Unverified/cross-question parent')
                    if pt['kind'] in SCIENCE:
                        require(pt.get('result',{}).get('review_status') in {'narrow','approve-with-scope','correct-with-scope','fail'},'Research parent still needs independent review')
            q=question(s,parent['question_id'])
            require(raw.get('round',q.get('round',1))==q.get('round',1),'Cannot bypass round budget by relabelling')
            require(isinstance(raw.get('dedupe_key'),str) and raw['dedupe_key'],'Dedupe key required')
            require(raw.get('kind') in SCIENCE|{'plan','publish'},'Cannot forge review/control tasks')
            require(isinstance(raw.get('task'),str) and raw.get('success') and raw.get('stop'),'Frozen bounded test required')
            new=deepcopy(raw);new.update(status='ready',attempt=0,generation=0,owner=None,authored_by=[],approval_required=False,created_at=f.now,round=q.get('round',1))
            new['depends_on']=sorted(set(new.get('depends_on',[]))|{parent['id']})
            if first_plan:
                new['parent_task_ids']=[parent['id']]
                new['intake_authorization_ref']=f.command_ref
            new['resource_keys']=sorted(resources(new));add(new)
        question(s,parent['question_id'])['status']='ready'
    def finalize_descendants(parent,items):
        from handoffs import finish_handoff, verify_descendants
        require(f.artifact is not None,'Verified planning artifact required')
        verify_descendants(s,parent,items,f.artifact)
        result=finish_handoff(s,parent,c,p,f)
        result['enqueued_task_ids']=[raw['id'] for raw in items]
        for raw in items:
            child=task(s,raw['id'])
            child['parent_task_ids']=sorted(set(child.get('parent_task_ids',[]))|{parent['id']})
            child['parent_result_commits']=sorted(set(child.get('parent_result_commits',[]))|{f.artifact['ref']['commit']})
        return result

    if typ=='decompose_ent26':
        human()
        from ent26_resolution import resolve
        response=resolve(s,c,f,enqueue_descendants)
    elif typ=='install_cultivation':
        from cultivation import install
        human()
        response=install(s,c,p,f)
        suspended=(s.get('approval_gate') or {}).get('suspended_worker_ids',[])
        if suspended: emit('ResumeGateSuspendedWorkers',worker_ids=suspended)
    elif typ=='cultivation_open':
        from cultivation import open_pass
        response=open_pass(s,c,p,f)
    elif typ=='cultivation_arm_recovery':
        from cultivation import arm_recovery
        response=arm_recovery(s,c,p,f)
    elif typ=='cultivation_recovery_backoff':
        from cultivation import recovery_backoff
        response=recovery_backoff(s,c,p,f)
    elif typ=='cultivation_schedule_prepare':
        from cultivation import schedule_prepare
        response=schedule_prepare(s,c,p,f)
    elif typ=='cultivation_schedule_ack':
        from cultivation import schedule_ack
        response=schedule_ack(s,c,p,f)
    elif typ=='cultivation_schedule_ack_matching':
        from cultivation import schedule_ack_matching
        response=schedule_ack_matching(s,c,p,f)
    elif typ=='cultivation_rearm':
        from cultivation import rearm
        response=rearm(s,c,p,f)
    elif typ=='cultivation_cancel_intent':
        from cultivation import cancel_intent
        response=cancel_intent(s,c,p,f)
    elif typ=='cultivation_fence_empty':
        from cultivation import fence_empty
        response=fence_empty(s,c,p,f)
    elif typ=='cultivation_register_scheduler':
        from cultivation import register_scheduler
        human()
        response=register_scheduler(s,c,p,f)
    elif typ=='reconcile_outbox':
        from outbox_reconcile import plan as reconciliation_plan, apply_plan
        require(p.role=='projector' and p.worker=='GATEWAY','Trusted projector authority required')
        require(f.artifact and f.artifact.get('graph_ref')==data.get('graph_ref'),
                'Trusted graph readback required')
        updates=reconciliation_plan(s,data['graph_ref'],
                                    effect_policy=f.control.get('external_effect_policy'))
        require(updates and updates==data.get('updates'),'Reconciliation must match exact derived plan')
        apply_plan(s,updates,command_id=c['id'],now=f.now)
        response={'reconciled_effect_ids':[u['effect_id'] for u in updates],
                  'counts':{k:sum(u['status']==k for u in updates)
                            for k in sorted({u['status'] for u in updates})}}
    elif typ=='authorize_portfolio':
        from ideation_supersession import enabled as supersession_enabled, supersede_for_portfolio
        human()
        require(f.control.get('enabled') is True,'Disabled lab must remain untouched')
        supersession_policy=supersession_enabled(f.control)
        require(m['mode'] in {'running','awaiting_approval'}
                or (supersession_policy and m['mode']=='ideating'),'Cannot bypass a user pause')
        items=data.get('questions')
        require(isinstance(items,list) and 1<=len(items)<=4,'One to four explicit bounded questions')
        qids=[x.get('question_id') for x in items if isinstance(x,dict)]
        require(len(qids)==len(items) and all(isinstance(qid,str) and ID.fullmatch(qid) for qid in qids)
                and len(set(qids))==len(qids),'Unique bounded question IDs required')
        require(f.user_decision.get('question_ids')==qids,'User decision must bind each question')
        require(not set(qids)&{q['id'] for q in s['questions']},'Duplicate question')
        require(sum(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused','completed','complete'}
                    for q in s['questions'])+len(items)<=f.control['budgets']['max_active_questions'],
                'Active question capacity')
        program=data.get('program_id')
        require(isinstance(program,str) and ID.fullmatch(program),'Program ID required')
        require(type(data.get('target_hours')) is int and 1<=data['target_hours']<=72,'Bounded exploration window')
        ref=data.get('packet_ref')
        require(isinstance(ref,dict) and ref.get('branch')=='main' and SHA.fullmatch(ref.get('commit',''))
                and isinstance(ref.get('path'),str) and ref['path'].startswith('lab/factory/research-programs/')
                and '..' not in ref['path'].split('/'),'Immutable private program packet required')
        require(f.artifact and f.artifact.get('program_packet_ref')==ref,'Host packet readback required')
        for item in items:
            qid=item['question_id']
            for k in ('question','first_test','stop','domain'):
                require(isinstance(item.get(k),str) and item[k].strip(),'Explicit bounded '+k+' required')
            s['questions'].append({'id':qid,'status':'ready','domain':item['domain'],
                  'round':1,'research_units_consumed':0,'program_id':program,
                  'program_packet_ref':deepcopy(ref)})
            tid='plan:'+qid+':'+c['id']
            add({'id':tid,'kind':'plan','question_id':qid,'status':'ready',
                 'priority':30,'depends_on':[],'dedupe_key':'portfolio:'+program+':'+qid,
                 'resource_keys':['publication'],'owner':None,'attempt':0,'generation':0,
                 'authored_by':[],'task':item['question'],'success':item['first_test'],
                 'stop':item['stop'],'origin':'user-explicit-intake',
                 'packet_ref':deepcopy(ref),'program_id':program,
                 'user_decision_ref':f.user_decision['decision_ref']})
        m['authorizations'].append({'decision_ref':f.user_decision['decision_ref'],
             'question_ids':qids,'kind':'explicit-portfolio','program_id':program,
             'packet_ref':deepcopy(ref),'target_hours':data['target_hours'],
             'review_target_at':iso(now+timedelta(hours=data['target_hours']))})
        superseded=supersede_for_portfolio(s,c,p,f) if supersession_policy else None
        if m['mode']=='awaiting_approval' or parallel_proposal_gate(s,'awaiting_selection'):
            gate=s.get('approval_gate') or {}
            gate['status']='superseded-by-explicit-intake'
            m['mode']='running';s['status']='ready'
            emit('ResumeGateSuspendedWorkers',worker_ids=gate.get('suspended_worker_ids',[]))
        response={'question_ids':qids,'task_ids':['plan:'+qid+':'+c['id'] for qid in qids],
                  'program_id':program,'review_target_at':m['authorizations'][-1]['review_target_at']}
        if superseded is not None:
            response['superseded_ideation']=superseded
    elif typ=='supersede_ideation':
        from ideation_supersession import recover
        human()
        response=recover(s,c,p,f)
    elif typ=='open_reconcile':
        # Health can create one genuine, due reconciliation obligation, including
        # during an intentional approval hold. It cannot claim research or clear it.
        require(p.role=='health' and m['mode'] in {'running','awaiting_approval'},
                'Only HEALTH may open a due reconciliation')
        due=s.get('weekly_review_due_at')
        require(isinstance(due,str) and dt(due)<=now,'Weekly review not due')
        require(not any(t['kind']=='reconcile' and t['status'] in ACTIVE for t in s['tasks']),
                'Reconciliation already pending')
        tid='reconcile:weekly:'+''.join(ch for ch in due if ch.isdigit())
        require(not any(t['id']==tid for t in s['tasks']),'Due review already admitted')
        add({'id':tid,'kind':'reconcile','question_id':None,'status':'ready',
             'priority':10,'depends_on':[],'dedupe_key':tid,
             'resource_keys':['publication'],'owner':None,'attempt':0,
             'generation':0,'authored_by':[],
             'task':'Reconcile the weekly portfolio and pending operational effects against immutable canonical evidence; do not alter science, approve proposals, or restart workers.',
             'success':'Append-only operational REPORT/RESULT with exact evidence, confirmed receipts and unresolved effects.',
             'stop':'Missing proof of external effect: record as pending, never invent delivery.',
             'due_at':due})
        response={'task_id':tid,'due_at':due}
    elif typ=='authorize_intake':
        human()
        require(m['mode']=='awaiting_approval' or
                (m['mode']=='running' and parallel_proposal_gate(s,'awaiting_selection')),
                'Explicit new intake requires an approval hold')
        require(isinstance(data.get('question_id'),str) and ID.fullmatch(data['question_id']),
                'Valid question ID required')
        qid=data['question_id']
        require(not any(q['id']==qid for q in s['questions']),'Duplicate question')
        for k in ('question','first_test','stop','domain'):
            require(isinstance(data.get(k),str) and data[k].strip(),'Explicit bounded '+k+' required')
        require(f.user_decision.get('question_id')==qid,'User decision must bind question')
        require(sum(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused'} for q in s['questions'])
                <f.control['budgets']['max_active_questions'],'Active question capacity')
        s['questions'].append({'id':qid,'status':'ready','domain':data['domain'],
                               'round':1,'research_units_consumed':0})
        add({'id':'plan:'+qid+':'+c['id'],'kind':'plan','question_id':qid,
             'status':'ready','priority':30,'depends_on':[],
             'dedupe_key':'explicit-intake:'+c['id'],'resource_keys':['publication'],
             'owner':None,'attempt':0,'generation':0,'authored_by':[],
             'task':data['question'],'success':data['first_test'],'stop':data['stop'],
             'origin':'user-explicit-intake','user_decision_ref':f.user_decision['decision_ref']})
        m['authorizations'].append({'decision_ref':f.user_decision['decision_ref'],
                                    'question_ids':[qid],'kind':'explicit-intake'})
        m['mode']='running';s['status']='ready'
        gate=s.get('approval_gate') or {}
        gate['status']='superseded-by-explicit-intake'
        # The old options stay unapproved. An explicit new question is not
        # approval of any proposal from the previous exhaustion epoch.
        emit('ResumeGateSuspendedWorkers',worker_ids=gate.get('suspended_worker_ids',[]))
        response={'question_id':qid,'task_id':'plan:'+qid+':'+c['id']}
    elif typ=='inspect':
        response={'mode':m['mode'],'revision_before':s['revision'],'task_count':len(s['tasks'])}
    elif typ=='migrate_v4':
        human()
        require(f.control.get('enabled') is True,'Disabled lab must remain untouched')
        response={'migrated':enable_v4(s),'attempt_mode':s['_engine'].get('attempt_mode')}
    elif typ=='claim':
        t=task(s,c.get('task_id'))
        require(m['mode']=='running' or (p.role=='health' and t['kind']=='reconcile' and m['mode']=='awaiting_approval'),'Lab mode prohibits claim')
        require(p.role!='front_desk','Front desk does not masquerade as worker')
        require(p.role!='health' or t['kind']=='reconcile','Health cannot run science')
        require(t['status']=='ready','Task is not ready')
        if t['kind']=='maintenance':
            from cultivation import claim_ready
            claim_ready(s,t,f)
        if t['kind'] not in {'reconcile','review','publish','synthesis','maintenance'}: admitted_question(s,t['question_id'],f)
        running=[x for x in s['tasks'] if x['status']=='running']
        occupants=live_owners(s)
        budget=f.control['budgets']
        used,limit,pool_name=capacity(s,t,f.control,p.worker)
        require(used<limit,'Pool capacity: '+pool_name)
        require(not any(a.get('worker_id')==p.worker for _,a in occupants),'Worker busy')
        desired_resources=resources(t,f.control)
        require(not any(desired_resources&resources(x) for x in running),'Resource already leased')
        if t['kind'] in PLANNER_KINDS and (split_planner(t,f.control)
                or any(split_planner(x) for x in running)):
            require(not any(x.get('kind') in PLANNER_KINDS
                            and x.get('question_id')==t.get('question_id') for x in running),
                    'Question already has an active planner')
        if t['kind'] in SCIENCE:
            require(sum(x['kind'] in SCIENCE for x,_ in occupants)<budget['max_concurrent_research_tasks'],'Research capacity')
            q=question(s,t['question_id'])
            require(t.get('round',1)==q.get('round',1),'Task round is not the admitted question round')
            require(q.get('consecutive_no_leverage',0)<budget['pause_after_consecutive_no_leverage_units'],'No-leverage pause required')
            n=sum(x['kind'] in SCIENCE and x.get('question_id')==t['question_id'] and x.get('round',1)==t.get('round',1) and x['status'] in {'running','completed'} for x in s['tasks'])
            require(n<budget['research_units_per_checkpoint_round'],'Question round needs reviewed renewal')
        for dep in t.get('depends_on',[]): require(task(s,dep)['status']=='completed','Unfinished dependency')
        if t['kind']=='review':
            source={} if t.get('target_methods') else task(s,t['target_task'])
            require(p.worker not in set(source.get('authored_by',[]))|set(t.get('target_authors',[])),'Self review')
            require(t.get('target_methods') or source.get('result',{}).get('commit')==t['target_commit'],'Stale review target')
        require(f.lease_token and c.get('run_id'),'Run/host token required')
        if t['kind'] in PLANNER_KINDS:
            from handoffs import PARTIAL_REPORT_POLICY
            recoveries=t.get('partial_planner_recoveries',[])
            if any(r.get('policy')==PARTIAL_REPORT_POLICY for r in recoveries):
                require(c['run_id'] not in {r.get('run_id') for r in recoveries},
                        'Recovered planner requires a fresh run namespace')
        method_policy=f.command_ref.get('method_policy_version')
        method_policy=method_policy if method_policy in {1,2} and t['kind'] in {'research','discovery','review','plan','synthesis','maintenance'} else None
        if v4_task(s,t):
            authors=(set(source.get('authored_by',[]))|set(t.get('target_authors',[]))) if t['kind']=='review' else ()
            record=checked_attempt(begin_attempt,t,attempt_id=c.get('attempt_id',c['id']),
                   worker_id=p.worker,run_id=c['run_id'],token=f.lease_token,now=f.now,
                   max_attempts=4,target_authors=authors)
            t['generation']=record['generation'];t['attempt']=len(t['attempts_v4'])
            t['owner']={'worker_id':p.worker,'run_id':c['run_id'],'token':f.lease_token,
                'generation':record['generation'],'claimed_at':f.now,'heartbeat_at':f.now,
                'lease_expires_at':iso(now+timedelta(minutes=budget['lease_minutes']))}
            s['workers'][p.worker]['current_task']=t['id']
            if method_policy:
                record['method_policy_version']=method_policy
                next(a for a in t['attempts_v4'] if a['id']==record['id'])['method_policy_version']=method_policy
                t['owner']['method_policy_version']=method_policy
                t['method_policy_version']=method_policy
            response={'task_id':t['id'],'attempt_id':record['id'],'owner':deepcopy(t['owner'])}
        else:
            t['generation']=t.get('generation',0)+1; t['attempt']=t.get('attempt',0)+1
            require(t['attempt']<=budget['max_execution_retries']+1,'Retry budget exhausted')
            t['owner']={'worker_id':p.worker,'run_id':c['run_id'],'token':f.lease_token,
                        'generation':t['generation'],'claimed_at':f.now,'heartbeat_at':f.now,
                        'lease_expires_at':iso(now+timedelta(minutes=budget['lease_minutes']))}
            if split_planner(t,f.control):
                t['owner']['publication_policy']=PLANNER_PUBLICATION_POLICY
            t['resource_keys']=sorted(desired_resources);t['status']='running'
            if method_policy:
                t['owner']['method_policy_version']=method_policy
                t['method_policy_version']=method_policy
            s['workers'][p.worker]['current_task']=t['id']
            response={'task_id':t['id'],'owner':deepcopy(t['owner'])}
    elif typ=='speculate':
        require(attempt_mode(s) and m['mode']=='running' and p.role=='worker','Speculation not admitted')
        t=task(s,c.get('task_id'))
        require(v4_task(s,t) and 'attempts_v4' in t,'Task does not support speculative attempts')
        require(t['status'] in {'running','needs_recovery'},'Task not recoverable')
        if t['kind'] in SCIENCE: admitted_question(s,t['question_id'],f)
        for dep in t.get('depends_on',[]):require(task(s,dep)['status']=='completed','Unfinished dependency')
        authors=()
        if t['kind']=='review':
            source={} if t.get('target_methods') else task(s,t['target_task'])
            authors=set(source.get('authored_by',[]))|set(t.get('target_authors',[]))
            require(t.get('target_methods') or source.get('result',{}).get('commit')==t['target_commit'],'Stale review target')
        require(not any(a.get('worker_id')==p.worker for _,a in live_owners(s)),'Worker busy')
        require(not any(x['id']!=t['id'] and x['status']=='running' and resources(x)&resources(t) for x in s['tasks']),'Resource already leased')
        require(c.get('run_id') and f.lease_token,'Missing run identity')
        previous={a['id']:a['worker_id'] for a in active_attempts(t)}
        record=checked_attempt(begin_attempt,t,attempt_id=c.get('attempt_id',c['id']),
               worker_id=p.worker,run_id=c['run_id'],token=f.lease_token,now=f.now,
               speculative=True,max_attempts=f.control['budgets']['max_execution_retries']+2,
               target_authors=authors)
        occupants=live_owners(s);budget=f.control['budgets']
        used,limit,pool_name=capacity(s,t,f.control,p.worker)
        require(used<=limit,'Pool attempt capacity: '+pool_name)
        require(sum(x['kind'] in SCIENCE for x,_ in occupants)<=budget['max_concurrent_research_tasks'],'Research attempt capacity')
        for replaced in record['replaced_attempt_ids']:
            former=previous[replaced]
            if not any(a['worker_id']==former for a in active_attempts(t)) and s['workers'][former].get('current_task')==t['id']:
                s['workers'][former]['current_task']=None
        t['generation']=record['generation'];t['attempt']=len(t['attempts_v4'])
        t['owner']={
            'worker_id':p.worker,'run_id':record['run_id'],'token':record['token'],
            'generation':record['generation'],'claimed_at':record['started_at'],
            'heartbeat_at':record['heartbeat_at'],
            'lease_expires_at':iso(now+timedelta(minutes=budget['lease_minutes']))}
        s['workers'][p.worker]['current_task']=t['id']
        response={'task_id':t['id'],'attempt_id':record['id'],
                  'owner':{'worker_id':p.worker,'run_id':c['run_id'],'token':f.lease_token,
                           'generation':record['generation'],'claimed_at':f.now,
                           'heartbeat_at':f.now,'lease_expires_at':iso(now+timedelta(minutes=budget['lease_minutes']))},
                  'fenced_attempts':record['replaced_attempt_ids']}
        method_policy=f.command_ref.get('method_policy_version')
        if method_policy in {1,2}:
            record['method_policy_version']=method_policy
            next(a for a in t['attempts_v4'] if a['id']==record['id'])['method_policy_version']=method_policy
            t['owner']['method_policy_version']=method_policy
            t['method_policy_version']=method_policy
            response['owner']['method_policy_version']=method_policy
    elif typ=='fence_stalled':
        require(attempt_mode(s) and m['mode']=='running' and p.role in {'worker','health'},'Fencing not admitted')
        t=task(s,c.get('task_id'))
        require(v4_task(s,t) and t['status']=='running','No v4 running task to fence')
        fid=data.get('attempt_id')
        former=next((a for a in active_attempts(t) if a['id']==fid),None)
        require(former is not None,'Attempt is not active')
        result=checked_attempt(fence_attempt,t,attempt_id=fid,now=f.now)
        w=former['worker_id']
        if t.get('owner',{}).get('worker_id')==w:
            remaining=active_attempts(t)
            t['owner']=None if not remaining else {
                'worker_id':remaining[-1]['worker_id'],'run_id':remaining[-1]['run_id'],
                'token':remaining[-1]['token'],'generation':remaining[-1]['generation'],
                'claimed_at':remaining[-1]['started_at'],
                'heartbeat_at':remaining[-1]['heartbeat_at'],
                'lease_expires_at':iso(now+timedelta(minutes=f.control['budgets']['lease_minutes']))}
        if not any(a['worker_id']==w for a in active_attempts(t)) and s['workers'][w].get('current_task')==t['id']:
            s['workers'][w]['current_task']=None
        if t.get('decomposition_requested'):
            emit('DecompositionNeeded',task_id=t['id'],attempts=len(t['attempts_v4']),
                 reason='Repeated nonterminal attempts require bounded operational assessment')
        response={'fenced_attempt_id':fid,'task_status':t['status'],'diagnostic':attempt_diagnose(t)}
    elif typ=='heartbeat':
        t=owned(s,c,p,f)
        require(m['mode']=='running' or t['kind'] in {'ideate','reconcile'},'No science heartbeat in hold')
        if v4_task(s,t):
            record=attempt_identity(t,c,p)
            result=checked_attempt(beat_attempt,t,attempt_id=record['id'],token=record['token'],now=f.now)
            response={'attempt_id':record['id'],'heartbeat_at':result['heartbeat_at'],
                      'progress_at':result['progress_at']}
        else:
            t['owner']['heartbeat_at']=f.now
            t['owner']['lease_expires_at']=iso(now+timedelta(minutes=f.control['budgets']['lease_minutes']))
            response={'owner':deepcopy(t['owner'])}
    elif typ=='checkpoint':
        require(attempt_mode(s) and m['mode']=='running','Checkpoints require active v4')
        t=owned(s,c,p,f)
        require(v4_task(s,t) and f.checkpoint and f.checkpoint.get('ref')==data.get('artifact'),
                'Trusted checkpoint readback required')
        record=attempt_identity(t,c,p)
        require(f.checkpoint['attempt_id']==record['id'],'Checkpoint belongs to another attempt')
        out=checked_attempt(record_checkpoint,t,attempt_id=record['id'],token=record['token'],
                            now=f.now,artifact={**f.checkpoint,'host_verified':True})
        response={'attempt_id':record['id'],'stage':len(out['checkpoints']),
                  'progress_at':out['progress_at']}
    elif typ=='adopt_checkpoint':
        require(attempt_mode(s) and m['mode']=='running','Checkpoint adoption requires active v4')
        t=owned(s,c,p,f)
        require(v4_task(s,t) and f.checkpoint and f.checkpoint.get('ref')==data.get('artifact'),
                'Trusted source checkpoint required')
        record=attempt_identity(t,c,p)
        source_id=data.get('source_attempt_id')
        require(source_id==f.checkpoint.get('attempt_id'),'Source checkpoint identity mismatch')
        out=checked_attempt(reuse_checkpoint,t,attempt_id=record['id'],
                           token=record['token'],source_attempt_id=source_id,
                           artifact={**f.checkpoint,'host_verified':True})
        response={'attempt_id':record['id'],'adopted':len(out['adopted_checkpoints']),
                  'contributors':sorted(set().union(*(set(z['contributors']) for z in out['adopted_checkpoints'])))}
    elif typ=='interrupt':
        require(attempt_mode(s) and m['mode']=='running','Execution interruption not admitted')
        t=owned(s,c,p,f)
        require(v4_task(s,t),'Unsupported interruption kind')
        record=attempt_identity(t,c,p)
        out=checked_attempt(interrupt_attempt,t,attempt_id=record['id'],token=record['token'],
                            now=f.now,evidence_ref=data.get('evidence_ref'))
        t.setdefault('attempt_history',[]).append(deepcopy(out))
        if s['workers'][p.worker].get('current_task')==t['id']:
            s['workers'][p.worker]['current_task']=None
        if t.get('decomposition_requested'):
            emit('DecompositionNeeded',task_id=t['id'],attempts=len(t['attempts_v4']),
                 reason='Repeated nonterminal attempts require bounded operational assessment')
        response={'status':t['status'],'attempt_id':out['id'],'diagnostic':attempt_diagnose(t)}
    elif typ=='late_evidence':
        require(attempt_mode(s) and m['mode']=='running' and p.role=='worker','Late evidence requires active worker mode')
        t=task(s,c.get('task_id'))
        require(v4_task(s,t) and f.artifact and f.artifact.get('ref')==data.get('artifact'),
                'Trusted readback required')
        aid=c.get('attempt_id')
        record=checked_attempt(locate_attempt,t,aid,c.get('lease_token'),require_running=False)
        require(record['worker_id']==p.worker and record['generation']==c.get('generation'),
                'Lost evidence attempt identity')
        require(f.artifact.get('attempt_id')==aid,'Evidence belongs to another attempt')
        evidence=checked_attempt(record_late_evidence,t,attempt_id=aid,token=record['token'],
                   now=f.now,artifact={**f.artifact['ref'],'attempt_id':aid,
                      'task_id':t['id'],'host_verified':True,
                      'evidence_class':f.artifact.get('evidence_class'),
                      'scientific_verdict':f.artifact.get('scientific_verdict'),
                      'narrative_verdict':f.artifact.get('narrative_verdict')})
        emit('ReviewLateEvidence',task_id=t['id'],attempt_id=aid,artifact=deepcopy(f.artifact['ref']),
             scientific_verdict=f.artifact.get('scientific_verdict'),evidence_class=f.artifact.get('evidence_class'),
             canonical_winner=t.get('winning_attempt_id'))
        response={'recorded':True,'canonical':False,'artifact':evidence}
    elif typ in {'fence_partial_planner','wait_for_evidence'}:
        from handoffs import fence_partial_planner
        if p.role == 'front_desk':
            human()
        response=fence_partial_planner(s,c,p,f,wait_for_evidence=(typ=='wait_for_evidence'))
    elif typ=='resume_evidence_wait':
        from evidence_wait import resume
        if p.role == 'front_desk':
            human()
        response=resume(s,c,p,f)
    elif typ=='fence_empty_planner':
        from handoffs import fence_empty_planner
        if p.role == "front_desk":
            human()
        response=fence_empty_planner(s,c,p,f)
    elif typ=='fence_empty_ideation':
        from handoffs import fence_empty_ideation
        response=fence_empty_ideation(s,c,p,f)
    elif typ=='fence_partial_ideation':
        from ideation_partial import fence
        if p.role=='front_desk':
            human()
        response=fence(s,c,p,f)
    elif typ=='recover_terminal_synthesis':
        from terminal_synthesis import recover
        if p.role=='front_desk':
            human()
        response=recover(s,c,p,f)
    elif typ=='recover_handoff':
        from handoffs import recover_handoff
        response=recover_handoff(s,c,p,f)
    elif typ in {'complete','fail','recover_complete','cultivation_recover'}:
        if typ=='cultivation_recover':
            from cultivation import recoverable
            t=recoverable(s,c,p,f)
        else:
            t=task(s,c.get('task_id')) if typ=='recover_complete' else owned(s,c,p,f)
        require(m['mode']=='running' or (t['kind']=='reconcile' and m['mode']=='awaiting_approval'), 'Mode blocks completion')
        require(t['kind']!='ideate','Use proposal transition for ideation')
        if typ=='recover_complete':
            require(v4_task(s,t) and p.role in {'worker','health'},
                    'Orphan recovery requires a registered v4 worker')
            require(t.get('winning_attempt_id') is None,
                    'A canonical winner already exists')
            require(question(s,t['question_id']).get('status') not in
                    {'fallow','hold','retired','stopped','cancelled','paused'},
                    'Research question no longer admits recovery')
        require(f.artifact and f.artifact.get('ref')==data.get('artifact'), 'Verified immutable artifact required')
        if typ=='complete' and split_planner(t):
            planner_finalization(s,t,data)
            require(f.artifact.get('planner_identity_verified') is True
                    and f.artifact.get('worker_id')==p.worker
                    and f.artifact.get('run_id')==(t.get('owner') or {}).get('run_id'),
                    'Split planner requires verified exact original artifact')
        a=f.artifact; result=dict(a['ref']);result.update(evidence_class=a.get('evidence_class','reported'),
                     scientific_verdict=a.get('scientific_verdict','unreviewed'),no_continuation=a.get('no_continuation',False),review_status='pending' if t['kind'] in SCIENCE else 'not-applicable')
        v4=v4_task(s,t)
        winner=None
        original_worker=p.worker
        if v4:
            if typ=='recover_complete':
                source_id=data.get('source_attempt_id')
                record=next((x for x in t.get('attempts_v4',[])
                             if x['id']==source_id),None)
                require(record is not None,'Unknown original attempt')
                require(a.get('attempt_id')==source_id or
                        (record.get('migrated_from_v3') and a.get('attempt_id') is None),
                        'Recovery artifact belongs to another attempt')
                winner=checked_attempt(recover_attempt,t,attempt_id=source_id,
                       now=f.now,recovered_by=p.worker,
                       artifact={**a['ref'],'task_id':t['id'],
                                 'attempt_id':source_id,'host_verified':True})
                original_worker=record['worker_id']
                result['contributors']=deepcopy(t['authored_by'])
                t['owner']={'worker_id':original_worker,'run_id':record['run_id'],
                    'token':record['token'],'generation':record['generation'],
                    'claimed_at':record['started_at'],'heartbeat_at':record['heartbeat_at'],
                    'lease_expires_at':f.now}
            else:
                record=attempt_identity(t,c,p)
            # Older v3 runs had no attempt_id in RESULT; imported live owners
            # retain compatibility, but newly admitted v4 runs must identify it.
            if typ!='recover_complete':
                require(a.get('attempt_id')==record['id'] or
                        (record.get('migrated_from_v3') and not c.get('attempt_id') and
                         a.get('attempt_id') in {None,record['id']}),
                        'Verified RESULT has wrong or missing attempt_id')
            if typ=='recover_complete':
                pass  # Verified original result was admitted above.
            elif typ=='fail':
                require(a.get('scientific_verdict') in {'not-applicable','unreviewed','incomplete'},
                        'Scientific negative/falsified result must complete, not retry execution')
                out=checked_attempt(interrupt_attempt,t,attempt_id=record['id'],
                        token=record['token'],now=f.now,evidence_ref=a['ref'])
                out['failure_kind']='execution'
                t.setdefault('attempt_history',[]).append(deepcopy(out))
                if s['workers'][p.worker].get('current_task')==t['id']:
                    s['workers'][p.worker]['current_task']=None
                if t.get('decomposition_requested'):
                    emit('DecompositionNeeded',task_id=t['id'],attempts=len(t['attempts_v4']),
                         reason='Repeated nonterminal attempts require bounded operational assessment')
                response={'status':t['status'],'failure_kind':'execution','attempt_id':record['id']}
            elif typ=='complete':
                winner=checked_attempt(win_attempt,t,attempt_id=record['id'],
                    token=record['token'],now=f.now,artifact={**a['ref'],'task_id':t['id'],
                        'attempt_id':record['id'],'host_verified':True})
                result['contributors']=deepcopy(t['authored_by'])
                t['owner']={'worker_id':p.worker,'run_id':record['run_id'],'token':record['token'],
                    'generation':record['generation'],'claimed_at':record['started_at'],
                    'heartbeat_at':record['heartbeat_at'],'lease_expires_at':f.now}
        if not (v4 and typ=='fail'):
            method_policy=(record if v4 else (t.get('owner') or {})).get('method_policy_version')
            if method_policy in {1,2}:
                require(a.get('methods_validated') is True, 'Verified method artifact required')
            if method_policy == 2:
                require(a.get('method_cartography_validated') is True, 'Verified cartography disposition required')
            if a.get('methods_validated'):
                result['methods_validated']=True
                result['method_assessments_verified']=a.get('method_assessments_verified') is True
                if a.get('method_cartography_validated') is True:
                    result['method_cartography_validated']=True
                inherited=set(a.get('method_contributors',[]))
                t['authored_by']=sorted(set(t.get('authored_by',[]))|inherited)
                result['contributors']=sorted(set(result.get('contributors',[]))|inherited)
            if typ=='fail':
                if t['kind']=='maintenance':
                    from cultivation import finish_interrupted_schedule
                    finish_interrupted_schedule(s,t,f)
                done(t,result);t['status']='blocked';t['failure_kind']='execution';response={'status':'blocked'}
            else:
                if t['kind']=='review':
                    require(a.get('target_commit')==t['target_commit'],'Review must bind target artifact')
                    require(a.get('scientific_verdict') in {'correct-with-scope','approve-with-scope','narrow','fail','blocked'},'Invalid review verdict')
                    require(a.get('narrative_verdict') in {'faithful','changed-question','unclear'},'Narrative review required')
                    result.update(target_commit=t['target_commit'],narrative_verdict=a['narrative_verdict'])
                    source=None if t.get('target_methods') else task(s,t['target_task'])
                    if source: source['result']['review_status']=a['scientific_verdict']
                    if not t.get('target_methods') and a.get('decision_leverage') in {'meaningful','none'}:
                        result['decision_leverage']=a['decision_leverage']
                        q=question(s,t['question_id'])
                        q['consecutive_no_leverage']=0 if a['decision_leverage']=='meaningful' else q.get('consecutive_no_leverage',0)+1
                        if q['consecutive_no_leverage']>=f.control['budgets']['pause_after_consecutive_no_leverage_units']:
                            q['status']='paused'
                if t['kind'] in SCIENCE:
                    require(a.get('bundle_validated') is True,'Typed findings bundle required')
                    emit('ProjectFindingBundle',artifact=deepcopy(a['ref']),task_id=t['id'],worker_id=original_worker,
                         contributors=t.get('authored_by',[original_worker]))
                if t['kind']=='maintenance':
                    from cultivation import complete_pass
                    credited=Principal(t['owner']['worker_id'],'maintenance',p.authority_ref)
                    result['cultivation']=complete_pass(s,c,credited,f,t)
                    t['authored_by']=sorted(set(t.get('authored_by',[]))|{credited.worker})
                    if typ=='cultivation_recover':
                        result['recovered_by']=p.worker
                        s['workers'][credited.worker]['current_task']=None
                done(t,result,credit_current_worker=(typ not in {'recover_complete','cultivation_recover'}))
                if v4:
                    # All competing attempts lost their admission privileges; clear
                    # logical worker slots. Physical sessions must observe fencing.
                    for entry in t['attempts_v4']:
                        w=entry['worker_id']
                        if s['workers'][w].get('current_task')==t['id']:
                            s['workers'][w]['current_task']=None
                if t['kind'] in SCIENCE:
                    preserve_design_exclusions(t,f)
                    add({'id':t['id']+'-R-'+result['commit'][:8],'kind':'review','question_id':t['question_id'],
                         'status':'ready','priority':20,'depends_on':[t['id']],'dedupe_key':'review:'+result['commit'],
                         'target_task':t['id'],'target_commit':result['commit'],'target_authors':sorted(set(t['authored_by'])|set(t.get('contributor_exclusions',[]))),
                         'resource_keys':['review:'+t['id']],'attempt':0,'generation':0,'owner':None,'authored_by':[]})
                    q=question(s,t['question_id']);q['status']='review_pending'
                    q['research_units_consumed']=q.get('research_units_consumed',0)+1
                elif t['kind']=='review' and not t.get('target_methods'):
                    add({'id':t['id']+'-S','kind':'synthesis','question_id':t['question_id'],
                         'status':'ready','priority':30,'depends_on':[t['id']],'dedupe_key':'synthesis:'+result['commit'],
                         'resource_keys':['publication'],'attempt':0,'generation':0,'owner':None,'authored_by':[],
                         'task':'Read this exact reviewed result, preserve qualifications, decide distinct within-scope follow-up or stop.'})
                    emit('ProjectReview',artifact=deepcopy(a['ref']),target_ref=deepcopy(source['result']),worker_id=original_worker)
                response={'status':'completed','artifact':result,'recovered':typ in {'recover_complete','cultivation_recover'}}
    elif typ=='enqueue':
        parent=owned(s,c,p,f)
        require(m['mode']=='running' and parent['kind'] in {'synthesis','plan'},'Only running planner may enqueue')
        planner_finalization(s,parent,data,handoff=True)
        require(type(data.get('finalize',False)) is bool,'finalize must be boolean')
        items=data.get('tasks')
        enqueue_descendants(parent,items)
        if data.get('finalize') is True:
            response=finalize_descendants(parent,items)
    elif typ=='decision':
        parent=owned(s,c,p,f)
        require(m['mode']=='running' and parent['kind'] in {'synthesis','plan'},'Owned planner required')
        planner_finalization(s,parent,data,handoff=True)
        require(type(data.get('finalize',False)) is bool,'finalize must be boolean')
        require(f.artifact and f.artifact.get('ref')==data.get('artifact'),'Read-back decision artifact required')
        action=data.get('action');q=question(s,parent['question_id'])
        require(action in {'pause','stop','renew'},'Unknown question decision')
        # Opt in explicitly: historical renew decisions and their replay keep
        # their original effects, including legacy two-step handoff recovery.
        renewal_handoff='renewal_handoff' in data
        if renewal_handoff:
            require(data['renewal_handoff']==ATOMIC_RENEWAL_HANDOFF,'Unknown renewal handoff policy')
            require(action=='renew' and data.get('finalize') is True,'Renewal handoff requires renew and atomic finalization')
            admitted_question(s,q['id'],f)
            require(f.artifact.get('no_continuation') is not True,'Renewal must retain a continuation')
        if action=='renew':
            require(q.get('consecutive_no_leverage',0)<f.control['budgets']['pause_after_consecutive_no_leverage_units'],'Cannot renew stalled method')
            reviews=[x for x in s['tasks'] if x.get('question_id')==q['id'] and x['kind']=='review' and x['status']=='completed' and x.get('result',{}).get('decision_leverage')=='meaningful']
            require(reviews,'Renewal needs independent reviewed meaningful progress')
            latest=max(reviews,key=lambda x:x.get('completed_at',''))
            require(data.get('review_task_id')==latest['id'] and q.get('renewed_from_review')!=latest['id'],'Review already spent or not latest')
            require(not any(x['status']=='running' and x['id']!=parent['id'] and x.get('question_id')==q['id'] for x in s['tasks']),'Do not renew over active work')
            q['round']=q.get('round',1)+1;q['renewed_from_review']=latest['id'];q['status']='ready'
        else:
            require(not any(x['status']=='running' and x['id']!=parent['id'] and x.get('question_id')==q['id'] for x in s['tasks']),'Do not cancel live work indirectly')
            q['status']='paused' if action=='pause' else 'stopped'
            for child in s['tasks']:
                if child.get('question_id')==q['id'] and child['id']!=parent['id'] and child['status'] in {'ready','blocked'} and child['kind'] in SCIENCE|{'plan','synthesis'}:
                    child['status']='cancelled';child['cancelled_by_decision']=deepcopy(f.artifact['ref'])
        q.setdefault('decisions',[]).append({'action':action,'artifact':deepcopy(f.artifact['ref']),'at':f.now})
        if renewal_handoff:
            items=data.get('tasks')
            enqueue_descendants(parent,items,renewal_review=latest)
            response=finalize_descendants(parent,items)
            response.update(renewal_handoff=ATOMIC_RENEWAL_HANDOFF,round=q['round'])
        elif data.get('finalize') is True:
            from handoffs import finish_handoff
            response=finish_handoff(s,parent,c,p,f)
    elif typ=='reconcile_external_effect':
        from external_effects import reconcile
        human()
        response=reconcile(s,c,p,f)
    elif typ=='effect_receipt':
        effect=next((x for x in m['outbox'] if x['id']==data.get('effect_id')),None)
        require(effect and p.role in {'worker','health','front_desk'},'Known effect required')
        require(data.get('status') in {'requested','queued','reported-success','failed'},'Effect status is an observation, not scientific evidence')
        require(isinstance(data.get('receipt_ref'),str) and data['receipt_ref'],'External tool receipt locator required')
        observation={'worker':p.worker,'status':data['status'],'receipt_ref':data['receipt_ref'],'at':f.now,'trust':'reported by chat adapter; not verified by GitHub host'}
        effect.setdefault('observations',[]).append(observation)
        # An adapter observation is not a host-verified delivery receipt.
        # Do not silently erase the pending intent or set resolution_ref.
        from outbox_reconcile import TERMINAL
        if effect.get('status') not in TERMINAL:
            if data['status']=='reported-success':
                effect['status']='reported'
            elif data['status']=='failed':
                effect['status']='failed'
        if effect['kind']=='SuspendRegisteredWorkers' and data['status']=='reported-success':
            workers=data.get('worker_ids',[])
            require(set(workers)<=set(effect['payload']['worker_ids']),'Cannot alter unrelated schedules')
            gate=s.get('approval_gate') or {}
            # Only the suspension intent emitted by the live proposal can
            # populate that proposal's suspension list; historical effects
            # must not affect a newer approval gate.
            event=next((j for j in m['journal'] if j['id']==effect['id'].rsplit(':',1)[0]),None)
            current=(event or {}).get('verified_inputs',{}).get('proposal') or {}
            if (effect.get('status') not in TERMINAL and m['mode']=='awaiting_approval'
                and (current.get('ref') or {}).get('commit')==gate.get('proposal_commit')):
                gate['suspended_worker_ids']=sorted(set(gate.get('suspended_worker_ids',[]))|set(workers))
        # Effects are not automatically replayed. Actual scheduling/notification remains a chat adapter action.
    elif typ=='intake':
        require(m['mode']=='running' and p.role=='worker','Intake requires running worker')
        require(not any(t['status']=='running' and 'publication' in resources(t) for t in s['tasks']),'Publisher busy')
        qid=data.get('question_id');seeds=[x for x in f.intake if x['id']==qid and x.get('intent')=='research']
        require(len(seeds)==1 and qid not in s.get('processed_intake_ids',[]),'No new authorized research intake')
        seed=seeds[0]
        require(sum(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused'} for q in s['questions'])<f.control['budgets']['max_active_questions'],'Active question capacity')
        s['questions'].append({'id':qid,'status':'ready','domain':seed.get('domain','research'),'round':1,'research_units_consumed':0})
        s.setdefault('processed_intake_ids',[]).append(qid)
        add({'id':'plan:'+qid+':'+c['id'],'kind':'plan','question_id':qid,'status':'ready','priority':30,
             'depends_on':[],'dedupe_key':'intake:'+qid,'resource_keys':['publication'],'owner':None,
             'attempt':0,'generation':0,'authored_by':[],'task':seed['original_words'],
             'success':'Freeze one bounded source-grounded task for this actual user request, not a substituted question.',
             'stop':'Missing permission, ambiguous goal or no discriminating test: report rather than invent.'})
    elif typ=='resume_ideation':
        t=task(s,c.get('task_id'))
        parallel=t.get('proposal_preparation')==PARALLEL_PROPOSALS
        require(p.role=='worker' and
                (m['mode']=='running' if parallel else m['mode']=='ideating'),
                'Only an admitted worker can resume ideation')
        gate=s.get('approval_gate') or {}
        require(t['kind']=='ideate' and t['status']=='ready'
                and gate.get('status')==('preparing_proposal' if parallel else 'ideating')
                and gate.get('task_id')==t['id']
                and (not parallel or gate.get('scope')=='new-research'),
                'The original exhaustion task must remain the sole ideation gate')
        require(t.get('attempt_history') and
                t['attempt_history'][-1].get('disposition') in
                {'empty-ideation-fenced','partial-ideation-fenced'},
                'Missing verified silent-attempt fencing')
        require(t.get('attempt',0)<=f.control['budgets']['max_execution_retries'],
                'Retry budget exhausted; break down the ideation pass')
        exhaustible(s,f,exclude=t['id'],parallel=parallel)
        require(f.lease_token and c.get('run_id'),'Host token and new run required')
        if t.get('partial_ideation_recoveries'):
            require(isinstance(c['run_id'],str) and ID.fullmatch(c['run_id'])
                    and c['run_id'] not in {a.get('run_id') for a in t['attempt_history']},
                    'Recovered proposal drafts require a fresh run namespace')
        require(not any(a.get('worker_id')==p.worker for _,a in live_owners(s))
                and not any(x['status']=='running' and
                            (resources(t)&resources(x) if parallel else True)
                            for x in s['tasks']),
                'Another task or worker still owns the publication lane')
        if parallel:
            used,limit,pool_name=capacity(s,t,f.control,p.worker)
            require(used<limit,'Pool capacity: '+pool_name)
        t['attempt']=t.get('attempt',0)+1
        t['generation']=t.get('generation',0)+1
        t['owner']={'worker_id':p.worker,'run_id':c['run_id'],'token':f.lease_token,
                    'generation':t['generation'],'claimed_at':f.now,'heartbeat_at':f.now,
                    'lease_expires_at':iso(now+timedelta(minutes=180))}
        t['status']='running'
        s['workers'][p.worker]['current_task']=t['id']
        response={'task_id':t['id'],'owner':deepcopy(t['owner']),
                  'previous_attempts':len(t['attempt_history']),
                  'same_exhaustion_epoch':True}
        if t.get('ideation_context') is not None:
            response['ideation_context']=deepcopy(t['ideation_context'])
        if t.get('partial_ideation_recoveries'):
            response['partial_ideation_recoveries']=deepcopy(t['partial_ideation_recoveries'])
            response['source_contributors']=deepcopy(t.get('authored_by',[]))
    elif typ=='ideate':
        require(m['mode']=='running' and p.role=='worker','Wrong mode/actor')
        parallel=f.control.get('on_exhaustion',{}).get('proposal_preparation')==PARALLEL_PROPOSALS
        require(not any(parallel_proposal_gate(s,status)
                        for status in ('preparing_proposal','awaiting_selection')),
                'A proposal slate already exists; wait for its completion or user selection')
        exhaustible(s,f,parallel=parallel);require(f.lease_token,'Host lease token required')
        if f.control.get('on_exhaustion',{}).get('standing_questions_path') is not None:
            from standing_questions import validate_context
            validate_context(f.ideation_context)
        tid='ideate:'+c['id']
        if parallel:
            candidate={'kind':'ideate','resource_keys':['ideation'],
                       'proposal_preparation':PARALLEL_PROPOSALS}
            used,limit,pool_name=capacity(s,candidate,f.control,p.worker)
            require(used<limit,'Pool capacity: '+pool_name)
            require(not any(a.get('worker_id')==p.worker for _,a in live_owners(s)),
                    'Worker busy')
            require(not any(x['status']=='running' and resources(candidate)&resources(x)
                            for x in s['tasks']), 'Resource already leased')
        add({'id':tid,'kind':'ideate','question_id':None,'status':'running','dedupe_key':tid,
             'resource_keys':['ideation'] if parallel else ['publication','ideation'],
             'attempt':1,'generation':1,'authored_by':[],
             'owner':{'worker_id':p.worker,'run_id':c.get('run_id',c['id']),'token':f.lease_token,
                      'generation':1,'claimed_at':f.now,'heartbeat_at':f.now,
                      'lease_expires_at':iso(now+timedelta(minutes=180))}})
        s['workers'][p.worker]['current_task']=tid
        if parallel:
            task(s,tid)['proposal_preparation']=PARALLEL_PROPOSALS
            task(s,tid)['background_obligations']=proposal_obligations(s,exclude=tid)
            s['approval_gate']={'status':'preparing_proposal','scope':'new-research','task_id':tid}
        else:
            m['mode']='ideating'
            s['approval_gate']={'status':'ideating','task_id':tid}
        response={'task_id':tid,'owner':deepcopy(task(s,tid)['owner'])}
        if parallel:
            response.update(proposal_preparation=PARALLEL_PROPOSALS,
                            background_obligations=deepcopy(task(s,tid)['background_obligations']))
        if f.ideation_context is not None:
            task(s,tid)['ideation_context']=deepcopy(f.ideation_context)
            response['ideation_context']=deepcopy(f.ideation_context)
    elif typ in {'propose','recover_proposal'}:
        recovery=None
        if typ=='recover_proposal':
            human()
            from proposal_recovery import recover_source
            t,recovery=recover_source(s,c,p,f)
        else:
            t=owned(s,c,p,f)
        parallel=t.get('proposal_preparation')==PARALLEL_PROPOSALS
        require(m['mode']=='running' if parallel else m['mode']=='ideating','Not ideating')
        require(t['kind']=='ideate','Not ideator')
        if parallel:
            require(parallel_proposal_gate(s,'preparing_proposal')
                    and s['approval_gate'].get('task_id')==t['id'],
                    'The original proposal preparation gate must remain active')
        exhaustible(s,f,exclude=t['id'],parallel=parallel)
        require(f.proposal and f.proposal.get('ref')==data.get('artifact'),'Proposal readback required')
        ids=f.proposal.get('option_ids',[])
        require(0<len(ids)<=4 and len(set(ids))==len(ids),'One to four distinct options')
        if t.get('ideation_context') is not None:
            require(f.proposal.get('standing_context_hash')==digest(t['ideation_context']),
                    'Verified standing-question synthesis required')
        if recovery:
            original_worker=t['owner']['worker_id']
            t['authored_by']=sorted(set(t.get('authored_by',[]))|{original_worker})
            s['workers'][original_worker]['current_task']=None
        done(t,dict(f.proposal['ref']),credit_current_worker=not recovery)
        if recovery:
            t['attempt_history'][-1]['disposition']='proposal-recovered'
            t['proposal_recovery']=deepcopy(recovery)
            response={'task_id':t['id'],'recovered':True,'recovery':deepcopy(recovery)}
        if not parallel:
            m['mode']='awaiting_approval';s['status']='awaiting_approval'
        s['approval_gate']={'status':'awaiting_selection' if parallel else 'awaiting_approval',
                            'proposal_commit':f.proposal['ref']['commit'],
                            'proposed_ids':ids,'approved_ids':[],'requested_at':f.now,
                            'notification':{'status':'pending'},'suspended_worker_ids':[],
                            'options':deepcopy(f.proposal.get('options',[]))}
        if parallel:
            s['approval_gate'].update(scope='new-research',proposal_preparation=PARALLEL_PROPOSALS,
                                     background_obligations=proposal_obligations(s))
        if t.get('ideation_context') is not None:
            s['approval_gate']['standing_questions_ref']=deepcopy(f.proposal['standing_questions_ref'])
            s['approval_gate']['standing_synthesis']=deepcopy(f.proposal['standing_synthesis'])
        emit('NotifyProposal',proposal=deepcopy(f.proposal['ref']),option_ids=ids)
        if not parallel:
            emit('SuspendRegisteredWorkers',worker_ids=list(f.control['workers']))
    elif typ=='arm_followon':
        human()
        require(m['mode']=='running','Conditional follow-on must not bypass a lab pause or approval gate')
        g=s.get('approval_gate') or {}
        commit=data.get('proposal_commit');selected=data.get('option_id')
        bounded=data.get('followon_policy')==BOUNDED_FOLLOWON
        require(commit==g.get('proposal_commit') and commit==f.user_decision.get('proposal_commit'),
                'Conditional approval must bind the original immutable proposal slate')
        require(selected and selected in g.get('proposed_ids',[]) and selected not in g.get('approved_ids',[]),
                'Option not an outstanding proposal')
        option=next((o for o in g.get('options',[]) if o.get('id')==selected),None)
        if bounded:
            pinned_standing_slate(s,g)
            require(g.get('status')=='approved' and f.user_decision.get('option_ids')==[selected]
                    and f.user_decision.get('after_question_id')==data.get('after_question_id')
                    and f.user_decision.get('followon_policy')==BOUNDED_FOLLOWON,
                    'Bounded conditional approval must bind the exact prerequisite and policy')
            reason=data.get('selection_reason')
            require(isinstance(reason,str) and 20<=len(reason.strip())<=2000,
                    'A substantive bounded follow-on selection reason is required')
            require(option and all(isinstance(option.get(k),str) and option[k].strip()
                    for k in ('question_id','question','first_test','stop')),
                    'Frozen bounded follow-on scope required')
            prior_options=[o for o in g.get('options',[]) if o.get('id') in g.get('approved_ids',[])
                           and o.get('question_id')==data.get('after_question_id')]
            require(len(prior_options)==1 and any(a.get('proposal_commit')==commit
                    and prior_options[0]['id'] in a.get('option_ids',[])
                    and data['after_question_id'] in a.get('question_ids',[])
                    for a in m.get('authorizations',[])),
                    'Prerequisite must be an authorized option from the same frozen slate')
        else:
            require(data.get('followon_policy') is None,
                    'Unsupported conditional follow-on policy')
            require(f.user_decision.get('option_ids')==[selected] and data.get('after_question_id')=='gluing-adequacy',
                    'Approval cannot expand to unrelated options or a different prerequisite')
            require(option and option.get('question_id')=='residual-memory-closure' and selected=='IG26-B',
                    'Approval is only for the frozen IG26-B proposal')
        prerequisite=question(s,data['after_question_id'])
        require(prerequisite['id'] in {q for a in m.get('authorizations',[]) for q in a.get('question_ids',[])},
                'Prerequisite question must already have genuine user authorization')
        require(not any(x.get('id')==selected and x.get('status') in {'armed','activated'}
                        and (not bounded or x.get('proposal_commit')==commit)
                        for x in m.get('deferred_followons',[])),
                'Conditional approval already recorded')
        require(not any(q['id']==option['question_id'] for q in s['questions']),
                'Follow-on already activated')
        new={'id':selected,'option':deepcopy(option),'proposal_commit':commit,
             'after_question_id':data['after_question_id'],'status':'armed','decision_ref':f.user_decision['decision_ref'],
             'require_reviewed_terminal_synthesis':True,'requested_at':f.now,
             'intent':'Start after all work on A is terminal, including negative findings; first synthesize A evidence before B experiment.'}
        if bounded:
            policy=f.control.get('proposal_selection',{})
            delegated=(policy.get('enabled') is True and policy.get('version')==1
                       and policy.get('decision_ref')==f.user_decision['decision_ref'])
            new.update(followon_policy=BOUNDED_FOLLOWON,selected_by=p.worker,
                selection_reason=reason.strip(),
                authority_kind='standing-delegation' if delegated else 'explicit-frontdesk-authorization',
                standing_questions_ref=deepcopy(g['standing_questions_ref']),
                intent='After reviewed terminal prerequisite work, compile its exact evidence handoff and plan only the frozen follow-on first test.')
            g.setdefault('deferred_ids',[]).append(selected)
        m.setdefault('deferred_followons',[]).append(new)
        response={'status':'armed','option_id':selected,'after_question_id':data['after_question_id'],
                  'prerequisite_complete':completed_followon_prerequisites(s,new) is not None}
    elif typ=='activate_followon':
        require(m['mode']=='running' and p.role=='worker','Worker cannot activate during pause/approval hold')
        candidates=[x for x in m.get('deferred_followons',[]) if x.get('id')==data.get('option_id') and x.get('status')=='armed'
                    and (x.get('followon_policy')!=BOUNDED_FOLLOWON
                         or data.get('proposal_commit')==x.get('proposal_commit'))
                    and (data.get('proposal_commit') is None or data['proposal_commit']==x.get('proposal_commit'))]
        item=candidates[0] if len(candidates)==1 else None
        require(item,'No armed conditional user authorization')
        bounded=item.get('followon_policy')==BOUNDED_FOLLOWON
        if bounded:
            require(m.get('health')!='needs_attention','Unresolved operational uncertainty')
        handoff=completed_followon_prerequisites(s,item)
        require(handoff is not None,'Prerequisite research is not terminal and independently reviewed')
        require(not any(x['id']==item['option']['question_id'] for x in s['questions']),'Follow-on already active')
        require(sum(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused','completed','complete'} for q in s['questions']) < f.control['budgets']['max_active_questions'],
                'Active question capacity')
        opt=item['option'];qid=opt['question_id']
        s['questions'].append({'id':qid,'status':'ready','domain':opt.get('domain','research'),
             'round':1,'research_units_consumed':0,'origin':'conditional-user-approval',
             'approved_option_id':item['id'],'after_question_id':item['after_question_id']})
        m.setdefault('authorizations',[]).append({'proposal_commit':item['proposal_commit'],'option_ids':[item['id']],
             'question_ids':[qid],'decision_ref':item['decision_ref'],'kind':'conditional-followon',
             'after_question_id':item['after_question_id'],'terminal_synthesis_commit':handoff['terminal_synthesis_commit']})
        tid='plan:'+qid+':'+item['id']
        add({'id':tid,'kind':'plan','question_id':qid,'status':'ready','priority':30,
             'depends_on':[],'dedupe_key':'conditional:'+item['proposal_commit']+':'+item['id'],
             'resource_keys':['publication'],'owner':None,'attempt':0,'generation':0,'authored_by':[],
             'origin':'user-approved-conditional-followon','proposal_commit':item['proposal_commit'],
             'parent_question_id':item['after_question_id'],'approved_option_id':item['id'],
             'prerequisite_handoff':handoff,
             'task':'FIRST compile a source-pinned A→B handoff using all applicable reviewed A findings, limitations and negative results. Preserve the frozen B question: '+opt['question']+' Then adapt the first bounded B packet where genuine A evidence warrants it; do not silently swap B into another domain. Review causal-state/Mori-Zwanzig prior art and freeze the experiment before enqueuing.',
             'success':'Document which A findings change B, which do not, and a bounded discriminating B experiment with measurable prediction error and fixed compression budget. Original proposal first test: '+opt['first_test'],
             'stop':opt['stop']})
        if bounded:
            lineage={'standing_question_ids':deepcopy(opt['standing_question_ids']),
                     'standing_questions_ref':deepcopy(item['standing_questions_ref']),
                     'followon_policy':BOUNDED_FOLLOWON,'selected_by':item['selected_by'],
                     'selection_reason':item['selection_reason'],'authority_kind':item['authority_kind']}
            s['questions'][-1].update(deepcopy(lineage),origin='bounded-proposal-followon')
            s['tasks'][-1].update(deepcopy(lineage),origin='bounded-proposal-followon',
                task=opt['question'],success=opt['first_test'],stop=opt['stop'],
                frozen_option=deepcopy(opt),
                planning_instructions='FIRST read the exact prerequisite_handoff source artifacts, including negative findings and all independent reviews. Explain what transfers and what does not, then freeze only this option\'s bounded first test. Missing source access or no added insight is a valid stop, not permission to invent an experiment.')
            for key in ('expected_insight','difference_from_prior_work','graph_contribution'):
                s['tasks'][-1][key]=opt[key]
            m['authorizations'][-1].update(kind='bounded-conditional-followon',
                followon_policy=BOUNDED_FOLLOWON,selected_by=item['selected_by'],
                selection_reason=item['selection_reason'],authority_kind=item['authority_kind'])
            gate=s.get('approval_gate') or {}
            if gate.get('proposal_commit')==item['proposal_commit']:
                gate['approved_ids']=list(dict.fromkeys(gate.get('approved_ids',[])+[item['id']]))
        item.update(status='activated',activated_at=f.now,terminal_synthesis_commit=handoff['terminal_synthesis_commit'],task_id=tid)
        response={'status':'activated','question_id':qid,'task_id':tid,'terminal_synthesis_commit':handoff['terminal_synthesis_commit']}
    elif typ in {'approve','select_proposal'}:
        g=s.get('approval_gate') or {}
        delegated=typ=='select_proposal'
        if delegated:
            policy=f.control.get('proposal_selection') or {}
            require(isinstance(policy,dict),'Standing proposal selection policy must be an object')
            workers=policy.get('authorized_workers')
            require(type(policy.get('version')) is int and policy['version']==1
                    and policy.get('enabled') is True and isinstance(policy.get('decision_ref'),str)
                    and policy['decision_ref'].strip() and isinstance(workers,list)
                    and all(isinstance(w,str) for w in workers)
                    and set(workers)<= {'W1','W2','W3'} and p.role=='worker'
                    and p.worker in workers and p.worker in {'W1','W2','W3'},
                    'Enabled standing delegation for this resident worker is required')
            require(m['mode']=='running' and parallel_proposal_gate(s,'awaiting_selection'),
                    'Delegated selection requires the live new-research selection gate')
            pinned_standing_slate(s,g)
            from standing_questions import validate_context
            validate_context(f.ideation_context)
            require(set(data)<= {'proposal_commit','option_ids','selection_reason'}
                    and isinstance(data.get('option_ids'),list) and len(data['option_ids'])==1
                    and isinstance(data['option_ids'][0],str), 'Select exactly one frozen proposal option')
            reason=data.get('selection_reason')
            require(isinstance(reason,str) and 20<=len(reason.strip())<=2000,
                    'A substantive proposal selection reason is required')
            source=f.command_ref
            require(source.get('branch')=='research/commands-'+p.worker.lower()
                    and isinstance(source.get('commit'),str) and SHA.fullmatch(source['commit'])
                    and source.get('path','').startswith('lab/factory/commands/')
                    and source['path'].endswith('/'+c['id']+'.json'),
                    'Selection must come from the registered immutable worker lane')
            exhaustible(s,f,parallel=True)
            d={'decision_ref':policy['decision_ref'],'proposal_commit':data.get('proposal_commit'),
               'option_ids':deepcopy(data['option_ids']),'kind':'delegated-proposal-selection',
               'delegation_version':1,'selected_by':p.worker,'selection_reason':reason.strip(),
               'selection_command_id':c['id'],'selection_ref':deepcopy(source),
               'selection_registry_ref':deepcopy(f.ideation_context['registry_ref'])}
        else:
            human();d=f.user_decision
        require((m['mode']=='awaiting_approval' or
                 (m['mode']=='running' and parallel_proposal_gate(s,'awaiting_selection')))
                and d.get('proposal_commit')==g.get('proposal_commit'),
                'Exact live proposal approval required')
        selected=d.get('option_ids',[])
        require(selected and len(set(selected))==len(selected) and set(selected)<=set(g['proposed_ids']),'Invalid selected options')
        require(data.get('option_ids')==selected and data.get('proposal_commit')==d['proposal_commit'],'Payload exceeds actual authorization')
        approved=[o for o in g.get('options',[]) if o.get('id') in selected]
        require(len(approved)==len(selected),'Missing frozen proposal scope')
        if delegated:
            open_ids={q['id'] for q in f.ideation_context['questions']}
            require(all(o.get('standing_question_ids') and set(o['standing_question_ids'])<=open_ids
                        and all(isinstance(o.get(k),str) and o[k].strip()
                                for k in ('question','first_test','stop')) for o in approved),
                    'Selected frozen option must still serve open standing questions')
        qids=[]
        for option in approved:
            qid=option.get('question_id');require(isinstance(qid,str) and ID.fullmatch(qid),'Invalid approved question ID')
            require(not any(q['id']==qid for q in s['questions']),'Approved question already exists')
            qids.append(qid);s['questions'].append({'id':qid,'status':'ready','domain':option.get('domain','research'),'round':1,'research_units_consumed':0})
            add({'id':'plan:'+qid+':'+c['id'],'kind':'plan','question_id':qid,'status':'ready','priority':30,
                 'depends_on':[],'dedupe_key':'approved:'+g['proposal_commit']+':'+option['id'],
                 'resource_keys':['publication'],'owner':None,'attempt':0,'generation':0,'authored_by':[],
                 'task':option['question'],'success':option['first_test'],'stop':option['stop'],
                 'origin':'user-approved-proposal','proposal_commit':g['proposal_commit']})
            if delegated:
                s['questions'][-1].update(origin='delegated-proposal-selection',approved_option_id=option['id'])
                s['tasks'][-1].update(origin='delegated-proposal-selection',approved_option_id=option['id'],
                    frozen_option=deepcopy(option),selected_by=p.worker,selection_reason=d['selection_reason'])
            if g.get('standing_questions_ref'):
                lineage={'standing_question_ids':deepcopy(option['standing_question_ids']),
                         'standing_questions_ref':deepcopy(g['standing_questions_ref'])}
                s['questions'][-1].update(deepcopy(lineage))
                s['tasks'][-1].update(lineage)
                for key in ('expected_insight','difference_from_prior_work','graph_contribution'):
                    s['tasks'][-1][key]=option[key]
        excluded={'fallow','hold','retired','stopped','cancelled','paused'}
        if delegated: excluded|={'completed','complete'}
        require(sum(q.get('status') not in excluded for q in s['questions'])<=f.control['budgets']['max_active_questions'],'Active question capacity')
        m['authorizations'].append({**deepcopy(d),'question_ids':qids});m['mode']='running';g['status']='approved';g['approved_ids']=selected;s['status']='ready'
        # Approvals authorize scope; a planning packet is separately frozen from those exact options.
        emit('ActivateApprovedOptions',decision=deepcopy(d))
        emit('ResumeGateSuspendedWorkers',worker_ids=g.get('suspended_worker_ids',[]))
        if delegated:
            g['selection']={k:deepcopy(d[k]) for k in ('kind','selected_by','selection_reason','decision_ref','selection_command_id','selection_ref','selection_registry_ref')}
            response={'status':'selected','proposal_commit':g['proposal_commit'],'option_ids':selected,
                      'question_ids':qids,'selected_by':p.worker,'decision_ref':d['decision_ref'],
                      'selection_reason':d['selection_reason']}
            emit('NotifyDelegatedSelection',proposal_commit=g['proposal_commit'],option_ids=selected,
                 selected_by=p.worker,selection_reason=d['selection_reason'],decision_ref=d['decision_ref'])
    elif typ=='pause':
        human();require(m['mode']!='paused','Already paused');m['paused_from']=m['mode'];m['mode']='paused'
        emit('SuspendRegisteredWorkers',worker_ids=list(f.control['workers']))
    elif typ=='resume':
        human();require(m['mode']=='paused','Not paused');m['mode']=m['paused_from'];m['paused_from']=None
        if m['mode']=='running':
            if f.control.get('external_effect_policy')=='source-pinned-effects-v1':
                workers=sorted(f.control['workers'])
                emit('ResumeUserPausedWorkers',worker_ids=workers,
                     automation_ids={w:f.control['workers'][w] for w in workers})
            else:emit('ResumeUserPausedWorkers')
    elif typ=='health':
        require(p.role in {'health','front_desk'},'Health authority required')
        require(data.get('status') in {'healthy','degraded','needs_attention'},'Invalid health status')
        m['health']=data['status']  # NEVER clears scientific approval hold
    elif typ=='retry':
        require(p.role in {'health','front_desk'} and f.terminal_run_ref,'Verified terminal scheduler record required')
        t=task(s,c.get('task_id'))
        require(t['status']=='blocked' and t.get('failure_kind')=='execution','Only execution failure retry')
        require(t.get('attempt',0)<=f.control['budgets']['max_execution_retries'],'Retry limit')
        require(m['mode']=='running','Cannot retry science under hold')
        t['generation']+=1;t['owner']=None;t['status']='ready'
    else:
        raise Rejected('Unknown command type')

    from execution_provenance import attach as attach_admission_provenance
    attach_admission_provenance(old,s,c,p,f,response)
    retire_visitors(s,f.now)
    s['revision']+=1;s['last_writer']='gateway:'+p.worker;s['updated_at']=f.now
    receipt={'schema':'lab-command-receipt-v1','id':c['id'],'fingerprint':fp,'status':'accepted',
             'type':typ,'worker_id':p.worker,'revision':s['revision'],'recorded_at':f.now,'response':response}
    if rebase is not None:
        receipt['revision_rebase']=rebase
    m['receipts'][c['id']]=receipt
    context={'control':f.control,'intake':list(f.intake)}
    context_id=digest(context);m.setdefault('contexts',{})[context_id]=deepcopy(context)
    fact_record=asdict(f);fact_record.pop('control');fact_record.pop('intake')
    if fact_record.get('cultivation') is None: fact_record.pop('cultivation',None)
    if fact_record.get('ideation_context') is None: fact_record.pop('ideation_context',None)
    if fact_record.get('visitor_runtime') is None: fact_record.pop('visitor_runtime',None)
    entry={'id':c['id'],'type':typ,'actor':p.worker,'role':p.role,'authority_ref':p.authority_ref,
           'command':deepcopy(c),'context_hash':context_id,'verified_inputs':fact_record,
           'command_ref':f.command_ref,'from':before,'to':m['mode'],'revision':s['revision'],
           'recorded_at':f.now,'payload_hash':digest(c),'previous_hash':m['journal'][-1]['hash'] if m['journal'] else None}
    entry['hash']=digest(entry);m['journal'].append(entry);m['outbox']+=effects
    return s,receipt


def replay(anchor_state, journal, contexts):
    """Rebuild admitted state from an anchored checkpoint and already verified inputs.
    Never performs effects, authentication, evidence verification or new research.
    """
    s=deepcopy(anchor_state)
    for entry in journal:
        check=deepcopy(entry);claimed_hash=check.pop('hash')
        require(digest(check)==claimed_hash,'Event hash mismatch')
        ctx=contexts[entry['context_hash']]
        facts=Facts(**deepcopy(entry['verified_inputs']),control=deepcopy(ctx['control']),intake=tuple(deepcopy(ctx['intake'])))
        s,_=apply(s,entry['command'],Principal(entry['actor'],entry['role'],entry['authority_ref']),facts)
        require(s['_engine']['journal'][-1]['hash']==claimed_hash,'Replay divergence')
    return s


