"""Administrator-only main-branch authorization records for the chat front desk.

This is the same trust level as changing main code, not per-worker hard isolation.
A worker inbox cannot select this channel. Only the front desk may write these
records after a genuine user decision; the host authenticates GitHub account and
main-branch provenance, not a human's physical click or the meaning of a quote.
"""
from machine import Principal,Facts,apply,require,digest,ID
from datetime import datetime,timezone
from pathlib import Path

REPO='bombadil-labs/ym-frontier-lab'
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
        require(command.get('id')=='frontdesk:'+aid and command.get('type') in {'approve','pause','resume','migrate_v4','arm_followon','authorize_intake'},'Unsupported admin command')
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
        if command.get('type')=='authorize_intake':
            decision['question_id']=data.get('question_id')
        principal=Principal('FRONT_DESK','front_desk',commit+':'+path)
        seeds,_=api.json('main','lab/factory/INBOX.json')
        facts=Facts(datetime.now(timezone.utc).isoformat().replace('+00:00','Z'),control,
                    tuple(seeds.get('seeds',[])),user_decision=decision,
                    command_ref={'branch':'main','commit':commit,'path':path,'blob_sha':item['sha']})
        try:
            out,receipt=apply(pool,command,principal,facts)
            if out!=pool:api.put(COORD,POOL,out,sha,'lab: admit recorded front-desk user decision')
        except Rejected as e:
            receipt={'schema':'lab-command-receipt-v1','id':command.get('id'),'status':'rejected','reason':str(e)}
        receipt={**receipt,'authorization_blob':item['sha'],'source':facts.command_ref}
        api.put(COORD,receipt_path,receipt,message='lab: record explicit user control receipt')
        receipts.append(receipt)
    return receipts
