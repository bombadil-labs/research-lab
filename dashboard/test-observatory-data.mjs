import test from 'node:test';
import assert from 'node:assert/strict';
import { buildObservatory, projectObservatory, digest, evidenceRef, safeUrl } from './observatory-data.mjs';

const COORD = 'a'.repeat(40), MAIN = 'b'.repeat(40), RESULT = 'c'.repeat(40), REVIEW = 'd'.repeat(40);
const ref = (commit = RESULT, path = 'lab/factory/work/T/run/REPORT.md') => ({ repository: 'bombadil-labs/research-lab', commit, path });
const result = { commit: RESULT, branch: 'research/factory-work', report_path: 'lab/factory/work/T/run/REPORT.md', result_path: 'lab/factory/work/T/run/RESULT.json', scientific_verdict: 'A bounded counterexample closes this hypothesis.', evidence_class: 'exact-finite-test', contributors: ['W1'], review_status: 'pending' };
function fixture() {
  const definition = { ...ref(), method_id: 'm', method_sha256: 'f'.repeat(64) };
  return {
    coordinationCommit: COORD, mainCommit: MAIN, sourceTimestamp: '2026-12-02T04:10:00Z',
    pool: { revision: 9, updated_at: '2026-12-02T04:09:00Z', questions: [{ id: 'an26-test', program_id: 'AN26-test', status: 'ready', domain: 'Exact finite model', research_units_consumed: 1 }], tasks: [{ id: 'T', question_id: 'an26-test', kind: 'research', status: 'completed', task: 'Can the proposed invariant survive?', completed_at: '2026-12-02T04:00:00Z', result }], workers: { W1: { current_task: null } }, _engine: { mode: 'running', outbox: [], deferred_proposals: [], deferred_followons: [] } },
    methodsCatalog: { schema: 'catalog', methods: [{ revision_id: 'method:m', definition_ref: definition, method: { id: 'm', title: 'Exact witness', purpose: 'Find a bounded witness.', scope: 'Declared finite model', assumptions: ['Model fixed'], limitations: ['No global theorem'], concepts: ['finite-state'], evidence: [ref()] }, review_state: 'unassessed', origin: { contributors: ['W1'], task_id: 'T' }, assessments: [] }], uses: [{ id: 'u', use: { method_ref: definition, use_mode: 'reference', outcome: 'useful-negative', evidence: [ref()] }, origin: { task_id: 'T' }, cost_totals: { seconds: null } }], assessments: [] },
    graph: { nodes: [{ id: 'method:m', kind: 'MethodRevision' }, { id: 'concept:c', kind: 'Concept', label: 'Closure' }, { id: 'question:q', kind: 'Question', question_id: 'an26-test' }], assertions: [{ id: 'a1', predicate: 'indexed_by', roles: { method: ['method:m'], concept: ['concept:c'] }, scope: 'Retrieval, not equivalence', evidence: [ref()] }, { id: 'a2', predicate: 'reported_in', roles: { claim: ['method:m'], artifact: ['concept:c'], question: ['question:q'] }, evidence: [ref()] }] },
    control: { enabled: true, budgets: { max_running_tasks: 3, max_concurrent_research_tasks: 2, max_running_maintenance_tasks: 1, max_running_visitor_tasks: 3 } }, admission: { enabled: true }, standingQuestions: { questions: [{ id: 'SQ', title: 'Why?', question: 'What survives?', status: 'open' }] }, backlog: { items: {}, ranking: [] },
  };
}

test('canonical state replaces stale summaries; source, evidence and build clocks stay distinct', () => {
  const f = fixture(); f.pool.status = 'ready'; f.pool.summary = 'OBSOLETE';
  const p = projectObservatory(f);
  assert.equal(p.lab.mode, 'running'); assert.equal(p.meta.snapshot_at, f.sourceTimestamp);
  assert.equal(p.meta.evidence_at, '2026-12-02T04:00:00Z'); assert.equal(p.meta.generated_at, undefined);
  assert.ok(!JSON.stringify(p).includes('OBSOLETE'));
  assert.deepEqual(p, projectObservatory(f));
});

