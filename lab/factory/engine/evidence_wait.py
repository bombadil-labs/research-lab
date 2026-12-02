"""Versioned planner evidence-wait substate. No source acquisition in reducer."""
from copy import deepcopy
from datetime import timedelta
from machine import require, task, admitted_question, dt, iso, digest, SHA
import re

POLICY = 'pinned-source-cache-v1'
SHA256 = re.compile(r'^[0-9a-f]{64}$')
REPO = re.compile(r'^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$')
SOURCE_FIELDS = {'repository','commit','path','sha256'}


def source_list(value):
    require(isinstance(value,list) and 0 < len(value) <= 8,
            'One to eight exact missing source pins required')
    result=[]
    for source in value:
        require(isinstance(source,dict) and set(source)==SOURCE_FIELDS,
                'Exact source identity and SHA256 required')
        require(isinstance(source['repository'],str) and REPO.fullmatch(source['repository'])
                and isinstance(source['commit'],str) and SHA.fullmatch(source['commit'])
                and isinstance(source['sha256'],str) and SHA256.fullmatch(source['sha256'])
                and isinstance(source['path'],str) and 0 < len(source['path']) <= 500
                and not source['path'].startswith('/') and '..' not in source['path'].split('/')
                and chr(92) not in source['path'],
                'Invalid pinned source identity')
        result.append(deepcopy(source))
    require(len({x['sha256'] for x in result})==len(result),'Duplicate source digest')
    return result


def verified_wait(t,c,p,f):
    require(f.control.get('planner_evidence_wait_policy')==POLICY,
            'Pinned source evidence wait policy not enabled')
    d=c['data']
    sources=source_list(d.get('missing_sources'))
    observed=(f.artifact or {}).get('evidence_wait') or {}
    partial=(f.artifact or {}).get('partial_planner_namespace') or {}
    require(observed.get('missing_sources')==sources
            and observed.get('observed_commit')==partial.get('observed_commit')
            and observed.get('blocker_report',{}).get('path')==d.get('blocker_report_path')
            and observed.get('blocker_report',{}).get('commit')==partial.get('observed_commit')
            and any(a.get('path')==d.get('blocker_report_path')
                    and a.get('sha')==observed['blocker_report'].get('blob_sha')
                    for a in partial.get('artifacts',[]))
            and observed.get('source_manifest',{}).get('commit')==(t.get('packet_ref') or {}).get('commit'),
            'Verified exact original-run report and source pins required')
    if p.role=='front_desk':
        require((f.user_decision or {}).get('evidence_command_hash')==digest(d),
                'Front desk must bind the exact evidence wait request')
    return {'schema':'lab-evidence-wait-v1','wait_id':c['id'],
            'task_id':t['id'],'source_worker_id':(t['owner'])['worker_id'],
            'source_run_id':t['owner']['run_id'],'source_generation':t['owner']['generation'],
            'missing_sources':sources,'blocker_report':deepcopy(observed['blocker_report']),
            'source_manifest':deepcopy(observed['source_manifest']),
            'started_at':f.now,'check_after':iso(dt(f.now)+timedelta(hours=6)),
            'meaning':'access-blocker-not-scientific-result'}


def resume(s,c,p,f):
    require(f.control.get('planner_evidence_wait_policy')==POLICY
            and f.control.get('enabled') is True
            and s['_engine'].get('mode')=='running'
            and p.role in {'worker','health','front_desk'}
            and (p.role!='worker' or p.worker in f.control.get('workers',{})),
            'Evidence resume requires enabled lab and registered recovery authority')
    require((s.get('approval_gate') or {}).get('status') not in
            {'paused','awaiting_approval','ideating'},'Hold blocks evidence resume')
    t=task(s,c.get('task_id')); d=c['data']; wait=t.get('evidence_wait') or {}
    require(t.get('kind') in {'plan','synthesis'} and t.get('status')=='blocked'
            and t.get('phase')=='waiting_for_evidence' and t.get('failure_kind')=='evidence'
            and t.get('owner') is None and not t.get('result') and not t.get('attempts_v4')
            and not any(w.get('current_task')==t['id'] for w in s['workers'].values()),
            'Exact unowned evidence wait required')
    require(d.get('wait_id')==wait.get('wait_id')
            and type(d.get('source_generation')) is int
            and d['source_generation']==t.get('generation'),
            'Stale evidence wait identity')
    admitted_question(s,t['question_id'],f)
    require(t.get('attempt',0)<=f.control['budgets']['max_execution_retries'],
            'Planner retry budget exhausted; front-desk assessment required')
    if p.role=='front_desk':
        decision=f.user_decision or {}
        require(decision.get('task_id')==t['id']
                and decision.get('evidence_command_hash')==digest(d),
                'Front desk must bind the exact evidence resume')
    observed=(f.artifact or {}).get('evidence_access') or {}
    require(observed.get('wait_id')==wait['wait_id']
            and observed.get('task_id')==t['id']
            and observed.get('generation')==t['generation']
            and observed.get('sources')==wait['missing_sources']
            and isinstance(observed.get('observed_commit'),str)
            and SHA.fullmatch(observed['observed_commit'])
            and isinstance(observed.get('cache_entries'),list)
            and len(observed['cache_entries'])==len(wait['missing_sources']),
            'Every exact source must have a host-verified readable cache entry')
    t.setdefault('evidence_wait_history',[]).append({**deepcopy(wait),
        'resolved_at':f.now,'resolution':deepcopy(observed),'resolved_by':p.worker})
    t.pop('evidence_wait');t.pop('failure_kind');t.pop('phase')
    t.update(status='ready',generation=t['generation']+1)
    return {'task_id':t['id'],'status':'ready','generation':t['generation'],
            'wait_id':wait['wait_id'],'source_count':len(wait['missing_sources']),
            'scope':'access available; no scientific verification asserted'}
