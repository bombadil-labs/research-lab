"""Read-only external-effect debt, separate from scientific work and delivery.

No scheduler calls, inferred acknowledgements, payloads, prompts or credentials.
Age identifies an observation/reconciliation candidate, never permission to
repeat an ambiguous mutation or proof that a physical process has terminated.
"""
from collections import Counter
from datetime import datetime, timezone

from outbox_reconcile import TERMINAL


def _time(value):
    try:
        parsed=datetime.fromisoformat(value.replace('Z','+00:00'))
        return parsed.astimezone(timezone.utc) if parsed.tzinfo else None
    except (AttributeError,TypeError,ValueError,OverflowError):
        return None


def inspect(state, observed_at):
    engine=state.get('_engine') or {}
    stamp=_time(observed_at)
    entries={j.get('id'):j for j in engine.get('journal',[])}
    pending=[e for e in engine.get('outbox',[]) if e.get('status') not in TERMINAL]
    issues=[]
    cultivation=engine.get('cultivation') or {}
    effect=cultivation.get('pending_effect')
    if isinstance(effect,dict):
        created=_time(effect.get('created_at'))
        issues.append({
            'code':'cultivation-scheduler-effect-pending',
            'generation':effect.get('generation'),
            'effect_status':effect.get('status'),
            'age_seconds':int((stamp-created).total_seconds())
                if stamp and created and stamp>=created else None,
            'next_check':'read-exact-scheduler-before-replaying-prepared-effect',
            'delivery_verification':'unknown',
        })
    if cultivation.get('scheduler',{}).get('reconciliation_required'):
        issues.append({'code':'cultivation-scheduler-reconciliation-required',
                       'next_check':'front-desk-exact-configuration-readback'})
    for effect in pending:
        event=entries.get(effect.get('id','').rsplit(':',1)[0]) or {}
        accepted=engine.get('receipts',{}).get(event.get('id'),{})
        created=_time(event.get('recorded_at'))
        age=int((stamp-created).total_seconds()) if stamp and created and stamp>=created else None
        kind=effect.get('kind')
        if kind in {'ProjectFindingBundle','ProjectReview'}:
            check='retry-derived-projection-from-original-accepted-effect'
        elif kind in {'NotifyProposal','NotifyDelegatedSelection'}:
            check='inspect-original-notice-and-obsolescence-without-claiming-delivery'
        elif kind in {'SuspendRegisteredWorkers','ResumeGateSuspendedWorkers','ResumeUserPausedWorkers'}:
            check='read-exact-registered-schedulers-before-any-update'
        else:
            check='inspect-original-obligation-and-applicable-authority'
        issues.append({
            'code':'external-effect-unresolved' if accepted.get('status')=='accepted'
                   else 'external-effect-without-accepted-event',
            'effect_id':effect.get('id'), 'kind':kind,
            'effect_status':effect.get('status'), 'age_seconds':age,
            'next_check':check, 'delivery_verification':'unknown',
        })
    return {'schema':'lab-effect-audit-v1','observed_at':observed_at,
            'pending_effect_counts':dict(sorted(Counter(e.get('kind','unknown') for e in pending).items())),
            'issue_count':len(issues),'issues':issues[:64],
            'truncated':len(issues)>64,'observation_only':True}
