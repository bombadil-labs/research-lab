"""Host-verified context for exhaustion ideation, never research authorization.

The register lives on trusted main. Each new ideator pins one revision; recovery
keeps that revision. Proposal evidence is checked against hydrated, admitted
history, including independent review of any cited scientific result.
"""
from copy import deepcopy
from pathlib import PurePosixPath

from machine import ID, SHA, SCIENCE, digest, require, dt
from repository_identity import CANONICAL_REPOSITORY, is_lab_repository

REGISTRY_PATH = 'lab/factory/STANDING_QUESTIONS.json'
REGISTRY_SCHEMA = 'lab-standing-questions-v1'
CONTEXT_SCHEMA = 'lab-standing-question-context-v1'
PROPOSAL_SCHEMA = 'lab-standing-question-proposals-v1'
REVIEW_VERDICTS = {'correct-with-scope', 'approve-with-scope', 'narrow', 'fail', 'blocked'}


def text(value):
    return isinstance(value, str) and bool(value.strip())


def texts(value):
    return isinstance(value, list) and bool(value) and all(text(v) for v in value)


def valid_ref(ref):
    if not isinstance(ref, dict):
        return False
    path = ref.get('path')
    return (is_lab_repository(ref.get('repository'))
            and isinstance(ref.get('commit'), str) and SHA.fullmatch(ref['commit']) is not None
            and isinstance(path, str) and path.startswith('lab/')
            and '..' not in PurePosixPath(path).parts and '\\' not in path)


def validate_registry(document):
    require(isinstance(document, dict) and document.get('schema') == REGISTRY_SCHEMA,
            'Standing-question registry schema required')
    require(document.get('proposal_only') is True, 'Standing questions authorize proposals only')
    require(type(document.get('version')) is int and document['version'] > 0,
            'Standing-question registry version required')
    questions = document.get('questions')
    require(isinstance(questions, list) and len(questions) <= 64, 'Invalid standing-question register')
    seen = set()
    for question in questions:
        require(isinstance(question, dict), 'Standing question must be an object')
        qid = question.get('id')
        require(isinstance(qid, str) and ID.fullmatch(qid) and qid not in seen,
                'Standing questions need distinct stable IDs')
        seen.add(qid)
        require(question.get('status') in {'open', 'paused', 'resolved', 'retired'},
                'Invalid standing-question status')
        require(all(text(question.get(k)) for k in ('title', 'original_words', 'question')),
                'Standing question needs its original wording and ordinary-language question')
        require(texts(question.get('concepts')), 'Standing-question concept tags required')
        sources = question.get('sources', [])
        require(isinstance(sources, list) and all(valid_ref(ref) for ref in sources),
                'Standing-question sources must use immutable lab references')
    return document


def validate_context(context):
    require(isinstance(context, dict) and context.get('schema') == CONTEXT_SCHEMA,
            'Pinned standing-question context required')
    ref = context.get('registry_ref')
    require(valid_ref(ref) and ref['path'] == REGISTRY_PATH, 'Invalid standing-question registry pin')
    validate_registry({'schema': REGISTRY_SCHEMA, 'proposal_only': True,
                       'version': context.get('registry_version'), 'questions': context.get('questions')})
    require(context['questions'] and all(q['status'] == 'open' for q in context['questions']),
            'No open standing questions; wait for front-desk input')


def capture_context(api, control):
    path = control.get('on_exhaustion', {}).get('standing_questions_path')
    if path is None:
        return None  # Historical/pre-rollout admissions retain their old contract.
    require(path == REGISTRY_PATH, 'Unexpected standing-question registry path')
    commit = api.head('main')
    document, _ = api.json(commit, path)
    validate_registry(document)
    context = {'schema': CONTEXT_SCHEMA,
               'registry_ref': {'repository': CANONICAL_REPOSITORY, 'commit': commit, 'path': path},
               'registry_version': document['version'],
               'questions': [deepcopy(q) for q in document['questions'] if q['status'] == 'open']}
    from discovery_host import capture_context as capture_discoveries
    try:
        discoveries = capture_discoveries(api, commit, [q['id'] for q in context['questions']])
    except Exception as error:
        # External-feed availability must not hold the lab's ordinary
        # exhaustion gate hostage. Preserve the failure as unknown coverage,
        # never as evidence that the discovery backlog is empty.
        discoveries = {'schema': 'lab-discovery-context-v1', 'status': 'unavailable',
                       'proposal_only': True, 'candidates': [],
                       'reason': type(error).__name__ + ': ' + str(error)}
    if discoveries is not None:
        context['discovery_context'] = discoveries
    validate_context(context)
    return context