test('admission is not runtime evidence, and budgets distinguish pools and scientific attempts', () => {
  const f = fixture(); f.pool.tasks.push({ id: 'R', kind: 'research', question_id: 'an26-test', status: 'running', owner: { worker_id: 'W2', token: 'PRIVATE_OWNER_TOKEN', lease_token: 'PRIVATE_LEASE' }, attempts_v4: [{ id: 'a', worker_id: 'W2', state: 'active', progress_at: '2026-12-02T04:05:00Z', checkpoints: [{ stage: 1 }] }] }); f.pool.workers.W2 = { current_task: 'R' };
  const p = projectObservatory(f), t = p.tasks.find(t => t.id === 'R');
  assert.equal(t.status, 'admitted'); assert.equal(t.runtime, 'unknown'); assert.equal(t.owner, 'W2');
  assert.equal(p.lab.counts.accepted_checkpoints, 1); assert.equal(p.lab.checkpoint_coverage, 'current-admissions');
  assert.equal(p.lab.pools.ordinary.admitted, 1); assert.equal(p.lab.pools.scientific.admitted, 1); assert.equal(p.lab.pools.maintenance.admitted, 0);
  assert.ok(!JSON.stringify(p).includes('PRIVATE_'));
});

test('v4 capacity counts each active admission and excludes fenced progress and checkpoints', () => {
  const f = fixture();
  f.pool.tasks.push({ id: 'R', kind: 'research', question_id: 'an26-test', status: 'running', owner: { worker_id: 'W1' }, attempts_v4: [
    { id: 'old', worker_id: 'W1', state: 'fenced', progress_at: '2026-12-02T05:00:00Z', checkpoints: [{ stage: 1 }, { stage: 2 }] },
    { id: 'a', worker_id: 'W2', state: 'active', progress_at: '2026-12-02T04:05:00Z', checkpoints: [{ stage: 1 }] },
    { id: 'b', worker_id: 'W3', state: 'running', progress_at: '2026-12-02T04:06:00Z', checkpoints: [{ stage: 1 }] },
  ] });
  f.pool.workers.W2 = { current_task: 'R' }; f.pool.workers.W3 = { current_task: 'R' };
  const p = projectObservatory(f), t = p.tasks.find(t => t.id === 'R');
  assert.equal(p.lab.counts.tasks_admitted, 1); assert.equal(p.lab.pools.ordinary.admitted, 2); assert.equal(p.lab.pools.scientific.admitted, 2);
  assert.deepEqual(t.admitted_workers, ['W2', 'W3']); assert.equal(t.active_attempt_count, 2); assert.equal(t.owner, 'W2'); assert.equal(t.recorded_owner, 'W1');
  assert.equal(t.progress_at, '2026-12-02T04:06:00Z'); assert.equal(t.checkpoint_count, 4); assert.equal(t.admitted_checkpoint_count, 2); assert.equal(p.lab.counts.accepted_checkpoints, 2);
  assert.equal(p.lab.workers.find(w => w.id === 'W2').checkpoint_count, 1); assert.equal(p.lab.workers.find(w => w.id === 'W3').runtime, 'unknown');
  f.pool.tasks.at(-1).attempts_v4.forEach(a => { a.state = 'fenced'; });
  const fenced = projectObservatory(f);
  assert.equal(fenced.lab.pools.ordinary.admitted, 0); assert.equal(fenced.lab.counts.tasks_admitted, 0); assert.equal(fenced.lab.counts.accepted_checkpoints, 0);
  assert.equal(fenced.tasks.at(-1).status, 'no-active-admission'); assert.equal(fenced.lab.workers.find(w => w.id === 'W2').state, 'no-active-admission');
  assert.ok(fenced.meta.warnings.some(w => w.includes('no active admission')));
});

