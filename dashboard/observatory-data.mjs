// Read-only, allowlisted projection of the canonical research record.
// It never imports the reducer or publishes commands, receipts or ownership credentials.
import { createHash } from 'node:crypto';

export const SCHEMA = 'bombadil-observatory-v1';
const REPOSITORY = 'bombadil-labs/research-lab';
const ROOT = `https://github.com/${REPOSITORY}`;
const TERMINAL = new Set(['completed', 'cancelled', 'superseded', 'stopped', 'failed']);
const BLOCKED = new Set(['blocked', 'needs_recovery', 'awaiting_evidence', 'evidence_wait', 'waiting_for_evidence', 'decomposition_requested']);
const SCIENCE = new Set(['research', 'discovery']);
const txt = (v, max = 6000) => typeof v === 'string' ? v.slice(0, max) : '';
const arr = v => Array.isArray(v) ? v : [];
const values = v => Array.isArray(v) ? v : v && typeof v === 'object' ? Object.values(v) : [];
const strings = v => arr(v).filter(x => typeof x === 'string').map(x => txt(x));
const finite = v => typeof v === 'number' && Number.isFinite(v) ? v : null;
const date = v => typeof v === 'string' && Number.isFinite(Date.parse(v)) ? v : null;
const unique = v => [...new Set(v.filter(Boolean))];
const humanize = v => txt(v).replace(/[-_]+/g, ' ').replace(/\b\w/g, c => c.toUpperCase());
const maxDate = v => v.map(date).filter(Boolean).sort().at(-1) ?? null;
const counts = (xs, key) => xs.reduce((out, x) => { const k = txt(key(x), 120) || 'unknown'; out[k] = (out[k] ?? 0) + 1; return out; }, {});
const activeAttempts = t => arr(t.attempts_v4).filter(a => ['active', 'running'].includes(a.state));
const taskOwner = t => typeof t.owner === 'string' ? txt(t.owner, 200) : txt(t.owner?.worker_id || t.owner?.worker || t.owner?.id, 200) || null;
function admissions(t) {
  if (TERMINAL.has(t.status)) return [];
  // An existing v4 attempt history is authoritative: a fenced attempt must not
  // be counted again through a legacy task owner or a stale running label.
  if (Array.isArray(t.attempts_v4)) return activeAttempts(t).map(a => ({ task: t, attempt: a, worker: txt(a.worker_id, 200) }));
  return t.status === 'running' ? [{ task: t, attempt: null, worker: taskOwner(t) }] : [];
}

export function canonicalJson(value) {
  if (Array.isArray(value)) return `[${value.map(canonicalJson).join(',')}]`;
  if (value && typeof value === 'object') return `{${Object.keys(value).sort().map(k => `${JSON.stringify(k)}:${canonicalJson(value[k])}`).join(',')}}`;
  return JSON.stringify(value);
}
export const digest = value => createHash('sha256').update(canonicalJson(value)).digest('hex');

export function safeUrl(value) {
  if (typeof value !== 'string') return null;
  try {
    const u = new URL(value);
    if (!['https:', 'http:'].includes(u.protocol) || u.username || u.password) return null;
    if ([...u.searchParams.keys()].some(k => /token|secret|password|credential|signature|api.?key|auth/i.test(k))) return null;
    return u.href;
  } catch { return null; }
}

