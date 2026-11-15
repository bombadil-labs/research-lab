"""Composed lab/task/lease reducer. No I/O; authority comes from host context.

All dispatch routes pass the same mode + scope + dependency + capacity guards.
The adapter, not the caller, supplies verified artifacts, decisions and run status.
"""
from __future__ import annotations
from copy import deepcopy
from datetime import timedelta
from .common import Rejected, Conflict, Unauthorized, Principal, ident, text, ref, digest, timestamp, iso
from .knowledge import validate_bundle

KINDS={'research','discovery','review','synthesis','publish','plan','reconcile','ideate'}
SCIENCE={'research','discovery'}
PUBLICATION={'synthesis','publish','plan','reconcile','ideate'}
TERMINAL={'completed','failed','cancelled','stopped'}


def fresh_state(workers=('W1','W2','W3'), limits=None):
    return {'schema':'lab-runtime-state-v1','revision':0,'mode':'running','paused_from':None,
      'enabled':True,'health':'unknown','workers':list(workers),
      'limits':dict(limits or {'running':3,'research':2,'active_questions':4,'lease_minutes':90,'retries':2,'round_units':6}),
      'questions':{},'tasks':{},'proposal':None,'approval_history':[],
      'last_no_continuation':None,'attention':{},'gate_suspended_workers':[],'consumed_decisions':[]}


def _task(s, task_id):
    try: return s['tasks'][task_id]
    except (KeyError,TypeError) as exc: raise Rejected('Unknown task') from exc


def _scope_open(s, qid):
    q=s['questions'].get(qid)
    if not q or q.get('status') in {'fallow','hold','paused','retired','stopped'}:
        raise Rejected('Question not authorized for active work')
    return q


def _worker(s, p):
    if p.role!='worker' or p.id not in s['workers']: raise Unauthorized('Registered worker required')


def _lease(s,t,p,d,now,allow_expired=False):
    o=t.get('owner') or {}
    if t.get('status')!='running' or o.get('worker_id')!=p.id or \
       o.get('token')!=d.get('token') or o.get('generation')!=d.get('generation'):
        raise Rejected('Lease lost or wrong owner/generation')
    if not allow_expired and timestamp(o['lease_expires_at'])<=now:
        raise Rejected('Expired lease needs verified reconciliation; cannot publish')
    return o


def _mode(s, kind):
    if not s['enabled'] or s['mode']=='paused': raise Rejected('Lab explicitly paused')
    if s['mode'] in {'ideating','awaiting_approval'} and kind!='reconcile':
        raise Rejected('Approval/ideation gate blocks task admission')


def _new_task(s, spec, *, origin, parents=(), commits=()):
    if not isinstance(spec,dict): raise Rejected('Task specification required')
    required={'id','kind','question_id','question','success','stop','depends_on','resource_keys'}
    if set(spec)!=required: raise Rejected('Task specification fields must match contract')
    tid=ident(spec['id'],'task id')
    if tid in s['tasks']: raise Rejected('Task ID already exists')
    if spec['kind'] not in KINDS-{'ideate','review','reconcile'}:
        raise Rejected('Task kind requires specialized admission')
    q=s['questions'].get(spec['question_id'])
    if not q: raise Rejected('Unknown authorized question')
    if spec['kind'] in SCIENCE: q=_scope_open(s,spec['question_id'])
    for k in ('question','success','stop'): text(spec[k],k)
    for k in ('depends_on','resource_keys'):
        if not isinstance(spec[k],list) or len(set(spec[k]))!=len(spec[k]): raise Rejected('Unique lists required')
        for x in spec[k]: ident(x,k)
    for dep in spec['depends_on']:
        if dep not in s['tasks']: raise Rejected('Unknown dependency')
    resources=set(spec['resource_keys'])
    if spec['kind'] in PUBLICATION: resources.add('publication')
    task={**deepcopy(spec),'status':'ready','resource_keys':sorted(resources),
          'origin':origin,'authorization_ref':q['authorization_ref'],
          'parents':list(parents),'parent_commits':list(commits),'attempt':0,
          'generation':0,'owner':None,'authored_by':[],'attempt_history':[],
          'result':None}
    s['tasks'][tid]=task;s['last_no_continuation']=None
    return task


