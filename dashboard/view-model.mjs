/** Presentation helpers. No state authority or scientific inference lives here. */
export const text = value => value == null ? '' : String(value);
export const escapeHTML = value => text(value).replace(/[&<>"']/g, char => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[char]));
export function safeURL(value) {
  if (typeof value !== 'string' || /[\u0000-\u0020\u007f]/.test(value)) return '';
  try { const url = new URL(value); const credentials = [...url.searchParams.keys()].some(key => /^(token|access_token|auth|authorization|key|api_key|secret|password)$/i.test(key)); return url.protocol === 'https:' && !url.username && !url.password && !credentials ? url.href : ''; } catch { return ''; }
}
export function human(value) { return text(value).replace(/([a-z])([A-Z])/g,'$1 $2').replace(/[_-]/g,' ').replace(/\b\w/g,c=>c.toUpperCase()); }
export function short(value, limit=180) { const s=text(value); return s.length>limit?s.slice(0,limit-1).trimEnd()+'…':s; }
export function statusLabel(value) { return ({running:'Admitted',unassigned:'No admission',ready:'Ready',review_pending:'Review / synthesis',completed:'Complete','supported-within-scope':'Supported within scope','needs-revision':'Needs revision','not-applicable':'Not applicable','not-reviewed':'Not reviewed','needs_recovery':'Needs recovery'})[value] || human(value||'Unknown'); }
export function statusTone(value) { const s=text(value).toLowerCase(); if(/unreviewed|not.reviewed|unknown|not.approved|unsupported/.test(s))return '';if(/blocked|recovery|revision|wait|pending/.test(s))return 'amber';if(/fail|reject/.test(s))return 'rose';if(/supported|reviewed|complete|approve/.test(s))return 'sage';if(/admitted|running|ready|research/.test(s))return 'ice';if(/candidate|propos|fallow/.test(s))return 'lilac';return ''; }
export function isOpen(program) { return !program.standing_project && !['completed','closed','stopped','cancelled','canceled','superseded','fallow','paused'].includes(program.status); }
export function filterFeed(feed, {type='all',since=null}={}) { return feed.filter(item=>(type==='all'||item.type===type)&&(since==null || (Number.isFinite(Date.parse(item.at)) && Date.parse(item.at)>since))).sort((a,b)=>(Date.parse(b.at)||0)-(Date.parse(a.at)||0)); }
export function snapshotAge(timestamp, now=Date.now()) { const at=Date.parse(timestamp); return Number.isFinite(at)?Math.max(0,now-at):null; }
export function parseRoute(hash) { const value=text(hash).replace(/^#\/?/,'');const [path,query='']=value.split('?');return {view:['overview','portfolio','atlas','frontier','operations'].includes(path)?path:'overview',params:new URLSearchParams(query)}; }
export function safeStoredPins(value) { if(!Array.isArray(value))return [];return value.filter(x=>x&&typeof x.id==='string'&&x.id.length<=500&&['program','method','task','finding','node','edge','lead','question'].includes(x.kind)).slice(0,100).map(x=>({kind:x.kind,id:x.id})); }
export function evidenceLinks(value) {
  const seen=new Set();const out=[];
  for(const item of Array.isArray(value)?value:[]){const url=safeURL(typeof item==='string'?item:item?.url);if(url&&!seen.has(url)){seen.add(url);out.push({url,label:text(item.label||item.title||item.path||'Source evidence'),commit:text(item.commit)});}}
  return out;
}

export function formatDate(value, full=false) { if(value==null||value==='')return 'Not recorded'; const date=new Date(value); return Number.isFinite(date.getTime())?new Intl.DateTimeFormat(undefined,full?{dateStyle:'medium',timeStyle:'short'}:{month:'short',day:'numeric'}).format(date):'Not recorded'; }
