"""Administrator-only main-branch authorization records for the chat front desk.

This is the same trust level as changing main code, not per-worker hard isolation.
A worker inbox cannot select this channel. Only the front desk may write these
records after a genuine user decision; the host authenticates GitHub account and
main-branch provenance, not a human's physical click or the meaning of a quote.
"""
from machine import Principal,Facts,apply,require,digest,ID
from datetime import datetime,timezone
from pathlib import Path
from urllib.error import HTTPError
from repository_identity import CANONICAL_REPOSITORY

REPO=CANONICAL_REPOSITORY
COORD='research/project-coordination'
POOL='lab/factory/POOL.json'
PREFIX='lab/factory/authorizations/'

def admit(api,auth,commit,path,blob_sha):
    """Admit one immutable decision; inventory-sensitive transitions use head CAS."""
    from machine import Rejected
    from ideation_supersession import enabled,target
    command=auth['command'];data=command.get('data',{})
    command_source={'branch':'main','commit':commit,'path':path,'blob_sha':blob_sha}
    principal=Principal('FRONT_DESK','front_desk',commit+':'+path)
    for attempt in range(3):
        control,_=api.json('main','lab/factory/CONTROL.json')
        pinned=(api.head(COORD) if (enabled(control) and command.get('type') in
                {'authorize_portfolio','supersede_ideation'}) or
                command.get('type') in {'decompose_ent26','fence_empty_planner','fence_partial_planner','fence_partial_ideation','wait_for_evidence','resume_evidence_wait','recover_terminal_synthesis','recover_proposal'} else None)
        pool,sha=api.json(pinned or COORD,POOL)
        recorded_now=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
        try:
            require(pool is not None,'Queue unavailable')
            # The atomic POOL commit may precede a failed standalone receipt
            # write. Recover its embedded result before reopening a now-cancelled
            # ideator or rereading namespace evidence. apply checks identity.
            if command['id'] in pool.get('_engine',{}).get('receipts',{}):
                facts=Facts(recorded_now,control)
            else:
                selected_ids=data.get('option_ids',[])
                if command.get('type')=='arm_followon':
                    selected_ids=[data['option_id']] if isinstance(data.get('option_id'),str) else []
                decision={'decision_ref':auth['user_decision_ref'],'proposal_commit':data.get('proposal_commit'),'option_ids':selected_ids}
                if command.get('type')=='arm_followon' and data.get('followon_policy')=='bounded-slate-v1':
                    decision.update(after_question_id=data.get('after_question_id'),
                                    followon_policy=data['followon_policy'])
                if command.get('type')=='authorize_intake':
                    decision['question_id']=data.get('question_id')
                if command.get('type') in {'fence_empty_planner','fence_partial_planner','fence_partial_ideation','wait_for_evidence','resume_evidence_wait','recover_terminal_synthesis','recover_proposal'}:
                    decision.update(task_id=command.get('task_id'),
                                    source_run_id=data.get('source_run_id'),
                                    source_generation=data.get('source_generation'))
                    if command.get('type') in {'wait_for_evidence','resume_evidence_wait'}:
                        decision['evidence_command_hash']=digest(data)
                    if command.get('type') in {'recover_terminal_synthesis','recover_proposal','fence_partial_ideation'}:
                        decision['recovery_command_hash']=digest(data)
                if command.get('type')=='supersede_ideation':
                    decision.update(task_id=command.get('task_id'),
                                    superseding_authorization_id=data.get('superseding_authorization_id'))
                if command.get('type')=='reconcile_external_effect':
                    decision['effect_reconciliation_hash']=digest(data)
                artifact=None
                proposal=None
                cultivation=None
                if command.get('type')=='install_cultivation':
                    from cultivation_host import installation
                    cultivation=installation(api,command,pool,recorded_now)
                    decision['automation_id']=data.get('automation_id')
                if command.get('type')=='cultivation_register_scheduler':
                    from cultivation_host import scheduler_observation
                    require(pool['_engine'].get('cultivation'),'Cultivation not installed')
                    decision['automation_id']=data.get('automation_id')
                    cultivation={'scheduler':scheduler_observation(api,data['scheduler_ref'],recorded_now,
                        expected_id=pool['_engine']['cultivation']['config']['automation_id'])}
                if command.get('type')=='authorize_portfolio':
                    items=data.get('questions')
                    require(isinstance(items,list) and all(isinstance(x,dict) for x in items),'Portfolio questions required')
                    decision['question_ids']=[x.get('question_id') for x in items]
                    ref=data.get('packet_ref')
                    require(isinstance(ref,dict) and ref.get('branch')=='main','Main portfolio packet required')
                    from machine import SHA
                    require(SHA.fullmatch(ref.get('commit','')) is not None,'Exact packet commit required')
                    packet_path=ref.get('path','')
                    require(isinstance(packet_path,str) and packet_path.startswith('lab/factory/research-programs/')
                            and '..' not in Path(packet_path).parts and '\\' not in packet_path,'Unsafe portfolio packet path')
                    comparison=api.request('GET','compare/'+ref['commit']+'...main')
                    require(comparison and comparison.get('status') in {'ahead','identical'},'Portfolio packet not on main')
                    packet,_=api.read(ref['commit'],packet_path)
                    require(isinstance(packet,str) and packet.strip(),'Missing immutable portfolio packet')
                    artifact={'program_packet_ref':ref}
                if command.get('type') == 'fence_empty_planner':
                    from planner_partial_host import snapshot
                    artifact = snapshot(api, pool, command, pinned)
                if command.get('type') in {'fence_partial_planner','wait_for_evidence'}:
                    from planner_partial_host import snapshot
                    observation=snapshot(api,pool,command,pinned)
                    artifact={'partial_planner_namespace':observation}
                    if command.get('type')=='wait_for_evidence':
                        from evidence_wait_host import capture_blocker
                        artifact['evidence_wait']=capture_blocker(api,pool,command,pinned,observation)
                if command.get('type')=='fence_partial_ideation':
                    from ideation_partial import snapshot
                    artifact={'partial_ideation_namespace':snapshot(api,pool,command,pinned)}
                if command.get('type')=='resume_evidence_wait':
                    from evidence_wait_host import capture_access
                    artifact={'evidence_access':capture_access(api,pool,command,pinned)}
                if command.get('type')=='recover_terminal_synthesis':
                    from terminal_synthesis import capture
                    artifact=capture(api,pool,command,pinned)
                if command.get('type')=='recover_proposal':
                    from proposal_recovery import capture
                    proposal=capture(api,pool,command,pinned)
                if command.get('type')=='reconcile_external_effect':
                    from external_effects import capture
                    artifact={'external_effect_observation':capture(api,pool,command,recorded_now)}
                if pinned and command.get('type') in {'authorize_portfolio','supersede_ideation'} and target(pool) is not None:
                    from ideation_supersession_host import snapshot
                    artifact={**(artifact or {}),
                              'ideation_supersession':snapshot(api,pool,command,pinned)}
                seeds,_=api.json('main','lab/factory/INBOX.json')
                facts=Facts(recorded_now,control,
                            tuple(seeds.get('seeds',[])),artifact=artifact,proposal=proposal,user_decision=decision,
                            command_ref=command_source,cultivation=cultivation)
            out,receipt=apply(pool,command,principal,facts)
            if out!=pool:
                options={'expected_head':pinned} if pinned else {}
                api.put(COORD,POOL,out,sha,'lab: admit recorded front-desk user decision',**options)
        except Rejected as e:
            receipt={'schema':'lab-command-receipt-v1','id':command.get('id'),'status':'rejected','reason':str(e)}
        except HTTPError as e:
            if e.code in {409,422} and attempt<2:continue
            raise
        return {**receipt,'command_hash':digest(command),'authorization_blob':blob_sha,'source':command_source}
    raise RuntimeError('State contention; front-desk decision was not confirmed')


