#!/usr/bin/env node
// Only produces the dashboard read model. Never writes canonical research state.
import {execFileSync} from 'node:child_process';
import {readFileSync,writeFileSync,renameSync,existsSync} from 'node:fs';
import {resolve,join} from 'node:path';
import {buildObservatory} from './observatory-data.mjs';
const root=process.cwd();
const git=(...args)=>execFileSync('git',args,{cwd:root,encoding:'utf8',timeout:20000,maxBuffer:32*1024*1024,stdio:['ignore','pipe','pipe']}).trim();
const sourcePaths=['dashboard/observatory-data.mjs','dashboard/build-data.mjs','lab/factory/CONTROL.json','lab/factory/ADMISSION.json','lab/factory/STANDING_QUESTIONS.json'];
let coordinationCommit,mainCommit,sourceTimestamp,readJson;
const fixtureIndex=process.argv.indexOf('--inputs');
if(fixtureIndex!==-1){
  // Explicit offline adapter for immutable snapshots obtained through a connector.
  const dir=resolve(process.argv[fixtureIndex+1]||'');
  const manifest=JSON.parse(readFileSync(join(dir,'snapshot.json'),'utf8'));
  ({coordinationCommit,mainCommit,sourceTimestamp}=manifest);
  readJson=async(commit,path)=>{
    validateRead(commit,path);
    const base=commit===coordinationCommit?join(dir,'coord'):commit===mainCommit?root:null;
    if(!base)throw new Error('Offline source commit is not in the snapshot manifest');
    const file=join(base,path);
    if(!existsSync(file))return null;
    return JSON.parse(readFileSync(file,'utf8'));
  };
}else{
  coordinationCommit=git('rev-parse','refs/remotes/origin/research/project-coordination');
  // The generated data commit must not become a new source input to itself.
  mainCommit=git('log','-1','--format=%H','HEAD','--',...sourcePaths);
  sourceTimestamp=git('show','-s','--format=%cI',coordinationCommit);
  readJson=async(commit,path)=>{
    validateRead(commit,path);
    try{return JSON.parse(git('show',`${commit}:${path}`));}
    catch(error){
      const diagnostic=String(error.stderr||'');
      if(/fatal: path .+ does not exist in /.test(diagnostic))return null;
      throw new Error(`Unable to read required projection source ${path}: ${error instanceof SyntaxError?'invalid JSON':'Git read failed'}`);
    }
  };
}
function validateRead(commit,path){
  if(!/^[a-f0-9]{40}$/.test(commit)||!/^lab\//.test(path)||path.split('/').includes('..')||/[\u0000-\u001f]/.test(path))throw new Error('Invalid immutable projection source');
}
validateRead(coordinationCommit,'lab/factory/POOL.json');validateRead(mainCommit,'lab/factory/CONTROL.json');
const payload=await buildObservatory({readJson,coordinationCommit,mainCommit,sourceTimestamp});
const content=JSON.stringify(payload,null,2)+'\n';
const target=resolve(root,'dashboard/data.json');
if(existsSync(target)&&readFileSync(target,'utf8')===content){console.log('Observatory unchanged; no data commit needed.');}
else{const pending=target+'.tmp';writeFileSync(pending,content);renameSync(pending,target);console.log(`Observatory revision ${payload.meta.revision}: ${payload.programs.length} programs, ${payload.methods.length} methods, ${payload.feed.length} recent results.`);}
