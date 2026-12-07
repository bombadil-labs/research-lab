"""Deterministic reconciliation of *bookkeeping*, not external delivery.

The trusted host supplies a graph readback receipt. Historical external effects
can become obsolete, but neither obsolete nor empty-request means delivered.
No scheduler/API calls, no scientific promotion, no changes to approval state.
"""
from copy import deepcopy
from machine import require, SHA

PROJECT_KINDS={'ProjectFindingBundle','ProjectReview'}
TERMINAL={'verified','superseded','not-required'}
GRAPH_PATH='lab/factory/knowledge/GRAPH.json'
COORD='research/project-coordination'
EFFECT_POLICY='source-pinned-effects-v1'


def _retired_selection(state, event, payload, later):
    """A closed historical selection can leave the live notification queue.

    This never establishes notification delivery. Require the exact original
    authorization, every selected question closed, no unfinished descendant,
    and a later accepted, separately recorded selection. Keep the newest and
    any still-open selection pending even when its notice is old.
    """
    engine=state['_engine']
    authorizations=engine.get('authorizations',[])
    matched=[a for a in authorizations
             if a.get('kind')=='delegated-proposal-selection'
             and a.get('selection_command_id')==event['id']
             and a.get('decision_ref')==payload.get('decision_ref')
             and a.get('proposal_commit')==payload.get('proposal_commit')
             and a.get('option_ids')==payload.get('option_ids')]
    if len(matched)!=1:
        return None
    qids=matched[0].get('question_ids')
    if not isinstance(qids,list) or not qids or any(not isinstance(q,str) for q in qids):
        return None
    questions={q['id']:q for q in state.get('questions',[])}
    if any(questions.get(q,{}).get('status') not in
           {'completed','complete','stopped','cancelled','retired'} for q in qids):
        return None
    for qid in qids:
        descendants=[t for t in state['tasks'] if t.get('question_id')==qid]
        if not descendants or any(t.get('status') not in {'completed','cancelled','failed'}
                                  for t in descendants):
            return None
    successor=next((j for j in later if j['type']=='select_proposal'
        and engine['receipts'].get(j['id'],{}).get('status')=='accepted'
        and any(a.get('kind')=='delegated-proposal-selection'
                and a.get('selection_command_id')==j['id'] for a in authorizations)),None)
    if successor is None:
        return None
    return {'kind':'closed-selection-and-later-accepted-selection',
            'emitting_event':event['id'],'proposal_commit':payload['proposal_commit'],
            'question_ids':sorted(qids),'superseding_event':successor['id'],
            'superseding_revision':successor['revision']}

