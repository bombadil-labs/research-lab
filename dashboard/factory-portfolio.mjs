import {execFileSync} from 'node:child_process';

// Only the curator's bounded, schema-checked queue contributes dynamic cards.
// It cannot override historical project ids or select another repository/branch.
export function workshopProjects(base) {
  let text;
  try {
    text = execFileSync('git', ['show', 'refs/remotes/origin/research/project-coordination:lab/factory/STATE.json'], {encoding:'utf8',timeout:15000,maxBuffer:1000000});
  } catch (e) {
    const msg = String(e.stderr || '');
    if (/does not exist|exists on disk|invalid object name|unknown revision/.test(msg)) return base;
    throw e;
  }
  const state = JSON.parse(text);
  if (state.schema !== 'research-factory-state-v1') throw Error('Invalid workshop state schema');
  if (!Array.isArray(state.dashboard_projects) || state.dashboard_projects.length > 40) throw Error('Invalid workshop card list');
  const ids = new Set(base.map(p => p.id));
  const cards = state.dashboard_projects.map(p => {
    if (!p || !/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(p.id) || ids.has(p.id)) throw Error('Duplicate/invalid workshop project id');
    ids.add(p.id);
    if (p.branch !== 'research/factory-work') throw Error('Unexpected workshop writer branch');
    if (!/^lab\/factory\/(?:questions|README)[a-zA-Z0-9/_.-]*\.md$/.test(p.brief) || p.brief.includes('..')) throw Error('Invalid workshop brief');
    for (const key of ['code','title','kind','status','question','gate']) {
      if (typeof p[key] !== 'string' || p[key].length > 1800) throw Error('Invalid workshop field '+key);
    }
    return {id:p.id, code:p.code, title:p.title, kind:p.kind, status:p.status, branch:p.branch, brief:p.brief, question:p.question, gate:p.gate, priority:Number.isFinite(p.priority)?p.priority:5};
  });
  return [...cards, ...base];
}