export function evidenceRef(ref, label = '') {
  if (!ref || typeof ref !== 'object') return null;
  const repository = txt(ref.repository || REPOSITORY, 150);
  const commit = txt(ref.commit, 40);
  const path = txt(ref.path || ref.report_path || ref.result_path, 1200);
  if (!/^bombadil-labs\/(research-lab|ym-frontier-lab)$/.test(repository) || !/^[a-f0-9]{40}$/.test(commit) || !/^(lab|runs|docs|contributions)\//.test(path) || path.split('/').some(p => p === '..') || /[\u0000-\u001f]/.test(path)) return null;
  return { repository, commit, path, label: txt(label || ref.label || path.split('/').at(-1), 200), url: `${ROOT}/blob/${commit}/${path.split('/').map(encodeURIComponent).join('/')}` };
}
const refs = items => arr(items).map(x => evidenceRef(x)).filter(Boolean);
function artifact(ref) {
  if (!ref || typeof ref !== 'object') return null;
  const report = evidenceRef({ ...ref, path: ref.report_path || ref.path || ref.result_path }, 'Report');
  const result = ref.result_path ? evidenceRef({ ...ref, path: ref.result_path }, 'Result') : null;
  if (!report && !result) return null;
  return { commit: txt(ref.commit, 40), branch: txt(ref.branch, 100), report_url: report?.url ?? null, result_url: result?.url ?? null, evidence: [report, result].filter(Boolean) };
}
function checkDigest(document, label) {
  if (!document?.content_sha256) return;
  const { content_sha256, ...body } = document;
  if (digest(body) !== content_sha256) throw new Error(`${label} content digest mismatch`);
}
function required(value, label, test = v => v && typeof v === 'object') {
  if (!test(value)) throw new Error(`${label} is absent or invalid; refusing an empty projection`);
  return value;
}
function scopeText(scope) {
  if (typeof scope === 'string') return txt(scope);
  if (!scope || typeof scope !== 'object') return '';
  return Object.entries(scope).filter(([k]) => !/token|secret|password|credential/i.test(k)).map(([k, v]) => `${humanize(k)}: ${Array.isArray(v) ? v.join(', ') : typeof v === 'object' ? '[structured condition; see evidence]' : String(v)}`).join('; ');
}

const CONTRACT_FIELDS = ['schema', 'id', 'from', 'to', 'relation', 'requires', 'preserves', 'produces', 'forgets', 'loses', 'meaning', 'qualification', 'authority'];
function semanticContract(raw) {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) return null;
  let truncated = false;
  const clean = (value, depth = 0) => {
    if (value === null || typeof value === 'boolean') return value;
    if (typeof value === 'number') return finite(value);
    if (typeof value === 'string') { if (value.length > 6000) truncated = true; return txt(value); }
    if (depth >= 6) { truncated = true; return null; }
    if (Array.isArray(value)) {
      if (value.length > 128) truncated = true;
      return value.slice(0, 128).map(v => clean(v, depth + 1));
    }
    if (value && typeof value === 'object') {
      const entries = Object.entries(value).filter(([k]) => !/token|secret|password|credential|api.?key|authorization|__proto__|constructor|prototype/i.test(k));
      if (entries.length > 128) truncated = true;
      return Object.fromEntries(entries.slice(0, 128).map(([k, v]) => [txt(k, 200), clean(v, depth + 1)]));
    }
    return null;
  };
  const contract = Object.fromEntries(CONTRACT_FIELDS.filter(k => Object.hasOwn(raw, k)).map(k => [k, clean(raw[k])]));
  return Object.keys(contract).length ? { ...contract, ...(truncated ? { projection_truncated: true } : {}) } : null;
}

function normalizeAssessment(record) {
  const a = record.assessment ?? record;
  return { id: txt(record.id), verdict: txt(a.verdict, 100), scope: scopeText(a.scope), rationale: txt(a.rationale), independent: record.independence_verified === true, contributors: strings(record.origin?.contributors), evidence: refs(a.evidence), url: evidenceRef(record.origin?.artifact)?.url ?? null };
}

function normalizeMethod(record, uses) {
  const m = record.method ?? {};
  const matchingUses = uses.filter(u => u.use?.method_ref?.method_sha256 === record.definition_ref?.method_sha256 && u.use?.method_ref?.commit === record.definition_ref?.commit);
  return {
    id: txt(record.revision_id || record.id), method_id: txt(m.id), title: txt(m.title, 300), label: txt(m.title, 300), kind: txt(m.kind, 100), status: txt(record.review_state, 100) || 'unassessed',
    summary: txt(m.purpose), scope: scopeText(m.scope), procedure: txt(m.procedure, 12000), inputs: scopeText(m.inputs), outputs: scopeText(m.outputs),
    assumptions: strings(m.assumptions), limitations: strings(m.limitations), failure_modes: strings(m.failure_modes), concepts: strings(m.concepts), aliases: strings(m.aliases),
    preconditions: arr(m.preconditions).map(c => ({ key: txt(c.key, 200), meaning: txt(c.meaning), equals: ['boolean', 'number', 'string'].includes(typeof c.equals) ? c.equals : null })),
    evidence: refs(m.evidence), evidence_class: txt(m.evidence_level), definition: evidenceRef(record.definition_ref, 'Exact method definition'), url: evidenceRef(record.definition_ref)?.url ?? null,
    contributors: strings(record.origin?.contributors), task_id: txt(record.origin?.task_id), attribution: txt(record.origin?.attribution),
    assessments: arr(record.assessments).map(normalizeAssessment),
    uses: matchingUses.map(r => ({ id: txt(r.id), task_id: txt(r.origin?.task_id), mode: txt(r.use?.use_mode), outcome: txt(r.use?.outcome), rationale: txt(r.use?.rationale), scope: scopeText(r.use?.scope), seconds: finite(r.cost_totals?.seconds), preconditions: txt(r.precondition_check?.state), url: evidenceRef(r.origin?.artifact)?.url ?? null, evidence: refs(r.use?.evidence) })),
  };
}