def plan(state, graph_ref, *, effect_policy=None):
    """Compute the exact bounded reconciliation from the journal and readback."""
    m=state['_engine']
    effects=m['outbox']
    journal=m['journal']
    entries={j['id']:j for j in journal}
    require(isinstance(graph_ref,dict) and graph_ref.get('branch')==COORD
            and graph_ref.get('path')==GRAPH_PATH
            and SHA.fullmatch(graph_ref.get('blob_sha','')) is not None
            and isinstance(graph_ref.get('content_sha256'),str)
            and len(graph_ref['content_sha256'])==64,
            'Exact graph readback receipt required')
    require(graph_ref.get('covered_effect_ids')==
            sorted(e['id'] for e in effects if e['kind'] in PROJECT_KINDS),
            'Graph receipt must cover exactly the snapshot projection inputs')
    out=[]
    for effect in effects:
        if effect.get('status') in TERMINAL:
            continue
        eid=effect['id']; kind=effect['kind']; payload=effect['payload']
        # The effect ID is the immutable emitting event plus its index.
        event=entries.get(eid.rsplit(':',1)[0])
        if not event:
            continue
        accepted=m['receipts'].get(event['id'],{})
        if accepted.get('status')!='accepted':
            continue
        later=[j for j in journal if j['revision']>event['revision']]
        status=None; evidence=None; reason=None; delivery='not-applicable'
        if kind in PROJECT_KINDS:
            status='verified'
            evidence={'kind':'graph-readback',
                      'graph':{k:v for k,v in graph_ref.items() if k!='covered_effect_ids'},
                      'artifact':deepcopy(payload['artifact']),
                      'emitting_event':event['id']}
            reason='Included in deterministic graph, identical readback; no scientific promotion'
        elif kind=='ActivateApprovedOptions' and event['type'] in {'approve','select_proposal'}:
            # This is an in-POOL effect, not a scheduler operation. The
            # exact approval and its generated planning obligations must exist.
            decision=payload.get('decision',{})
            matches=[a for a in m.get('authorizations',[])
                     if a.get('decision_ref')==decision.get('decision_ref')
                     and a.get('proposal_commit')==decision.get('proposal_commit')
                     and a.get('option_ids')==decision.get('option_ids')]
            if len(matches)==1 and matches[0].get('question_ids'):
                qids=matches[0]['question_ids']
                origin='delegated-proposal-selection' if event['type']=='select_proposal' else 'user-approved-proposal'
                if all(any(t['kind']=='plan' and t.get('question_id')==qid
                           and t.get('origin')==origin
                           and t.get('proposal_commit')==decision.get('proposal_commit')
                           for t in state['tasks']) for qid in qids):
                    status='verified'
                    evidence={'kind':'accepted-approval-and-plan',
                              'emitting_event':event['id'],'question_ids':qids,
                              'proposal_commit':decision['proposal_commit']}
                    reason='Authorized question plans exist in canonical state'
        elif kind=='ResumeGateSuspendedWorkers' and payload.get('worker_ids')==[]:
            status='not-required'; delivery='not-requested'
            evidence={'kind':'empty-intent','emitting_event':event['id']}
            reason='No worker IDs requested by this effect; no assertion about actual schedules'
        elif kind in {'NotifyProposal','SuspendRegisteredWorkers'}:
            # A proposal notification or a suspension intent belongs to a
            # particular historical hold, not every later hold. Never retry
            # it after a later accepted mode transition has ended that hold.
            mode=event.get('to')
            ends=next((j for j in later if j.get('from')==mode
                       and j.get('to')!=mode),None)
            if event['type'] in {'propose','pause'} and mode in {'awaiting_approval','paused'} and ends:
                status='superseded'; delivery='unknown'
                evidence={'kind':'accepted-mode-transition',
                          'emitting_event':event['id'],'superseding_event':ends['id'],
                          'superseding_revision':ends['revision']}
                reason='Original hold ended; old notification/suspension no longer actionable'
            elif kind=='NotifyProposal' and event['type'] in {'propose','recover_proposal'} and mode=='running':
                # Parallel proposal preparation never changes the lab mode.
                # Bind obsolescence to its exact slate and later human decision,
                # rather than leaving an old notification actionable forever.
                from machine import PARALLEL_PROPOSALS
                ideator=next((t for t in state['tasks']
                    if t['id']==event.get('command',{}).get('task_id')),None)
                commit=(payload.get('proposal') or {}).get('commit')
                ended=next((j for j in later if
                    (j['type']=='approve' and
                     (j.get('verified_inputs',{}).get('user_decision') or {}).get('proposal_commit')==commit)
                    or (j['type']=='select_proposal' and
                        j.get('command',{}).get('data',{}).get('proposal_commit')==commit)
                    or j['type'] in {'authorize_intake','authorize_portfolio'}),None)
                if (ideator and ideator.get('proposal_preparation')==PARALLEL_PROPOSALS
                    and commit and ended):
                    status='superseded';delivery='unknown'
                    evidence={'kind':'accepted-proposal-selection-or-intake',
                              'proposal_commit':commit,'emitting_event':event['id'],
                              'superseding_event':ended['id'],'superseding_revision':ended['revision']}
                    reason='Original parallel proposal was selected or superseded; no delivery asserted'
        elif (effect_policy==EFFECT_POLICY and kind=='NotifyDelegatedSelection'
              and event['type']=='select_proposal'):
            evidence=_retired_selection(state,event,payload,later)
            if evidence is not None:
                status='superseded';delivery='unknown'
                reason='Selected questions closed before a later accepted selection; historical notice retained, no delivery asserted'
        elif (effect_policy==EFFECT_POLICY and kind=='ResumeUserPausedWorkers'
              and event['type']=='resume'):
            # Historical user-resume effects omitted worker IDs. A later
            # accepted global pause still supersedes that old running intent;
            # do not reinterpret an empty historical payload as an empty scope.
            ended=next((j for j in later if j['type']=='pause' and j.get('to')=='paused'
                        and m['receipts'].get(j['id'],{}).get('status')=='accepted'),None)
            if ended is not None:
                status='superseded';delivery='unknown'
                evidence={'kind':'later-accepted-user-pause','emitting_event':event['id'],
                          'superseding_event':ended['id'],'superseding_revision':ended['revision']}
                reason='A later accepted global pause ended the prior resume intent; no delivery asserted'
        elif kind in {'ResumeGateSuspendedWorkers','ResumeUserPausedWorkers'}:
            workers=set(payload.get('worker_ids',[]))
            # An explicit later suspension of every requested worker
            # supersedes a historical nonempty resume. Unknown remains unknown.
            if workers:
                for nxt in effects:
                    je=entries.get(nxt['id'].rsplit(':',1)[0])
                    if (nxt['kind']=='SuspendRegisteredWorkers' and je
                        and je['revision']>event['revision']
                        and workers<=set(nxt['payload'].get('worker_ids',[]))):
                        status='superseded';delivery='unknown'
                        evidence={'kind':'later-suspension-intent','emitting_event':event['id'],
                                  'superseding_event':je['id'],'superseding_revision':je['revision']}
                        reason='A later accepted suspension superseded these requested resumes'
                        break
        # Never resolve late scientific evidence or decomposition here.
        if status:
            out.append({'effect_id':eid,'status':status,'delivery_verification':delivery,
                        'reason':reason,'evidence':evidence})
    return sorted(out,key=lambda x:x['effect_id'])

def apply_plan(state, updates, *, command_id, now):
    by_id={x['id']:x for x in state['_engine']['outbox']}
    for update in updates:
        effect=by_id[update['effect_id']]
        require(effect.get('status') not in TERMINAL,'Effect already reconciled')
        effect['status']=update['status']
        effect['resolution']={**deepcopy(update),'recorded_at':now,
                              'reconciliation_command':command_id,
                              'authority':'trusted-gateway'}
        effect['resolution_ref']='GATEWAY/'+command_id
        # Existing adapter observations are intentionally untouched.
