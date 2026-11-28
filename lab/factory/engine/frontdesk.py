"""Administrator-only main-branch authorization records for the chat front desk.

This is the same trust level as changing main code, not per-worker hard isolation.
A worker inbox cannot select this channel. Only the front desk may write these
records after a genuine user decision; the host authenticates GitHub account and
main-branch provenance, not a human's physical click or the meaning of a quote.
"""
from machine import Principal,Facts,apply,require,digest,ID
from datetime import datetime,timezone
from pathlib import Path
from repository_identity import CANONICAL_REPOSITORY

REPO=CANONICAL_REPOSITORY
COORD='research/project-coordination'
POOL='lab/factory/POOL.json'
PREFIX='lab/factory/authorizations/'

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
        require(command.get('id')=='frontdesk:'+aid and command.get('type') in {'approve','pause','resume','migrate_v4','arm_followon','authorize_intake','authorize_portfolio','install_cultivation','cultivation_register_scheduler'},'Unsupported admin command')
        require(isinstance(auth.get('user_decision_ref'),str) and auth['user_decision_ref'],'Real user decision reference required')
        require(isinstance(auth.get('user_words'),str) and auth['user_words'],'Preserve actual user wording')
        from machine import Rejected
        pool,sha=api.json(COORD,POOL)
        control,_=api.json('main','lab/factory/CONTROL.json')
        data=command.get('data',{})
        selected_ids=data.get('option_ids',[])
        if command.get('type')=='arm_followon':
            selected_ids=[data['option_id']] if isinstance(data.get('option_id'),str) else []
        decision={'decision_ref':auth['user_decision_ref'],'proposal_commit':data.get('proposal_commit'),'option_ids':selected_ids}
        if command.get('type')=='arm_followon' and data.get('followon_policy')=='bounded-slate-v1':
            decision.update(after_question_id=data.get('after_question_id'),
                            followon_policy=data['followon_policy'])
        if command.get('type')=='authorize_intake':
            decision['question_id']=data.get('question_id')
        artifact=None
        cultivation=None
        recorded_now=datetime.now(timezone.utc).isoformat().replace('+00:00','Z')
        command_source={'branch':'main','commit':commit,'path':path,'blob_sha':item['sha']}
        try:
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
            principal=Principal('FRONT_DESK','front_desk',commit+':'+path)
            seeds,_=api.json('main','lab/factory/INBOX.json')
            facts=Facts(recorded_now,control,
                        tuple(seeds.get('seeds',[])),artifact=artifact,user_decision=decision,
                        command_ref=command_source,cultivation=cultivation)
            out,receipt=apply(pool,command,principal,facts)
            if out!=pool:api.put(COORD,POOL,out,sha,'lab: admit recorded front-desk user decision')
        except Rejected as e:
            receipt={'schema':'lab-command-receipt-v1','id':command.get('id'),'status':'rejected','reason':str(e)}
        receipt={**receipt,'authorization_blob':item['sha'],'source':command_source}
        api.put(COORD,receipt_path,receipt,message='lab: record explicit user control receipt')
        receipts.append(receipt)
    return receipts
