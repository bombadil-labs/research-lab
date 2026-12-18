"""One authorized decomposition. No attempt reuse or scientific verdict."""
from machine import task, question, require, digest


def resolve(state, command, facts, enqueue):
    data = command['data']
    engine = state['_engine']
    parent = task(state, 'ENT26-A1')
    qid = 'ent26-hidden-distinctions'
    require(facts.control.get('enabled') and engine['mode'] == 'running' and
            facts.command_ref.get('branch') == 'main' and
            facts.user_decision.get('decision_ref') == 'director-chat:2026-12-17:Myk:research-lab-127',
            'Active lab and original front-desk decision required')
    require(parent['status'] == 'blocked' and parent.get('decomposition_requested') and
            parent['question_id'] == qid and parent['kind'] == 'research' and
            not parent.get('owner') and not parent.get('result') and
            not parent.get('winning_attempt_id') and digest(parent) == data.get('parent_digest'),
            'Blocked source changed')
    attempts = parent['attempts_v4']
    require(len(attempts) == 3 and all(a['state'] == 'fenced' for a in attempts) and
            [cp['commit'] for a in attempts for cp in a['checkpoints']] == [
                '641d91fb5069e6283254065ee94edc9022ee7dc7',
                '38085db8f5725216db2166ba5f90fdac3167c851',
                'a4d7f09cd8a18248f51de2344cdd05899a92de59'],
            'Expected three fenced attempts and exact checkpoint ancestry')
    q = question(state, qid)
    require(q['status'] == 'ready' and q['research_units_consumed'] == 0 and
            q['round'] == 1 and q['program_id'] == 'ENT26-observer-time',
            'Question held or budget changed')
    effects = [e for e in engine['outbox'] if e['id'] == 'W3-fence-ENT26-A1-r2319-20261217:0']
    require(len(effects) == 1 and effects[0]['kind'] == 'DecompositionNeeded' and
            effects[0]['payload']['task_id'] == parent['id'] and
            effects[0]['status'] == 'pending' and not effects[0].get('resolution_ref'),
            'No matching pending decomposition')
    planner = task(state, parent['parent_task_ids'][0])
    require(planner['status'] == 'completed' and planner['kind'] == 'plan' and
            planner['question_id'] == qid and planner['result']['commit'] == parent['packet_ref']['commit'],
            'Original plan required')
    child_id = 'ENT26-A1-closeout'
    child = {key: parent[key] for key in (
        'kind', 'question_id', 'round', 'origin', 'priority', 'resource_keys',
        'method_policy_version', 'parent_task_ids', 'parent_result_commits', 'packet_ref', 'stop')}
    child.update(id=child_id, dedupe_key=child_id,
                 lineage_reason='Bounded evidence closeout after ENT26-A1 decomposition. Preserve the frozen test.',
                 task=data['closeout'], success=data['success'])
    enqueue(planner, [child])
    new = task(state, child_id)
    new['authored_by'] = sorted({w for a in attempts for cp in a['checkpoints'] for w in cp['contributors']})
    new['contributor_exclusions'] = sorted({a['worker_id'] for a in attempts} | set(new['authored_by']))
    parent.update(status='cancelled', cancelled_by_decision=command['id'])
    effects[0].update(status='superseded', resolution_ref=command['id'])
    return {'decomposed': parent['id'], 'enqueued_task_ids': [child_id]}