def independent_review(source, review, state=None):
    """Check exact reviewed evidence, retaining the explicit pre-migration link.

    Initial imported records can bind a review through both the source's
    review_task and the review task's target_commit before RESULT carried that
    field. Only missing metadata in the trusted pre-import snapshot qualifies;
    a conflicting field or any post-import review keeps the strict contract.
    """
    result_target = review.get('result', {}).get('target_commit')
    historical_binding = False
    anchor = (state or {}).get('_engine', {}).get('anchor', {})
    if ('target_commit' not in review.get('result', {})
        and source.get('result', {}).get('review_task') == review.get('id')
        and isinstance(anchor.get('blob'), str) and SHA.fullmatch(anchor['blob'])
        and isinstance(review.get('target_commit'), str) and SHA.fullmatch(review['target_commit'])):
        try:
            historical_binding = (dt(source['completed_at']) <= dt(review['completed_at'])
                                  < dt(anchor['imported_at']))
        except (KeyError, TypeError, ValueError):
            historical_binding = False
    source_authors = (set(source.get('authored_by', []))
                      | set(source.get('result', {}).get('contributors', []))
                      | set(source.get('contributor_exclusions', []))
                      | set(review.get('target_authors', [])))
    reviewers = set(review.get('authored_by', [])) | set(review.get('result', {}).get('contributors', []))
    return (source.get('kind') in SCIENCE and source.get('status') == 'completed'
            and review.get('kind') == 'review' and review.get('status') == 'completed'
            and review.get('target_task') == source['id']
            and review.get('target_commit') == source.get('result', {}).get('commit')
            and (result_target == review.get('target_commit') or historical_binding)
            and review.get('result', {}).get('scientific_verdict') in REVIEW_VERDICTS
            and bool(source_authors) and bool(reviewers) and not (source_authors & reviewers))


def verify_proposal(api, result, ideator, state):
    context = ideator.get('ideation_context')
    if context is None:
        return {}  # Do not change the contract of an already admitted ideator.
    validate_context(context)
    require(result.get('schema') == PROPOSAL_SCHEMA, 'Standing-question proposal schema required')
    require(result.get('standing_questions_ref') == context['registry_ref'],
            'Proposal must bind the ideator\'s original registry commit')
    synthesis = result.get('synthesis')
    require(isinstance(synthesis, dict) and text(synthesis.get('summary'))
            and text(synthesis.get('coverage')), 'Prior-work synthesis and coverage required')
    for key in ('positive_findings', 'negative_findings', 'remaining_gaps'):
        require(texts(synthesis.get(key)), 'Synthesis requires ' + key + ' (explicit none is valid)')
    evidence = synthesis.get('evidence')
    require(isinstance(evidence, list) and 0 < len(evidence) <= 128,
            'Source-pinned prior-work evidence required')
    tasks = {t['id']: t for t in state['tasks']}
    evidence_ids = set()
    for ref in evidence:
        require(isinstance(ref, dict) and isinstance(ref.get('task_id'), str),
                'Synthesis evidence needs a task ID')
        source = tasks.get(ref['task_id'])
        require(source and source.get('status') == 'completed'
                and source.get('kind') in SCIENCE | {'review', 'synthesis'},
                'Synthesis evidence must be an admitted completed finding, review or synthesis')
        artifact = source.get('result', {})
        require(isinstance(ref.get('commit'), str) and SHA.fullmatch(ref['commit'])
                and ref['commit'] == artifact.get('commit'), 'Synthesis evidence commit mismatch')
        require(text(ref.get('path')) and ref['path'] in [artifact.get(key) for key in
                ('report_path', 'result_path', 'bundle_path', 'methods_path')],
                'Synthesis evidence path is not part of the admitted artifact')
        if source['kind'] in SCIENCE:
            require(any(independent_review(source, r, state) for r in state['tasks']),
                    'Cited science needs its own exact-commit independent review')
        elif source['kind'] == 'review' and source.get('target_task'):
            target = tasks.get(source['target_task'])
            require(target and independent_review(target, source, state),
                    'Cited review must match its original independent target')
        content, _ = api.read(ref['commit'], ref['path'])
        require(text(content), 'Synthesis evidence file is missing')
        evidence_ids.add(ref['task_id'])
    open_ids = {q['id'] for q in context['questions']}
    options = result.get('options')
    require(isinstance(options, list) and 0 < len(options) <= 4, 'One to four proposal options required')
    for option in options:
        require(isinstance(option, dict), 'Proposal option must be an object')
        links = option.get('standing_question_ids')
        require(texts(links) and len(set(links)) == len(links) and set(links) <= open_ids,
                'Each option must serve an open standing question in the pinned register')
        require(all(text(option.get(key)) for key in
                    ('expected_insight', 'difference_from_prior_work', 'graph_contribution')),
                'Each option needs expected insight, difference from prior work and graph contribution')
        sources = option.get('evidence_task_ids')
        require(texts(sources) and set(sources) <= evidence_ids,
                'Each option must identify its verified prior-work basis')
    from discovery_host import verify_proposal_discoveries
    verify_proposal_discoveries(result, context, open_ids)
    return {'standing_context_hash': digest(context),
            'standing_questions_ref': deepcopy(context['registry_ref']),
            'standing_synthesis': deepcopy(synthesis)}