def _claim(s,t,p,d,now):
    kind=t['kind'];_mode(s,kind)
    if p.role=='health':
        if kind!='reconcile': raise Unauthorized('Health cannot do science')
    else: _worker(s,p)
    if t['status']!='ready': raise Rejected('Task not ready')
    if kind in SCIENCE: 
        q=_scope_open(s,t['question_id'])
        if q.get('units_started',0)>=q.get('round_limit',s['limits']['round_units']):
            raise Rejected('Checkpoint round exhausted; reviewed renewal required')
        if q.get('no_leverage_streak',0)>=2: raise Rejected('No-leverage circuit breaker')
    for dep in t.get('depends_on',[]):
        if _task(s,dep)['status']!='completed': raise Rejected('Dependency incomplete')
    active=[x for x in s['tasks'].values() if x['status']=='running']
    if len(active)>=s['limits']['running']: raise Rejected('Running capacity full')
    if any(x['owner']['worker_id']==p.id for x in active): raise Rejected('Worker already owns work')
    if kind in SCIENCE and sum(x['kind'] in SCIENCE for x in active)>=s['limits']['research']:
        raise Rejected('Research capacity full')
    if any(set(t['resource_keys']) & set(x['resource_keys']) for x in active):
        raise Rejected('Resource already leased')
    if kind=='review':
        target=_task(s,t['target_task'])
        if p.id in target['authored_by']: raise Rejected('Author cannot review own artifact')
        if target['result']['artifact']!=t['target_artifact']:
            raise Rejected('Review target version changed')
    run=ident(d.get('run_id'),'run id');token=text(d.get('token'),'lease token',200)
    if len(token)<16: raise Rejected('Lease token must be unpredictable, at least 16 characters')
    if t['attempt']>s['limits']['retries']: raise Rejected('Retry budget exhausted')
    t['attempt']+=1;t['generation']+=1;t['status']='running'
    t['owner']={'worker_id':p.id,'run_id':run,'token':token,'generation':t['generation'],
        'claimed_at':iso(now),'heartbeat_at':iso(now),
        'lease_expires_at':iso(now+timedelta(minutes=s['limits']['lease_minutes']))}
    if kind in SCIENCE and t['attempt']==1:
        s['questions'][t['question_id']]['units_started']+=1
    return t


def _close(t, now, status='completed'):
    t['attempt_history'].append({**t['owner'],'ended_at':iso(now),'outcome':status})
    t['owner']=None;t['status']=status;t['completed_at']=iso(now)


def _review(s,t,artifact,now):
    rid=t['id']+'-review-'+digest(artifact)[:12]
    if rid in s['tasks']: return
    s['tasks'][rid]={'id':rid,'kind':'review','question_id':t['question_id'],'status':'ready',
      'origin':'continuation','authorization_ref':t['authorization_ref'],
      'depends_on':[t['id']],'target_task':t['id'],'target_artifact':deepcopy(artifact),
      'resource_keys':['review:'+t['id']], 'parents':[t['id']],
      'attempt':0,'generation':0,'owner':None,'authored_by':[],'attempt_history':[],'result':None,
      'created_at':iso(now)}