function normalizeTask(t, taskMap) {
  const r = t.result ?? {};
  const a = artifact(r);
  const attempts = arr(t.attempts_v4);
  const active = activeAttempts(t);
  const admitted = admissions(t);
  const checkpointList = attempts.flatMap(a => arr(a.checkpoints));
  const recordedOwner = taskOwner(t);
  const owner = admitted.length ? admitted.find(a => a.worker === recordedOwner)?.worker || admitted[0].worker || null : recordedOwner;
  const review = [...taskMap.values()].find(x => x.kind === 'review' && x.status === 'completed' && x.target_task === t.id && x.target_commit === r.commit && (!x.result?.target_commit || x.result.target_commit === r.commit));
  const reviewArtifact = artifact(review?.result);
  // Compact terminal indexes deliberately omit some checkpoint details.
  const ck = t._archive && !t._hydrated ? null : checkpointList.length || finite(t.checkpoint_count) || 0;
  const admissionAt = maxDate([t.owner?.claimed_at, t.owner?.started_at, ...active.map(x => x.started_at)]);
  const evidenceWait = t.evidence_wait ?? t.evidence_waiting ?? {};
  return {
    id: txt(t.id), question_id: txt(t.question_id), title: txt(t.title || t.task || humanize(t.id), 500), kind: txt(t.kind, 80), status: admitted.length ? 'admitted' : t.status === 'running' ? 'no-active-admission' : txt(t.status, 80), canonical_status: txt(t.status, 80),
    owner, recorded_owner: recordedOwner, admitted_workers: unique(admitted.map(a => a.worker)), active_attempt_count: admitted.length, runtime: 'unknown', created_at: date(t.created_at), admitted_at: admitted.length ? admissionAt : null, completed_at: date(t.completed_at), progress_at: maxDate(admitted.length && active.length ? active.map(a => a.progress_at) : [t.progress_at, ...attempts.map(a => a.progress_at)]), checkpoint_count: ck,
    admitted_checkpoint_count: admitted.reduce((sum, a) => sum + (a.attempt ? arr(a.attempt.checkpoints).length : finite(t.checkpoint_count) || 0), 0),
    summary: txt(r.scientific_verdict || t.task || t.lineage_reason), verdict: txt(r.scientific_verdict), review_status: review ? txt(review.result?.scientific_verdict, 200) : SCIENCE.has(t.kind) ? 'unreviewed' : txt(r.review_status, 100) || 'unreviewed', recorded_review_status: txt(r.review_status, 100),
    contributors: unique([...strings(t.authored_by), ...strings(r.contributors), ...strings(t.original_design_contributors)]), evidence_class: txt(r.evidence_class, 500), no_continuation: typeof r.no_continuation === 'boolean' ? r.no_continuation : null,
    url: a?.report_url ?? a?.result_url ?? null, artifact: a, packet: evidenceRef(t.packet_ref, 'Frozen packet'),
    review: review ? { task_id: txt(review.id), target_commit: txt(review.target_commit, 40), status: txt(review.result?.scientific_verdict, 200), url: reviewArtifact?.report_url ?? reviewArtifact?.result_url ?? null } : null,
    blocker: txt(t.blocked_reason || t.failure_kind || t.recovery_reason || evidenceWait.reason), stop: txt(t.stop), success: txt(t.success),
    depends_on: strings(t.depends_on), parent_task_ids: strings(t.parent_task_ids), target_task: txt(t.target_task), target_commit: txt(t.target_commit, 40), priority: finite(t.priority), archived_detail: Boolean(t._archive && !t._hydrated),
  };
}