test('separate pools require configured capacity and exact registered roles and grants', () => {
  const f = fixture(), targetMethods = [{ ...ref(), method_id: 'm', method_sha256: 'f'.repeat(64) }];
  const review = { id: 'V', kind: 'review', status: 'running', owner: { worker_id: 'VISITOR-real' }, target_commit: RESULT, target_methods: targetMethods };
  f.pool.tasks.push(review, { ...review, id: 'F', owner: { worker_id: 'VISITOR-name-only' } }, { id: 'M', kind: 'maintenance', status: 'running', owner: { worker_id: 'CURATOR' } });
  f.pool.workers['VISITOR-real'] = { role: 'visitor', current_task: 'V', grant: { task_id: 'V', target_commit: RESULT, target_methods: targetMethods } };
  f.pool.workers['VISITOR-name-only'] = { current_task: 'F' }; f.pool.workers.CURATOR = { role: 'maintenance', current_task: 'M' };
  const p = projectObservatory(f);
  assert.equal(p.lab.pools.visitor.admitted, 1); assert.equal(p.lab.pools.ordinary.admitted, 1); assert.equal(p.lab.pools.maintenance.admitted, 1);
  f.pool.workers['VISITOR-real'].grant.target_methods = [{ ...targetMethods[0], method_sha256: 'e'.repeat(64) }];
  assert.equal(projectObservatory(f).lab.pools.visitor.admitted, 0);
  delete f.control.budgets.max_running_visitor_tasks; delete f.control.budgets.max_running_maintenance_tasks;
  const legacy = projectObservatory(f); assert.equal(legacy.lab.pools.ordinary.admitted, 3); assert.equal(legacy.lab.pools.maintenance.admitted, 0); assert.equal(legacy.lab.pools.visitor.capacity, null);
});

test('explicit allowlist never exports ownership, scheduler credentials, raw journals or effect payloads', () => {
  const f = fixture(); f.pool._engine.receipts = { X: { lease_token: 'CANARY_SECRET' } }; f.pool._engine.journal = [{ password: 'CANARY_SECRET' }]; f.pool.workers.W1.credentials = 'CANARY_SECRET'; f.pool._engine.outbox = [{ id: 'E', kind: 'Reconcile', status: 'pending', payload: { token: 'CANARY_SECRET', arbitrary: 'CANARY_SECRET', task_id: 'T' } }]; f.control.api_key = 'CANARY_SECRET';
  const serialized = JSON.stringify(projectObservatory(f));
  assert.ok(!serialized.includes('CANARY_SECRET')); assert.ok(!serialized.includes('lease_token')); assert.ok(!serialized.includes('api_key'));
});

test('a review for a different commit never labels the current result independently reviewed', () => {
  const f = fixture(); f.pool.tasks[0].result = { ...result, review_status: 'correct-with-scope' }; f.pool.tasks.push({ id: 'Review', kind: 'review', status: 'completed', target_task: 'T', target_commit: 'e'.repeat(40), result: { ...result, commit: REVIEW, scientific_verdict: 'correct-with-scope', target_commit: 'e'.repeat(40) } });
  assert.equal(projectObservatory(f).tasks.find(t => t.id === 'T').review, null);
  assert.equal(projectObservatory(f).tasks.find(t => t.id === 'T').review_status, 'unreviewed');
  f.pool.tasks[1].target_commit = RESULT; f.pool.tasks[1].result.target_commit = RESULT;
  const p = projectObservatory(f); assert.equal(p.tasks[0].review.target_commit, RESULT); assert.equal(p.tasks[0].review_status, 'correct-with-scope');
});

test('a newer planning completion cannot masquerade as newer scientific evidence', () => {
  const f = fixture(); f.pool.tasks.push({ id: 'Plan', question_id: 'an26-test', kind: 'plan', status: 'completed', completed_at: '2026-12-02T04:09:00Z', result });
  const p = projectObservatory(f); assert.equal(p.meta.evidence_at, '2026-12-02T04:00:00Z'); assert.equal(p.meta.last_result_at, '2026-12-02T04:09:00Z');
});

test('multiway assertions preserve roles instead of inventing pairwise equivalence', () => {
  const g = projectObservatory(fixture()).graph;
  assert.equal(g.nodes.filter(n => n.type === 'Assertion').length, 1);
  assert.equal(g.edges.length, 4);
  assert.equal(g.edges.filter(e => e.type === 'assertion_role').length, 3);
  assert.ok(g.edges.filter(e => e.type === 'assertion_role').every(e => e.target === 'relation:a2'));
  assert.equal(g.edges[0].scope, 'Retrieval, not equivalence');
});