def reduce(state, command, principal: Principal, now_text: str, verified=None):
    """Accept a command using ADAPTER-supplied receipts. Idempotency is in store."""
    verified=verified or {}; now=timestamp(now_text)
    if state.get('schema')!='lab-runtime-state-v1': raise Rejected('Unsupported state schema')
    if set(command)!={'id','type','expected_revision','data'}: raise Rejected('Strict command envelope required')
    ident(command['id'],'command id');d=command['data']
    if not isinstance(d,dict): raise Rejected('Object payload required')
    if type(command['expected_revision']) is not int or command['expected_revision']!=state['revision']:
        raise Conflict('Stale state revision')
    s=deepcopy(state);effects=[];kind=command['type'];p=principal
    def emit(name,**payload):
        effects.append({'id':command['id']+':'+str(len(effects)), 'kind':name,'payload':payload})
    def decision(expected):
        if p.role!='front_desk': raise Unauthorized('Only front desk can authorize user decisions')
        if d.get('decision_id') in s.get('consumed_decisions',[]):raise Rejected('Human decision already consumed; retry original command id instead')
        row=verified.get('decision')
        if not row or row.get('action')!=expected or row.get('front_desk')!=p.id or not row.get('user_message_ref'):
            raise Rejected('Exact operator-recorded human decision required')
        s.setdefault('consumed_decisions',[]).append(d['decision_id'])
        return row
    def owned(task_id, maintenance=False):
        t=_task(s,task_id)
        if not maintenance:
            _mode(s,t['kind'])
        return t,_lease(s,t,p,d,now)

    if kind=='AuthorizeQuestion':
        row=decision('authorize_question')
        if not s['enabled'] or s['mode']=='paused': raise Rejected('Explicit pause requires explicit resume')
        q=d.get('question')
        if q!=row.get('question'): raise Rejected('Question differs from user-authorized scope')
        qid=ident(q.get('id'),'question id');text(q.get('scope'),'scope')
        if qid in s['questions']: raise Rejected('Question already exists; no budget reset by overwrite')
        if sum(x['status']=='active' for x in s['questions'].values())>=s['limits']['active_questions']:
            raise Rejected('Question capacity full')
        s['questions'][qid]={'id':qid,'scope':q['scope'],'status':'active','units_started':0,
            'round_limit':s['limits']['round_units'],'round':1,'no_leverage_streak':0,
            'authorization_ref':d['decision_id']}
        if s['mode'] in {'ideating','awaiting_approval'}:
            for ideator in s['tasks'].values():
                if ideator['kind']=='ideate' and ideator['status']=='running':
                    _close(ideator,now,'cancelled');ideator['generation']+=1
            if s['proposal']: emit('ArchiveUnselectedProposals',artifact=s['proposal']['artifact'])
            s['proposal']=None;s['mode']='running'
            emit('ResumeGateSuspendedWorkers',worker_ids=list(s['gate_suspended_workers']))
        s['last_no_continuation']=None
        _new_task(s,{'id':qid+'-frame','kind':'plan','question_id':qid,
            'question':q['scope'],'success':'Frame one bounded within-scope task from the user request.',
            'stop':'Scope unclear or no useful task.','depends_on':[],'resource_keys':['publication']},origin='authorized-user-seed')
    elif kind=='CreateTask':
        _mode(s,'plan')
        if p.role=='front_desk':
            row=decision('create_task')
            if row.get('task')!=d.get('task'): raise Rejected('Task not the authorized packet')
            _new_task(s,d['task'],origin='user')
        else:
            _worker(s,p);via=_task(s,d.get('via_task'));_lease(s,via,p,d,now)
            if via['kind'] not in {'synthesis','plan'} or 'publication' not in via['resource_keys']:
                raise Rejected('Continuation requires a claimed synthesis/plan')
            parents=d.get('parents',[])
            seed_plan=via['kind']=='plan' and via.get('origin') in {'approved-proposal','authorized-user-seed'}
            if not parents and not seed_plan: raise Rejected('Evidence lineage required outside initial authorized framing')
            for pid in parents:
                par=_task(s,pid)
                if par['status']!='completed' or par['question_id']!=via['question_id']:
                    raise Rejected('Parent must be completed and within authorized question')
                if par['kind'] in SCIENCE and par['result'].get('review_status')=='pending':
                    raise Rejected('Research parent is awaiting independent review')
            if d['task']['question_id']!=via['question_id']:
                raise Rejected('Continuation cannot silently create a new agenda')
            text(d.get('lineage_reason'),'lineage reason')
            new=_new_task(s,d['task'],origin='continuation',parents=parents,
                          commits=[s['tasks'][i]['result']['artifact']['commit'] for i in parents])
            if via['id'] not in new['depends_on']: new['depends_on'].append(via['id'])
    elif kind=='BeginReconcile':
        if p.role!='health': raise Unauthorized('Dedicated health identity required')
        tid=ident(d.get('task_id'),'task id')
        if not tid.startswith('reconcile:') or tid in s['tasks']:raise Rejected('Unique daily reconcile ID required')
        t={'id':tid,'kind':'reconcile','question_id':None,'status':'ready','origin':'maintenance-policy',
           'authorization_ref':'daily-health-policy','depends_on':[],'resource_keys':['publication'],
           'attempt':0,'generation':0,'owner':None,'authored_by':[],'attempt_history':[],'result':None}
        s['tasks'][tid]=t;_claim(s,t,p,d,now)
    elif kind=='ClaimTask': _claim(s,_task(s,d.get('task_id')),p,d,now)
    elif kind=='Heartbeat':
        t,o=owned(d.get('task_id'))
        o['heartbeat_at']=iso(now);o['lease_expires_at']=iso(now+timedelta(minutes=s['limits']['lease_minutes']))
    elif kind=='FailTask':
        t,o=owned(d.get('task_id'),maintenance=True)
        text(d.get('reason'),'failure reason');t['failure_reason']=d['reason'];_close(t,now,'failed')
        s['attention'][t['id']]='execution failure, not scientific falsification'
    elif kind=='CompleteTask':
        t,o=owned(d.get('task_id'));receipt=verified.get('artifact');bundle=verified.get('bundle')
        if t['kind']=='ideate': raise Rejected('Use RecordProposals')
        if not receipt or receipt['ref']!=ref(d.get('artifact')): raise Rejected('Verified result artifact required')
        doc=receipt['document']
        if doc.get('schema')!='lab-task-result-v1' or doc.get('task_id')!=t['id'] or doc.get('run_id')!=o['run_id']:
            raise Rejected('Result not bound to current task/run')
        text(doc.get('summary'),'result summary')
        if doc.get('outcome') not in {'pass','narrow','fail','blocked','complete'}:
            raise Rejected('Explicit result outcome required')
        if t['kind'] in SCIENCE|{'review'}:
            if not bundle or bundle['ref']!=ref(d.get('bundle')): raise Rejected('Typed finding bundle required')
            b=validate_bundle(bundle['document'],p.id)
            if t['kind'] in SCIENCE:
                if not any(r['kind']=='ClaimRevision' and r['artifact']==receipt['ref'] for r in b['records']):
                    raise Rejected('At least one scoped claim must bind this result artifact')
            else:
                if doc.get('target_artifact')!=t['target_artifact']: raise Rejected('Wrong review result target')
                target=_task(s,t['target_task'])
                if p.id in target['authored_by']: raise Rejected('Self review forbidden')
                rs=[r for r in b['records'] if r['kind']=='Review']
                if not rs or any(r['target_artifact']!=t['target_artifact'] or r['reviewer_identity']!=p.id for r in rs):
                    raise Rejected('Review bundle target/identity mismatch')
                if len({(r['scientific_verdict'],r['narrative_verdict']) for r in rs})!=1:
                    raise Rejected('One review task requires one explicit verdict pair')
                target['result']['review_status']=rs[0]['scientific_verdict']
                target['result']['review_task']=t['id']
            emit('ProjectKnowledgeBundle',reference=bundle['ref'],sha256=bundle['sha256'],producer=p.id)
        t['authored_by']=sorted(set(t['authored_by'])|{p.id})
        t['result']={'artifact':receipt['ref'],'sha256':receipt['sha256'],
             'outcome':doc['outcome'],'summary':doc['summary'],'review_status':'pending' if t['kind'] in SCIENCE else 'not-applicable'}
        if bundle: t['result']['bundle']=bundle['ref']
        _close(t,now)
        if t['kind'] in SCIENCE: _review(s,t,receipt['ref'],now)
        if t['kind']=='review':
            sid=t['id']+'-synthesis'
            if sid not in s['tasks']:
                _new_task(s,{'id':sid,'kind':'synthesis','question_id':t['question_id'],
                  'question':'Integrate reviewed result and select a distinct within-scope next step or stop.',
                  'success':'Decision grounded in exact result and review.','stop':'No useful continuation.',
                  'depends_on':[t['id']],'resource_keys':['publication']},origin='continuation',parents=[t['id']],commits=[receipt['ref']['commit']])
        if t['kind']=='synthesis' and doc.get('unit_assessment'):
            a=doc['unit_assessment'];target=_task(s,a.get('task_id'))
            if target['question_id']!=t['question_id'] or target['kind'] not in SCIENCE or target['status']!='completed' or target['result'].get('review_status') in {'pending','not-applicable'}:
                raise Rejected('Assessment needs an independently reviewed same-question research unit')
            if type(a.get('has_leverage')) is not bool:raise Rejected('Explicit leverage classification required')
            text(a.get('reason'),'assessment reason')
            q=s['questions'][t['question_id']]
            if target['id'] in q.get('assessed_units',[]):raise Rejected('Unit already counted')
            q.setdefault('assessed_units',[]).append(target['id'])
            q['no_leverage_streak']=0 if a['has_leverage'] else q.get('no_leverage_streak',0)+1
            if q['no_leverage_streak']>=2:q['status']='paused'
        if t['kind'] in {'synthesis','plan'} and doc.get('no_justified_continuation') is True:
            s['last_no_continuation']={'task_id':t['id'],'artifact':receipt['ref']}
    elif kind=='RenewRound':
        _worker(s,p);_mode(s,'synthesis');via=_task(s,d.get('via_task'));_lease(s,via,p,d,now)
        if via['kind']!='synthesis' or 'publication' not in via['resource_keys']:
            raise Rejected('Renewal needs claimed synthesis')
        review=_task(s,d.get('review_task'));target=_task(s,review.get('target_task'))
        q=_scope_open(s,via['question_id'])
        if review['kind']!='review' or review['status']!='completed' or review['question_id']!=via['question_id']:
            raise Rejected('Completed within-question review required')
        if target['result'].get('review_status') not in {'narrow','correct-with-scope'}:
            raise Rejected('Renewal cannot bypass failed/blocked review')
        if not set(review['authored_by']).isdisjoint(target['authored_by']):raise Rejected('Not independent')
        if review['id'] in q.get('renewed_from',[]):raise Rejected('Same reviewed finding cannot renew twice')
        text(d.get('reason'),'distinct next falsifier rationale')
        q.setdefault('renewed_from',[]).append(review['id'])
        q['round']+=1;q['round_limit']+=s['limits']['round_units']
    elif kind=='SetQuestionStatus':
        _worker(s,p);_mode(s,'synthesis');via=_task(s,d.get('via_task'));_lease(s,via,p,d,now)
        if via['kind']!='synthesis' or via['question_id']!=d.get('question_id'):
            raise Rejected('Only claimed same-question synthesis can pause/stop it')
        if d.get('status') not in {'paused','stopped'}:raise Rejected('No automatic reactivation here')
        text(d.get('reason'),'stop reason')
        s['questions'][d['question_id']]['status']=d['status']
        s['questions'][d['question_id']]['stop_reason']=d['reason']
    elif kind=='EffectReceipt':
        info=verified.get('effect')
        if not info or info['id']!=d.get('effect_id') or p.role not in {'projector','health','front_desk'}:
            raise Unauthorized('Trusted effect executor and known intent required')
        if p.role=='projector' and info['kind']!='ProjectKnowledgeBundle':
            raise Unauthorized('Knowledge projector cannot acknowledge operational effects')
        if info['kind']=='ProjectKnowledgeBundle' and p.role not in {'projector','front_desk'}:
            raise Unauthorized('Knowledge projector credential required')
        if d.get('status') not in {'succeeded','failed','cancelled'}:raise Rejected('Explicit effect outcome required')
        if not isinstance(d.get('receipt'),dict) or not d['receipt']:raise Rejected('Receipt required')
        if info['kind']=='SuspendRegisteredWorkers' and d['status']=='succeeded':
            suspended=d['receipt'].get('worker_ids',[])
            if not isinstance(suspended,list) or set(suspended)-set(info['payload'].get('worker_ids',[])):
                raise Rejected('Suspension receipt includes unauthorized workers')
            if s['mode'] not in {'awaiting_approval','paused'}:
                raise Rejected('Stale suspension; approval already changed the gate')
            s['gate_suspended_workers']=sorted(set(s['gate_suspended_workers'])|set(suspended))
    elif kind=='BeginIdeation':
        _worker(s,p);_mode(s,'plan')
        if not s['last_no_continuation']: raise Rejected('Last synthesis must record genuine exhaustion')
        if s['attention'] or any(t['status'] not in TERMINAL for t in s['tasks'].values()):
            raise Rejected('Outstanding work/operational uncertainty, not exhaustion')
        tid=ident(d.get('task_id'));epoch=text(d.get('epoch'),'exhaustion epoch',100)
        if any(t.get('exhaustion_epoch')==epoch for t in s['tasks'].values()):
            raise Rejected('This exhaustion epoch already ideated')
        t={'id':tid,'kind':'ideate','question_id':None,'status':'ready','origin':'authorized-policy',
           'authorization_ref':'ideation-policy','depends_on':[],'resource_keys':['publication','ideation'],
           'exhaustion_epoch':epoch,'attempt':0,'generation':0,'owner':None,'authored_by':[],
           'attempt_history':[],'result':None}
        if tid in s['tasks']: raise Rejected('Duplicate task ID')
        s['tasks'][tid]=t;_claim(s,t,p,d,now);s['mode']='ideating'
    elif kind=='RecordProposals':
        if s['mode']!='ideating' or not s['enabled']: raise Rejected('Not ideating')
        t,o=owned(d.get('task_id'),maintenance=True)
        if t['kind']!='ideate': raise Rejected('Not the ideator')
        if any(x['id']!=t['id'] and x['status'] not in TERMINAL for x in s['tasks'].values()) or s['attention']:
            raise Rejected('New work/uncertainty appeared; do not impose approval hold')
        a=verified.get('artifact')
        if not a or a['ref']!=ref(d.get('artifact')): raise Rejected('Proposal must exist at exact commit')
        doc=a['document'];options=doc.get('options')
        if doc.get('schema')!='lab-proposals-v1' or doc.get('task_id')!=t['id'] or doc.get('run_id')!=o['run_id']:
            raise Rejected('Proposal task/run mismatch')
        if not isinstance(options,list) or not 1<=len(options)<=4: raise Rejected('One to four options required')
        ids=set()
        for option in options:
            oid=ident(option.get('id'))
            if oid in ids: raise Rejected('Duplicate proposal ID')
            ids.add(oid);text(option.get('question'),'proposal question');text(option.get('first_test'),'first test')
            text(option.get('stop'),'stop');text(option.get('uncertainty'),'uncertainty')
        t['authored_by']=[p.id];t['result']={'artifact':a['ref'],'sha256':a['sha256'],'review_status':'proposal-not-evidence'}
        _close(t,now);s['mode']='awaiting_approval'
        s['proposal']={'artifact':a['ref'],'options':deepcopy(options),'notification':'pending','task_id':t['id']}
        emit('NotifyProposal',artifact=a['ref'],options=sorted(ids))
        emit('SuspendRegisteredWorkers',worker_ids=list(s['workers']),proposal=a['ref'])
    elif kind=='ApproveProposals':
        row=decision('approve_proposals')
        if s['mode']!='awaiting_approval' or not s['proposal']: raise Rejected('No pending approval gate')
        wanted=d.get('option_ids')
        if d.get('artifact')!=s['proposal']['artifact'] or row.get('artifact')!=s['proposal']['artifact']:
            raise Rejected('Approval binds exact proposal version')
        if not isinstance(wanted,list) or not wanted or len(set(wanted))!=len(wanted) or wanted!=row.get('option_ids'):
            raise Rejected('Options differ from real user approval')
        available={x['id']:x for x in s['proposal']['options']}
        if set(wanted)-set(available): raise Rejected('Unknown proposal selected')
        # Authorizes questions, NOT arbitrary commands embedded in proposal documents.
        for oid in wanted:
            qid='approved:'+s['proposal']['task_id']+':'+oid
            if qid in s['questions']: raise Rejected('Question already authorized')
            s['questions'][qid]={'id':qid,'scope':available[oid]['question'],'status':'active',
               'authorization_ref':d['decision_id'],'units_started':0,'round_limit':s['limits']['round_units'],
               'round':1,'no_leverage_streak':0}
        if sum(q['status']=='active' for q in s['questions'].values())>s['limits']['active_questions']:
            raise Rejected('Approval exceeds active-question capacity')
        for oid in wanted:
            qid='approved:'+s['proposal']['task_id']+':'+oid
            _new_task(s,{'id':qid+'-frame','kind':'plan','question_id':qid,
                'question':available[oid]['first_test'],'success':'Frame the explicitly approved bounded first test.',
                'stop':available[oid]['stop'],'depends_on':[],'resource_keys':['publication']},origin='approved-proposal')
        s['approval_history'].append({'artifact':s['proposal']['artifact'],'options':wanted,'decision_id':d['decision_id']})
        s['proposal']=None;s['mode']='running';s['last_no_continuation']=None
        emit('ResumeGateSuspendedWorkers',worker_ids=list(s['gate_suspended_workers']))
    elif kind=='CancelTask':
        row=decision('cancel_task')
        if row.get('task_id')!=d.get('task_id'):raise Rejected('Cancellation scope mismatch')
        t=_task(s,d.get('task_id'))
        if t['status'] in TERMINAL:raise Rejected('Terminal result is preserved, not cancelled retroactively')
        if t['status']=='running':_close(t,now,'cancelled')
        else:t['status']='cancelled'
        t['generation']+=1;t['owner']=None
        t['cancel_decision_id']=d['decision_id']
    elif kind=='PauseLab':
        decision('pause')
        if s['mode']!='paused': s['paused_from']=s['mode'];s['mode']='paused'
        s['enabled']=False
        emit('SuspendRegisteredWorkers',worker_ids=list(s['workers']))
    elif kind=='ResumeLab':
        decision('resume')
        if s['mode']!='paused': raise Rejected('Not explicitly paused')
        s['mode']=s['paused_from'] or 'running';s['paused_from']=None;s['enabled']=True
        if s['mode']=='running': emit('ResumeUserPausedWorkers')
    elif kind=='RecordHealth':
        if p.role not in {'health','front_desk'}: raise Unauthorized('Health observer required')
        if d.get('health') not in {'healthy','degraded','needs_attention'}: raise Rejected('Unknown health state')
        s['health']=d['health']  # no implicit resume
    elif kind=='RequeueFailed':
        if p.role not in {'health','front_desk'}: raise Unauthorized('Health authority required')
        _mode(s,'reconcile');t=_task(s,d.get('task_id'));r=verified.get('terminal_run')
        # A worker-written artifact cannot serve as this receipt. Adapter owns the registry.
        if not r or r.get('task_id')!=t['id'] or r.get('status') not in {'failed','cancelled','timed_out'}:
            raise Rejected('Trusted terminal scheduler receipt required')
        if t['status']=='completed': raise Rejected('Completed science is not retried')
        if t['status']=='running':
            if r.get('run_id')!=t['owner']['run_id'] or timestamp(t['owner']['lease_expires_at'])>now:
                raise Rejected('Run mismatch or live lease')
            _close(t,now,'failed')
        elif t['status']!='failed': raise Rejected('Only operationally failed tasks may retry')
        elif not t.get('attempt_history') or r.get('run_id')!=t['attempt_history'][-1]['run_id']:
            raise Rejected('Terminal receipt does not match most recent failed attempt')
        if t['attempt']>s['limits']['retries']: raise Rejected('Retry budget exhausted')
        if s['mode']!='running' and t['kind']!='reconcile': raise Rejected('Approval hold forbids reactivating science')
        t['generation']+=1;t['status']='ready';t['owner']=None;s['attention'].pop(t['id'],None)
    else: raise Rejected('Unknown command')
    s['revision']+=1
    return s,effects