const niceProgram = id => humanize(id).replace(/^(\w+26)\b/, m => m.toUpperCase());
function normalizeProgram(q, tasks) {
  const own = tasks.filter(t => t.question_id === q.id);
  const ongoing = own.filter(t => !TERMINAL.has(t.canonical_status));
  const chronological = own.filter(t => t.completed_at).sort((a, b) => b.completed_at.localeCompare(a.completed_at));
  const last = chronological[0];
  const decisions = arr(q.decisions);
  const latestDecision = decisions.at(-1);
  const stopped = ['stopped', 'completed', 'closed'].includes(q.status);
  const label = q.title || q.question || niceProgram(q.program_id || q.id);
  const title = txt(label, 250).replace(/^[A-Z]+26\s+/, '');
  const code = txt(q.program_id || q.id).match(/^([A-Za-z]+26)\b/)?.[1]?.toUpperCase() ?? (q.id === 'graph-validation' ? 'GRAPH' : q.id.startsWith('ym-') ? 'YM' : 'LAB');
  const ready = ongoing.find(t => t.status === 'admitted') || ongoing.find(t => BLOCKED.has(t.canonical_status)) || ongoing.find(t => t.status === 'ready') || ongoing[0];
  const stages = [['plan', 'Plan'], ['research', 'Investigate'], ['review', 'Review'], ['synthesis', 'Synthesize']];
  return {
    id: txt(q.id), code, title, domain: txt(q.domain), status: txt(q.status), standing_project: q.standing_project === true,
    phase: stopped ? 'Closed' : ready ? `${humanize(ready.kind)} ${ready.status === 'admitted' ? 'admitted' : humanize(ready.status).toLowerCase()}` : humanize(q.status),
    summary: txt(last?.summary || q.domain), task_ids: own.map(t => t.id), active_tasks: ongoing.map(t => t.id),
    latest_at: maxDate([last?.completed_at, latestDecision?.at, ...ongoing.map(t => t.progress_at || t.created_at)]), latest_finding: last ? { title: last.title, summary: last.summary, url: last.url, at: last.completed_at, type: last.kind } : null,
    links: { packet: evidenceRef(q.program_packet_ref)?.url ?? null, synthesis: artifact(latestDecision?.artifact)?.report_url ?? chronological.find(t => t.kind === 'synthesis')?.url ?? null },
    milestones: stages.map(([kind, name]) => { const exact = own.filter(t => kind === 'research' ? SCIENCE.has(t.kind) : t.kind === kind); return { id: kind, label: name, state: exact.some(t => t.status === 'admitted') ? 'admitted' : exact.some(t => !TERMINAL.has(t.canonical_status)) ? 'pending' : exact.some(t => t.canonical_status === 'completed') ? 'recorded' : 'not-recorded' }; }),
    standing_question_ids: strings(q.standing_question_ids), units_consumed: finite(q.research_units_consumed), units_limit: finite(q.round_limit), decision: latestDecision ? { action: txt(latestDecision.action), at: date(latestDecision.at), url: artifact(latestDecision.artifact)?.report_url ?? null } : null,
  };
}

function normalizeGraph(raw, methods, programs) {
  const methodMap = new Map(methods.map(m => [m.id, m]));
  const programMap = new Map(programs.map(p => [p.id, p]));
  const nodes = arr(raw.nodes).map(n => {
    const m = methodMap.get(n.id), p = programMap.get(n.question_id);
    const a = n.assessment, u = n.use, r = n.record;
    const e = refs(n.evidence || a?.evidence || u?.evidence || r?.evidence);
    const source = evidenceRef(n.definition_ref || n.ref || n.artifact || n.origin?.artifact);
    let label = m?.title || n.label || arr(n.names)[0] || p?.title || r?.id || a?.method_ref?.method_id || u?.id || n.logical_id || n.question_id || n.ref?.path?.split('/').at(-1) || n.kind;
    if (n.kind === 'MethodAssessment') label = `${a?.method_ref?.method_id || 'Method'} assessment`;
    if (n.kind === 'Review') label = `Review · ${n.scientific_verdict || 'Recorded'}`;
    const summary = m?.summary || n.statement || a?.rationale || u?.rationale || r?.statement || r?.shift?.summary || p?.summary || n.scope;
    return {
      id: txt(n.id), type: txt(n.kind), kind: txt(n.kind), label: txt(label, 240), title: txt(label, 240),
      status: txt(m?.status || n.review_state || a?.verdict || u?.outcome || r?.status || n.status || n.epistemic_status || p?.status, 180) || 'recorded',
      summary: scopeText(summary), scope: scopeText(m?.scope || n.scope || a?.scope || u?.scope || r?.scope),
      url: m?.url || source?.url || e[0]?.url || null, evidence: m?.evidence || e,
      aliases: strings(n.aliases), concepts: m?.concepts || [], method_id: m?.method_id || null, question_id: txt(n.question_id),
      assumptions: m?.assumptions || strings(n.assumptions), limitations: m?.limitations || strings(n.limitations), evidence_class: txt(m?.evidence_class || n.evidence_level),
      ...(m ? { method: m } : {}),
      ...(a ? { assessment: normalizeAssessment(n) } : {}),
      ...(u ? { use: { mode: txt(u.use_mode), outcome: txt(u.outcome), seconds: finite(n.cost_totals?.seconds), preconditions: txt(n.precondition_check?.state) } } : {}),
    };
  });
  const known = new Set(nodes.map(n => n.id));
  const edges = [], dangling = [];
  for (const a of arr(raw.assertions)) {
    // Roles describe an assertion; their object insertion order is not a
    // mathematical direction. Sort for reproducibility and render undirected.
    const endpoints = Object.entries(a.roles || {}).flatMap(([role, ids]) => strings(ids).map(id => ({ role, id }))).sort((x, y) => x.role.localeCompare(y.role) || x.id.localeCompare(y.id));
    const absent = endpoints.filter(e => !known.has(e.id));
    if (absent.length) { dangling.push({ id: txt(a.id), missing: absent.map(x => x.id) }); continue; }
    const assertionArtifact = artifact(a.artifact);
    const evidence = [...new Map([...refs(a.evidence), ...arr(assertionArtifact?.evidence)].map(e => [`${e.commit}:${e.path}`, e])).values()];
    const common = { assertion_id: txt(a.id), type: txt(a.predicate), relationship: txt(a.relationship || a.predicate), label: humanize(a.predicate), directed: false, status: txt(a.status || a.epistemic_status) || 'recorded assertion', summary: txt(a.note || a.statement || a.scope), scope: scopeText(a.scope), evidence, roles: endpoints.map(e => ({ role: txt(e.role), id: e.id })), url: evidence[0]?.url ?? null, artifact: assertionArtifact, transport: semanticContract(a.transport), mapping: semanticContract(a.mapping), authority: txt(a.authority), qualification: scopeText(a.qualification), asserted_by: txt(a.asserted_by, 200), recorded_at: date(a.recorded_at), extraction: txt(a.extraction) };
    if (endpoints.length === 2) edges.push({ id: txt(a.id), source: endpoints[0].id, target: endpoints[1].id, source_role: endpoints[0].role, target_role: endpoints[1].role, ...common });
    else if (endpoints.length > 2) {
      // Multiway assertions remain explicit hyperedges, not a clique of implied claims.
      const id = `relation:${a.id}`;
      const contract = common.transport || common.mapping;
      const contractLabel = typeof contract?.from === 'string' && typeof contract?.to === 'string' ? `${humanize(contract.from)} → ${humanize(contract.to)}` : null;
      const label = contractLabel || common.label;
      const title = contractLabel && typeof contract.relation === 'string' ? `${contractLabel} · ${humanize(contract.relation)}` : label;
      // The label quotes explicit contract endpoints; incidence edges stay undirected.
      nodes.push({ ...common, id, type: 'Assertion', kind: 'Assertion', label, title }); known.add(id);
      for (const e of endpoints) edges.push({ ...common, id: `${a.id}:${e.role}:${e.id}`, source: e.id, target: id, source_role: e.role, target_role: 'assertion', type: 'assertion_role', relationship: e.role, label: humanize(e.role), assertion_type: txt(a.predicate) });
    }
  }
  return { nodes, edges, counts: { source_nodes: raw.nodes.length, source_assertions: arr(raw.assertions).length, nodes: nodes.length, edges: edges.length, dangling_assertions: dangling.length }, dangling, interpretation: 'Typed relationships preserve recorded roles and scope. Edges are undirected; source and target are layout endpoints, not inferred mathematical direction. Index links are retrieval aids, not mathematical equivalences. Layout has no scientific meaning.' };
}