test('assertion role insertion order cannot imply direction, including hyperedge incidences', () => {
  const f = fixture(), g = projectObservatory(f).graph;
  assert.ok(g.edges.every(e => e.directed === false));
  assert.deepEqual(g.edges.find(e => e.id === 'a1').roles, [{ role: 'concept', id: 'concept:c' }, { role: 'method', id: 'method:m' }]);
  f.graph.assertions.forEach(a => { a.roles = Object.fromEntries(Object.entries(a.roles).reverse()); });
  assert.deepEqual(projectObservatory(f).graph, g);
});

test('transport losses, representation qualifications and exact reported provenance survive projection', () => {
  const f = fixture(), a = f.graph.assertions[1];
  a.predicate = 'transport_contract'; a.authority = 'advisory-only'; a.qualification = 'Within the declared operator domain.';
  a.transport = { schema: 'research-transport-contract-v1', id: 'restrict-late-window', from: 'full-signal', to: 'late-window', relation: 'lossy-summary', requires: { full_signal: true, nested: { safe_condition: ['fixed-domain'], lease_token: 'CANARY_SECRET' } }, preserves: ['operator_domain_fixed'], produces: { late_window_available: true }, forgets: ['full_signal', 'retarded_range', 'zero_past', 'arithmetic_coefficients'], meaning: 'Early arithmetic data can disappear.', unrelated_payload: 'CANARY_SECRET' };
  a.mapping = { from: 'law', to: 'matrix', relation: 'exact-representation', preserves: ['Declared Gram matrix'], loses: ['Other observable families'], meaning: 'Exact only within this source scope.', qualification: { boundary_terms: 'Required' } };
  a.artifact = ref(REVIEW, 'lab/factory/work/T/run/BUNDLE.json'); a.asserted_by = 'W1'; a.recorded_at = '2026-12-02T04:00:00Z'; a.extraction = 'worker-reported, not automatic verification'; delete a.evidence;
  const p = projectObservatory(f), node = p.graph.nodes.find(n => n.id === 'relation:a2'), edge = p.graph.edges.find(e => e.assertion_id === 'a2');
  assert.equal(node.transport.relation, 'lossy-summary'); assert.deepEqual(node.transport.forgets, a.transport.forgets);
  assert.deepEqual(node.transport.requires.nested, { safe_condition: ['fixed-domain'] }); assert.equal(node.transport.unrelated_payload, undefined);
  assert.deepEqual(node.mapping.loses, ['Other observable families']); assert.deepEqual(node.mapping.qualification, { boundary_terms: 'Required' });
  assert.deepEqual(edge.transport, node.transport); assert.deepEqual(edge.mapping, node.mapping); assert.equal(edge.authority, 'advisory-only'); assert.equal(node.qualification, a.qualification);
  assert.equal(node.artifact.commit, REVIEW); assert.equal(edge.evidence[0].commit, REVIEW); assert.equal(node.evidence[0].path, a.artifact.path); assert.equal(node.asserted_by, 'W1'); assert.equal(node.recorded_at, a.recorded_at); assert.equal(node.extraction, a.extraction);
  assert.ok(!JSON.stringify(p).includes('CANARY_SECRET'));
  a.transport.preserves = Array(130).fill('bounded-item');
  const bounded = projectObservatory(f).graph.nodes.find(n => n.id === 'relation:a2').transport;
  assert.equal(bounded.preserves.length, 128); assert.equal(bounded.projection_truncated, true);
});

test('unresolved graph endpoints are counted and excluded, not silently invented', () => {
  const f = fixture(); f.graph.assertions.push({ id: 'bad', predicate: 'same', roles: { a: ['missing'], b: ['method:m'] } });
  const p = projectObservatory(f); assert.equal(p.graph.counts.dangling_assertions, 1); assert.ok(!p.graph.nodes.some(n => n.id === 'missing')); assert.match(p.meta.warnings[0], /unresolved endpoints/);
});