def run(api):
    head=api.request('GET','git/ref/heads/main')
    require(head,'Main unavailable')
    commit=head['object']['sha']
    commit_object=api.request('GET','git/commits/'+commit)
    require(commit_object and commit_object.get('tree',{}).get('sha'),'Main commit tree unavailable')
    tree_sha=commit_object['tree']['sha']
    tree=api.request('GET','git/trees/'+tree_sha+'?recursive=1')
    require(tree and not tree.get('truncated'),'Admin tree truncated')
    receipts=[]
    for item in sorted(tree['tree'],key=lambda x:x['path']):
        path=item['path']
        if not path.startswith(PREFIX) or not path.endswith('.json'):continue
        require(item.get('type')=='blob' and item.get('mode')=='100644','Authorization must be a regular file')
        auth,_=api.json(commit,path)
        require(isinstance(auth,dict) and auth.get('schema')=='lab-frontdesk-authorization-v1','Invalid admin record')
        aid=auth.get('id','');require(ID.fullmatch(aid) is not None and Path(path).stem==aid,'Admin ID/path mismatch')
        receipt_path='lab/factory/receipts/FRONT_DESK/'+aid+'.json'
        prior,_=api.json(COORD,receipt_path)
        if prior:
            require(prior.get('authorization_blob')==item['sha'],'Consumed authorization changed')
            continue
        command=auth.get('command',{})
        require(command.get('id')=='frontdesk:'+aid and command.get('type') in {'decompose_ent26','approve','pause','resume','migrate_v4','arm_followon','authorize_intake','authorize_portfolio','supersede_ideation','fence_empty_planner','fence_partial_planner','fence_partial_ideation','wait_for_evidence','resume_evidence_wait','recover_terminal_synthesis','recover_proposal','reconcile_external_effect','install_cultivation','cultivation_register_scheduler'},'Unsupported admin command')
        require(isinstance(auth.get('user_decision_ref'),str) and auth['user_decision_ref'],'Real user decision reference required')
        require(isinstance(auth.get('user_words'),str) and auth['user_words'],'Preserve actual user wording')
        receipt=admit(api,auth,commit,path,item['sha'])
        api.put(COORD,receipt_path,receipt,message='lab: record explicit user control receipt')
        receipts.append(receipt)
    return receipts