function normalizeFrontier(standing, backlog, pool, mainCommit, coordCommit) {
  const rank = new Map(arr(backlog?.ranking).map(x => [x.id, x]));
  const leads = values(backlog?.items).map(r => {
    const c = r.current ?? {}, s = c.source ?? {}, first = c.first_test ?? {};
    return { id: txt(r.id), title: txt(s.title, 500), status: txt(c.disposition, 100) || 'unassessed', summary: txt(c.lab_inference), source_claim: txt(c.source_claim), prior_art: txt(c.prior_art_baseline), claim_status: txt(c.claim_status), primary_read: txt(s.primary_read), source_version: txt(s.version), url: safeUrl(s.url), evidence_url: evidenceRef(r.source_ref)?.url ?? null, observed_at: date(r.observed_at), published_at: date(s.published_at), concepts: strings(c.concepts), standing_question_ids: strings(c.standing_question_ids), first_test: { question: txt(first.question), test: txt(first.test), control: txt(first.control), falsifier: txt(first.falsifier), cost: txt(first.cost_estimate) }, readiness: txt(rank.get(r.id)?.readiness), rank: finite(rank.get(r.id)?.pareto_tier), authorized: false };
  }).sort((a, b) => (a.readiness === 'ready-to-scope' ? 0 : 1) - (b.readiness === 'ready-to-scope' ? 0 : 1) || (a.rank ?? 999) - (b.rank ?? 999) || a.id.localeCompare(b.id));
  return {
    standing_questions: arr(standing.questions).map(q => ({ id: txt(q.id), title: txt(q.title, 300), status: txt(q.status), summary: txt(q.question || q.original_words), concepts: strings(q.concepts), desired_learning: strings(q.desired_learning), constraints: strings(q.constraints), related_question_ids: strings(q.related_question_ids), evidence: refs(q.sources), url: evidenceRef({ commit: mainCommit, path: 'lab/factory/STANDING_QUESTIONS.json' })?.url ?? null })),
    proposals: values(pool._engine?.deferred_proposals).map(p => ({ id: txt(p.id || p.task_id || p.proposal_commit), title: txt(p.title || p.reason || p.task_id, 400), status: txt(p.status) || 'recorded', summary: txt(p.reason || p.selection_reason), url: artifact(p.artifact)?.report_url ?? evidenceRef(p.proposal_ref)?.url ?? null })),
    followons: values(pool._engine?.deferred_followons).map(f => ({ id: txt(f.option_id || f.option?.id || f.id), title: txt(f.title || f.option?.title || f.option_id || f.id), status: txt(f.status), prerequisite: txt(f.after_question_id), summary: txt(f.selection_reason || f.reason || f.option?.question || f.intent), proposal_commit: txt(f.proposal_commit, 40) })),
    leads, backlog_at: date(backlog?.updated_at), approval_gate: txt(pool.approval_gate?.status), authority: 'Literature leads and standing questions are proposal material; they do not authorize research.', url: evidenceRef({ commit: coordCommit, path: 'lab/factory/discovery/BACKLOG.json' })?.url ?? null,
  };
}