test('unknown method costs and archived checkpoints stay unknown', () => {
  const f = fixture(); f.pool.tasks[0]._archive = { bucket: 0, index: 0 };
  const p = projectObservatory(f); assert.equal(p.methods[0].uses[0].seconds, null); assert.equal(p.tasks[0].checkpoint_count, null); assert.equal(p.methods[0].status, 'unassessed');
});

test('external URLs reject script schemes and credential-bearing URLs; evidence requires exact commits', () => {
  assert.equal(safeUrl('javascript:alert(1)'), null); assert.equal(safeUrl('https://example.test/?token=secret'), null); assert.equal(safeUrl('https://user:pass@example.test/'), null);
  assert.equal(evidenceRef(ref('main')), null); assert.equal(evidenceRef(ref(RESULT, 'lab/../secret')), null);
  assert.match(evidenceRef(ref(RESULT, 'lab/factory/T:1/REPORT.md')).url, /T%3A1/);
});

test('required inputs fail closed, optional absence is explicit, digests must agree', () => {
  const f = fixture(); assert.throws(() => projectObservatory({ ...f, pool: null }), /POOL is absent/);
  const p = projectObservatory({ ...f, backlog: null }); assert.equal(p.frontier.leads.length, 0); assert.match(p.meta.warnings[0], /unavailable/);
  assert.throws(() => projectObservatory({ ...f, methodsCatalog: { ...f.methodsCatalog, content_sha256: '0'.repeat(64) } }), /digest mismatch/);
  const methods = { ...f.methodsCatalog, content_sha256: digest(f.methodsCatalog) };
  assert.throws(() => projectObservatory({ ...f, methodsCatalog: methods, graph: { ...f.graph, methods_digest: '1'.repeat(64) } }), /different catalog versions/);
});

function adapterFixture(f, shard) {
  const map = new Map([
    [`${COORD}:lab/factory/POOL.json`, f.pool], [`${COORD}:lab/factory/knowledge/METHODS.json`, f.methodsCatalog], [`${COORD}:lab/factory/knowledge/GRAPH.json`, f.graph],
    [`${MAIN}:lab/factory/CONTROL.json`, f.control], [`${MAIN}:lab/factory/ADMISSION.json`, f.admission], [`${MAIN}:lab/factory/STANDING_QUESTIONS.json`, f.standingQuestions], [`${COORD}:lab/factory/discovery/BACKLOG.json`, f.backlog],
  ]);
  if (shard) map.set(`${COORD}:lab/factory/storage/task/${digest(shard)}.json`, shard);
  return map;
}
test('recent archived detail is read at the same immutable coordination commit and verified', async () => {
  const f = fixture(), full = { ...f.pool.tasks[0], task: 'Exact full archived question' };
  const shard = { schema: 'lab-task-segment-v1', bucket: 0, records: { 0: full } };
  const hash = digest(shard); f.pool.tasks[0] = { ...full, task: undefined, _archive: { bucket: 0, index: 0 } };
  f.pool._storage = { task_segments: { 0: { path: `lab/factory/storage/task/${hash}.json`, sha256: hash } } };
  const map = adapterFixture(f, shard), reads = [];
  const p = await buildObservatory({ ...f, readJson: (commit, path) => { reads.push([commit, path]); return map.get(`${commit}:${path}`); } });
  assert.equal(p.tasks[0].title, 'Exact full archived question'); assert.ok(reads.filter(([,p]) => p.includes('/storage/')).every(([commit]) => commit === COORD));
  const broken = { ...shard, records: { 0: { ...full, id: 'OTHER' } } }; map.set(`${COORD}:lab/factory/storage/task/${hash}.json`, broken);
  await assert.rejects(buildObservatory({ ...f, readJson: (commit, path) => map.get(`${commit}:${path}`) }), /corrupt task archive/);
});

test('authentication and malformed JSON failures propagate instead of yielding a false empty dashboard', async () => {
  const f = fixture();
  await assert.rejects(buildObservatory({ ...f, readJson: () => { throw new Error('HTTP 403 access blocked'); } }), /HTTP 403/);
  await assert.rejects(buildObservatory({ ...f, readText: () => '{truncated' }), SyntaxError);
});
