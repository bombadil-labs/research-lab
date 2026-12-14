"""Small nonauthoritative, sanitized director projection from canonical state."""
from machine import dt
from collections import Counter

def clean(value,limit=220):
    return ' '.join(str(value or '').split()).replace('|','/').replace('<','&lt;').replace('>','&gt;')[:limit]

def render(state,coord,main,observed):
    tasks=state.get('tasks',[])
    qs={q['id']:q for q in state.get('questions',[])}
    active=[t for t in tasks if t.get('status') in {'ready','running','blocked','needs_recovery'}]
    reviews=[t for t in active if t.get('kind')=='review']
    byid={t['id']:t for t in tasks}
    def age(t):
        date=t.get('created_at') or byid.get(t.get('target_task'),{}).get('completed_at')
        try:return str(max(0,int((dt(observed)-dt(date)).total_seconds()/3600)))+'h'
        except (ValueError,TypeError,AttributeError):return 'unknown'
    def ref(t):
        r=t.get('result') or {}
        if r.get('commit') and r.get('report_path'):
            return '[report](https://github.com/bombadil-labs/research-lab/blob/'+r['commit']+'/'+r['report_path']+')'
        return 'exact record in POOL'
    lines=['# Research Lab · director briefing','',
        'Observed UTC: '+observed+'; trusted main: '+main+'; canonical revision: '+str(state.get('revision')),
        '[Pinned POOL](https://github.com/bombadil-labs/research-lab/blob/'+coord+'/lab/factory/POOL.json) · state updated '+str(state.get('updated_at')),
        'Mode: '+clean(state.get('_engine',{}).get('mode'))+'; approval gate: '+clean(state.get('approval_gate',{}).get('status')),
        '', '## Active portfolio and review debt',
        '| Task / question | Kind / status | Ambition / exact next obligation | Age (review) |',
        '|---|---|---|---|']
    for t in active[:24]:
        q=qs.get(t.get('question_id'),{})
        lines.append('| '+clean(t['id'])+' / '+clean(t.get('question_id'))+' | '+clean(t.get('kind'))+' / '+clean(t.get('status'))+' | '+clean(t.get('task') or q.get('domain') or 'Exact scoped review')+' | '+(age(t) if t in reviews else '—')+' |')
    lines+=['','## Recent accepted evidence (not novelty or human peer review)']
    done=sorted((t for t in tasks if t.get('status')=='completed' and t.get('kind') in {'research','discovery','review','synthesis'}),key=lambda t:t.get('completed_at',''),reverse=True)
    for t in done[:10]:
        r=t.get('result',{})
        lines.append('- '+clean(t['id'])+': '+clean(r.get('scientific_verdict'))+'; review '+clean(r.get('review_status'))+'; leverage '+clean(r.get('decision_leverage') or 'not recorded')+'; '+ref(t))
    gate=state.get('approval_gate') or {}
    lines+=['','## Pending proposals / opportunity', 'Gate: '+clean(gate.get('status'))]
    for o in gate.get('options',[])[:4]:
        lines.append('- '+clean(o.get('id'))+': '+clean(o.get('question'),300))
    effects=[x for x in state.get('_engine',{}).get('outbox',[]) if not x.get('resolution_ref') and x.get('status') not in {'verified','superseded','not-required'}]
    lines+=['','## Operational health and decisions', 'Active review debt: '+str(len(reviews))+'; unresolved effects: '+str(len(effects))+'.',
        'Task status counts: '+str(dict(Counter(t.get('status') for t in tasks)))+'.',
        'Completion counts are not scheduler-wake counts or measured intellectual progress. Scheduler time, idle wakes, coordination overhead and cross-lab transfers require actual observations; not inferred here.',
        'Explicit holds, unavailable evidence and unresolved recovery remain binding. No human decision is implied by a parallel delegated proposal gate.',
        'Cross-lab exchange: [protocol](https://github.com/bombadil-labs/research-lab/blob/main/ops/exchange/README.md). [Engineering director](https://github.com/bombadil-labs/engineering-lab/blob/main/ops/DIRECTOR.md).',
        'Portfolio targets 50/30/20 continuation/exploration/obstacles; classify from recorded work, not fabricated counters.']
    return '\n'.join(lines)+'\n'

def refresh(api):
    """Publish only the derived Markdown, via a non-force child of its source."""
    from datetime import datetime,timezone
    branch='research/project-coordination'
    coord=api.head(branch)
    main=api.head('main')
    state,_=api.json(coord,'lab/factory/POOL.json')
    if not state:
        raise ValueError('Director source unavailable')
    text=render(state,coord,main,datetime.now(timezone.utc).isoformat())
    parent=api.request('GET','git/commits/'+coord)
    tree=api.request('POST','git/trees',{'base_tree':parent['tree']['sha'],'tree':[
        {'path':'ops/DIRECTOR.md','mode':'100644','type':'blob','content':text}]})
    commit=api.request('POST','git/commits',{'message':'lab: refresh derived director briefing','tree':tree['sha'],'parents':[coord]})
    if api.head('main') != main or api.head(branch) != coord:
        raise RuntimeError('Director source moved before publication')
    result=api.request('PATCH','git/refs/heads/'+branch,{'sha':commit['sha'],'force':False})
    if result.get('object',{}).get('sha') != commit['sha']:
        raise RuntimeError('Director projection publication unconfirmed')
    observed,_=api.read(commit['sha'],'ops/DIRECTOR.md')
    if observed != text:
        raise RuntimeError('Director projection readback differs')
    return {'source':coord,'commit':commit['sha'],'revision':state.get('revision')}