export function projectObservatory({ pool, methodsCatalog, graph, control, admission, standingQuestions, backlog = null, coordinationCommit, mainCommit, sourceTimestamp = null, generatedAt, maxFeed = 60, warnings = [] }) {
  required(pool, 'POOL', p => p && Number.isInteger(p.revision) && Array.isArray(p.tasks) && Array.isArray(p.questions));
  required(methodsCatalog, 'METHODS', m => m && Array.isArray(m.methods));
  required(graph, 'GRAPH', g => g && Array.isArray(g.nodes) && Array.isArray(g.assertions));
  required(control, 'CONTROL'); required(admission, 'ADMISSION'); required(standingQuestions, 'STANDING_QUESTIONS', s => Array.isArray(s?.questions));
  if (!/^[a-f0-9]{40}$/.test(coordinationCommit) || !/^[a-f0-9]{40}$/.test(mainCommit)) throw new Error('Source commits must be immutable 40-digit Git commits');
  checkDigest(methodsCatalog, 'METHODS'); checkDigest(graph, 'GRAPH');
  if (graph.methods_digest && methodsCatalog.content_sha256 && graph.methods_digest !== methodsCatalog.content_sha256) throw new Error('GRAPH and METHODS refer to different catalog versions');
  const taskMap = new Map(pool.tasks.map(t => [t.id, t]));
  const tasks = pool.tasks.map(t => normalizeTask(t, taskMap));
  const programs = pool.questions.map(q => normalizeProgram(q, tasks)).sort((a, b) => (['stopped', 'completed', 'fallow'].includes(a.status) ? 1 : 0) - (['stopped', 'completed', 'fallow'].includes(b.status) ? 1 : 0) || (b.latest_at || '').localeCompare(a.latest_at || '') || a.id.localeCompare(b.id));
  const methods = methodsCatalog.methods.map(m => normalizeMethod(m, arr(methodsCatalog.uses)));
  const normalizedGraph = normalizeGraph(graph, methods, programs);
  const programMap = new Map(programs.map(p => [p.id, p]));
  const feedAll = tasks.filter(t => t.canonical_status === 'completed' && t.url && t.completed_at && ['research', 'discovery', 'review', 'synthesis', 'plan', 'maintenance'].includes(t.kind)).map(t => {
    const p = programMap.get(t.question_id);
    return { id: `result:${t.id}:${t.artifact.commit}`, task_id: t.id, question_id: t.question_id, type: t.kind, title: p ? `${p.title} · ${humanize(t.kind)}` : t.title, task_title: t.title, summary: t.summary, status: t.status, verdict: t.verdict, at: t.completed_at, url: t.url, evidence_class: t.evidence_class, review_status: t.review_status, review: t.review, no_continuation: t.no_continuation };
  }).sort((a, b) => b.at.localeCompare(a.at) || a.id.localeCompare(b.id));
  const feed = feedAll.slice(0, maxFeed);
  const active = tasks.filter(t => t.status === 'admitted');
  const admittedAttempts = pool.tasks.flatMap(admissions);
  const budgets = control.budgets || {};
  const poolFor = a => {
    if (finite(budgets.max_running_maintenance_tasks) > 0 && a.worker === 'CURATOR' && a.task.kind === 'maintenance') return 'maintenance';
    const registration = pool.workers?.[a.worker];
    const grant = registration?.grant;
    const methodKeys = items => arr(items).map(m => canonicalJson({ commit: m.commit, path: m.path, method_id: m.method_id, method_sha256: m.method_sha256 })).sort();
    if (finite(budgets.max_running_visitor_tasks) > 0 && registration?.role === 'visitor' && a.task.kind === 'review' && grant?.task_id === a.task.id && grant.target_commit === a.task.target_commit && arr(a.task.target_methods).length && canonicalJson(methodKeys(grant.target_methods)) === canonicalJson(methodKeys(a.task.target_methods))) return 'visitor';
    return 'ordinary';
  };
  const pendingEffects = arr(pool._engine?.outbox).filter(e => !['verified', 'superseded', 'not-required'].includes(e.status));
  const workers = Object.entries(pool.workers || {}).map(([id, w]) => {
    const own = admittedAttempts.filter(a => a.worker === id), t = tasks.find(t => t.id === (own[0]?.task.id || w.current_task));
    return { id, role: txt(w.role) || (id === 'HEALTH' ? 'reconciliation' : 'research'), state: w.retired_at ? 'retired' : own.length ? 'admitted' : w.current_task ? 'no-active-admission' : 'unassigned', task_id: t?.id || txt(w.current_task) || null, runtime: 'unknown', progress_at: own.length ? maxDate(own.map(a => a.attempt?.progress_at || a.task.progress_at)) : t?.progress_at ?? null, checkpoint_count: own.length ? own.reduce((sum, a) => sum + (a.attempt ? arr(a.attempt.checkpoints).length : finite(a.task.checkpoint_count) || 0), 0) : null };
  });
  const cultivation = pool._engine?.cultivation;
  const methodUses = arr(methodsCatalog.uses);
  const recordedResults = tasks.filter(t => t.canonical_status === 'completed');
  // Administrative planning, scouting and maintenance timestamps must not imply new scientific evidence.
  const evidenceAt = maxDate(recordedResults.filter(t => ['research', 'discovery', 'review', 'synthesis'].includes(t.kind)).map(t => t.completed_at));
  const knownBlockers = tasks.filter(t => BLOCKED.has(t.canonical_status)).map(t => ({ id: t.id, title: t.title, summary: t.blocker || `Canonical task state: ${t.canonical_status}`, status: t.status, url: t.url || t.packet?.url || null }));
  const lastPass = arr(cultivation?.passes).at(-1);
  return {
    schema: SCHEMA,
    meta: {
      repository: REPOSITORY, coordination_commit: coordinationCommit, main_commit: mainCommit, revision: pool.revision,
      snapshot_at: date(sourceTimestamp) || date(pool.updated_at), state_updated_at: date(pool.updated_at), evidence_at: evidenceAt, last_result_at: maxDate(recordedResults.map(t => t.completed_at)),
      ...(generatedAt ? { generated_at: date(generatedAt) } : {}),
      feed_total: feedAll.length, feed_limit: maxFeed, feed_count: feed.length,
      sources: [ ['Canonical queue', coordinationCommit, 'lab/factory/POOL.json'], ['Method catalog', coordinationCommit, 'lab/factory/knowledge/METHODS.json'], ['Knowledge graph', coordinationCommit, 'lab/factory/knowledge/GRAPH.json'], ['Standing questions', mainCommit, 'lab/factory/STANDING_QUESTIONS.json'] ].map(([label, commit, path]) => evidenceRef({ commit, path }, label)),
      warnings: [...warnings, ...(backlog ? [] : ['Discovery backlog is unavailable; no empty-backlog claim is made.']), ...tasks.filter(t => t.status === 'no-active-admission').map(t => `Task ${t.id} is marked running but its v4 history has no active admission; no runtime or held slot is inferred.`), ...(normalizedGraph.dangling.length ? [`${normalizedGraph.dangling.length} graph assertions have unresolved endpoints and are excluded from the rendered network.`] : [])],
      freshness: { kind: 'immutable-snapshot', refresh: 'Existing GitHub push refresh with twice-hourly fallback; deployment can lag.', runtime: 'Unknown from admission alone' },
    },
    lab: {
      mode: txt(pool._engine?.mode) || 'unknown', enabled: control.enabled === true && admission.enabled === true,
      approval_gate: txt(pool.approval_gate?.status),
      counts: { programs_total: programs.length, programs_open: programs.filter(p => !['stopped', 'completed', 'closed', 'fallow'].includes(p.status) && !p.standing_project).length, tasks_total: tasks.length, tasks_ready: tasks.filter(t => t.status === 'ready').length, tasks_admitted: active.length, tasks_blocked: knownBlockers.length, tasks_completed: tasks.filter(t => t.canonical_status === 'completed').length, review_pending: tasks.filter(t => t.kind === 'review' && !TERMINAL.has(t.canonical_status)).length, accepted_checkpoints: active.reduce((s, t) => s + t.admitted_checkpoint_count, 0), pending_effects: pendingEffects.length },
      checkpoint_coverage: 'current-admissions',
      pools: { ordinary: { admitted: admittedAttempts.filter(a => poolFor(a) === 'ordinary').length, capacity: finite(budgets.max_running_tasks) }, scientific: { admitted: admittedAttempts.filter(a => SCIENCE.has(a.task.kind)).length, capacity: finite(budgets.max_concurrent_research_tasks) }, maintenance: { admitted: admittedAttempts.filter(a => poolFor(a) === 'maintenance').length, capacity: finite(budgets.max_running_maintenance_tasks) }, visitor: { admitted: admittedAttempts.filter(a => poolFor(a) === 'visitor').length, capacity: finite(budgets.max_running_visitor_tasks) } },
      workers, blockers: knownBlockers,
      effects: pendingEffects.map(e => ({ id: txt(e.id), kind: txt(e.kind), status: txt(e.status), summary: txt(e.payload?.reason || e.payload?.summary || e.payload?.task_id), task_id: txt(e.payload?.task_id) })),
      health: { status: txt(pool._engine?.health) || 'unknown', last_scan_at: date(pool.last_daily_scan) },
      execution_note: 'An admission is permission to work, not evidence of a live process. Accepted checkpoints and results are reported separately.',
    },
    programs, tasks, feed, methods, graph: normalizedGraph,
    frontier: normalizeFrontier(standingQuestions, backlog, pool, mainCommit, coordinationCommit),
    cultivation: cultivation ? {
      installed: true, enabled: cultivation.config?.enabled === true, mode: txt(cultivation.next_mode), scheduler_state: txt(cultivation.scheduler?.state), reconciliation_required: cultivation.scheduler?.reconciliation_required === true,
      passes: arr(cultivation.passes).length, methods: methods.length, assessments: arr(methodsCatalog.assessments).length, method_status_counts: counts(methods, m => m.status), recorded_uses: methodUses.length,
      use_mode_counts: counts(methodUses, u => u.use?.use_mode), use_outcome_counts: counts(methodUses, u => u.use?.outcome), uses_with_measured_cost: methodUses.filter(u => finite(u.cost_totals?.seconds) !== null).length,
      inventory_items: arr(cultivation.inventory?.items).length, next_pass_not_before: date(cultivation.next_pass_not_before), pending_effect: Boolean(cultivation.pending_effect),
      latest_pass: lastPass ? { task_id: txt(lastPass.task_id), mode: txt(lastPass.mode), outcome: txt(lastPass.outcome), useful: typeof lastPass.useful === 'boolean' ? lastPass.useful : null, remaining_eligible: finite(lastPass.remaining_eligible), url: artifact(lastPass.artifact)?.report_url ?? null } : null,
      interpretation: 'Recorded reuse and assessment are not a measured research speedup. Missing costs remain unknown.',
    } : { installed: false },
  };
}

