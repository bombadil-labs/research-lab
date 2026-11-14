#!/usr/bin/env node
// Dashboard projection: reviewed portfolio, bounded workshop queue, immutable handoffs.
import {execFileSync} from "node:child_process";
import {readFileSync,writeFileSync} from "node:fs";
import {resolve} from "node:path";
import {workshopProjects} from "./factory-portfolio.mjs";
const ROOT=process.cwd();
const portfolio=JSON.parse(readFileSync(resolve(ROOT,"lab/projects/PORTFOLIO.json"),"utf8"));
const target=resolve(ROOT,"dashboard/data.json");
const parsedOld=JSON.parse(readFileSync(target,"utf8"));
const permittedStatus=new Set(["ready","active","working","paused","complete","completed","reviewed","blocked","stopped","failed"]);
function str(x,max=1200){return typeof x==="string"?x.slice(0,max):""}
function validLink(x){try{const u=new URL(x);return u.protocol==="https:" && u.hostname==="github.com" && /^\/(bombadil-labs\/ym-frontier-lab|yang-mills-group\/OpenAI-YM-20261028|rohanarun\/yang-mills-mass-gap-auto-research)(\/|$)/.test(u.pathname)?u.toString():null}catch{return null}}
function readBranch(branch,path){
 if(!/^research\/[a-z0-9-/]+$/.test(branch)) throw Error("Invalid branch "+branch);
 if(!/^lab\/projects\/[a-z0-9-/]+\/LATEST\.json$/.test(path)) throw Error("Invalid checkpoint path "+path);
 try{return JSON.parse(execFileSync("git",["show","refs/remotes/origin/"+branch+":"+path],{encoding:"utf8",timeout:15000,maxBuffer:1000000}))}
 catch(e){if((e.stderr||"").toString().includes("does not exist"))return null; console.error("Missing/invalid branch handoff",branch,path);return null}
}
const changes=[];
let coordination=null;
try {
  coordination=JSON.parse(execFileSync("git",["show","refs/remotes/origin/research/project-coordination:lab/projects/COORDINATION.json"],{encoding:"utf8",timeout:15000,maxBuffer:1000000}));
  if(coordination.schema!=="ym-coordination-v1") throw Error("Coordination schema mismatch");
  coordination={verdict:str(coordination.verdict,70),summary:str(coordination.summary,1500),next_priority:str(coordination.next_priority,700),updated_at:str(coordination.updated_at,60),synthesis_url:validLink(coordination.synthesis_url)};
} catch(e){console.warn("Coordinator handoff unavailable:",String(e.message).slice(0,100));coordination=null}
let review=null;
try {
  review=JSON.parse(execFileSync("git",["show","refs/remotes/origin/research/new-project-review:lab/reviews/LATEST.json"],{encoding:"utf8",timeout:15000,maxBuffer:1000000}));
  if(review.schema!=="ym-project-review-v1") throw Error("Reviewer handoff schema mismatch");
} catch(e) {console.warn("Reviewer handoff unavailable; mark unreviewed:",String(e.message).slice(0,100));review=null}
const projects=workshopProjects(portfolio.projects||[]).map(p=>{
 let latest=null;
 const raw=readBranch(p.branch,"lab/projects/"+p.id+"/LATEST.json");
 if(raw){
  if(raw.schema!=="ym-project-handoff-v1"||raw.project_id!==p.id)throw Error("Bad handoff identity for "+p.id);
  const status=str(raw.status,30).toLowerCase();
  if(!permittedStatus.has(status))throw Error("Invalid status "+status);
  latest={
   status, updated_at:str(raw.updated_at,60), headline:str(raw.headline,180),
   summary:str(raw.summary,2000), next_gate:str(raw.next_gate,900),
   evidence:str(raw.evidence,350), limitations:str(raw.limitations,750),
   checkpoint_url:validLink(raw.checkpoint_url),commit:str(raw.commit,50),
   findings:(Array.isArray(raw.findings)?raw.findings:[]).slice(0,6).map(f=>({
     title:str(f.title,200),summary:str(f.summary,650),type:str(f.type,40),
     url:validLink(f.url),date:str(f.date,60),label:str(f.label,90)
   }))
  };
  if(latest.updated_at && Number.isNaN(Date.parse(latest.updated_at)))throw Error("Bad handoff date for "+p.id);
  changes.push({id:p.id,updated_at:latest.updated_at});
 }
 const a=review?.assessments?.[p.id];
 let independent_review=null;
 if(a){
  const status=str(a.status,50).toLowerCase();
  if(!["pending","approve-with-scope","narrow","fail","blocked","not-reviewed"].includes(status))throw Error("Invalid review status for "+p.id);
  const matches=!!latest?.commit && a.target_commit===latest.commit;
  independent_review={status:matches?status:"pending",updated_at:str(a.updated_at||review.updated_at,60),verdict:matches?str(a.verdict,180):"Prior review does not cover current artifact",summary:matches?str(a.summary,1000):"A review exists for a different commit; the current result remains unreviewed.",narrative_verdict:matches?str(a.narrative_verdict,80):"",target_commit:str(a.target_commit,50),url:validLink(a.url)};
 }
 return {...p,latest,independent_review};
});
const latestProjectFindings=projects.flatMap(p=>(p.latest?.findings||[]).map(f=>({
 id:p.id+":"+f.title,type:f.type||"written",title:f.title,label:f.label||(p.code+" · "+(p.latest?.evidence||"Research update")),
 detail:f.summary,impact:f.summary,url:f.url||p.latest?.checkpoint_url,date:f.date||p.latest?.updated_at
})));
const data={...portfolio,projects,coordination,
 recent_findings:[...latestProjectFindings,...(portfolio.historical_findings||[])].sort((a,b)=>String(b.date||"").localeCompare(String(a.date||""))),
 evidence_updated_at:[portfolio.updated_at,...changes.map(c=>c.updated_at),review?.updated_at,coordination?.updated_at].filter(Boolean).sort().at(-1),
 pipeline:{kind:"git-branch-handoffs",mode:"GitHub Actions refresh on branch push, with periodic fallback",source:"Reviewed portfolio + bounded workshop queue + exact-commit project/review handoffs"}};
if(JSON.stringify(data)===JSON.stringify(parsedOld)){console.log("Dashboard unchanged; no data commit needed.");process.exit(0)}
writeFileSync(target,JSON.stringify(data,null,2)+"\n");
console.log("Dashboard updated:",projects.length,"projects,",data.recent_findings.length,"findings. Latest:",data.evidence_updated_at);