export async function buildObservatory({ readJson, readText, coordinationCommit, mainCommit, sourceTimestamp = null, generatedAt, maxFeed = 60, hydrateRecent = 24 }) {
  if (typeof readJson !== 'function' && typeof readText !== 'function') throw new Error('An explicit readJson(commit, path) or readText(commit, path) adapter is required');
  const read = readJson || (async (commit, path) => { const text = await readText(commit, path); return text === null ? null : JSON.parse(text); });
  const [pool, methodsCatalog, graph, control, admission, standingQuestions, backlog] = await Promise.all([
    read(coordinationCommit, 'lab/factory/POOL.json'), read(coordinationCommit, 'lab/factory/knowledge/METHODS.json'), read(coordinationCommit, 'lab/factory/knowledge/GRAPH.json'),
    read(mainCommit, 'lab/factory/CONTROL.json'), read(mainCommit, 'lab/factory/ADMISSION.json'), read(mainCommit, 'lab/factory/STANDING_QUESTIONS.json'), read(coordinationCommit, 'lab/factory/discovery/BACKLOG.json'),
  ]);
  required(pool, 'POOL', p => Array.isArray(p?.tasks));
  const cloned = { ...pool, tasks: [...pool.tasks] };
  const recent = pool.tasks.filter(t => t._archive && t.completed_at).sort((a, b) => b.completed_at.localeCompare(a.completed_at)).slice(0, hydrateRecent);
  const segments = new Map();
  for (const task of recent) {
    const { bucket, index } = task._archive;
    const descriptor = pool._storage?.task_segments?.[String(bucket)];
    if (!descriptor?.path || !/^[a-f0-9]{64}$/.test(descriptor.sha256)) throw new Error(`Missing archive descriptor for task ${task.id}`);
    if (!segments.has(descriptor.path)) {
      const shard = await read(coordinationCommit, descriptor.path);
      if (!shard || digest(shard) !== descriptor.sha256) throw new Error(`Missing or corrupt task archive for bucket ${bucket}`);
      if (String(shard.bucket) !== String(bucket)) throw new Error(`Archive bucket identity mismatch for ${bucket}`);
      segments.set(descriptor.path, shard);
    }
    const full = segments.get(descriptor.path).records?.[String(index)];
    if (!full || full.id !== task.id || full.status !== task.status || full.result?.commit !== task.result?.commit) throw new Error(`Archive task identity mismatch for ${task.id}`);
    cloned.tasks[pool.tasks.indexOf(task)] = { ...full, _hydrated: true };
  }
  return projectObservatory({ pool: cloned, methodsCatalog, graph, control, admission, standingQuestions, backlog, coordinationCommit, mainCommit, sourceTimestamp, generatedAt, maxFeed });
}
