// Serve only the allowlisted reader assets, never source inputs or repository state.
import {readFileSync,copyFileSync,mkdirSync,rmSync,statSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=dirname(fileURLToPath(import.meta.url));
const data=JSON.parse(readFileSync(resolve(root,'data.json'),'utf8'));
if(data.schema!=='bombadil-observatory-v1')throw new Error('Waiting for the canonical observatory projection. Run dashboard/build-data.mjs from the repository root.');
for(const key of ['programs','tasks','feed','methods'])if(!Array.isArray(data[key]))throw new Error(`Missing projection ${key}`);
if(!Number.isFinite(data.meta?.revision)||!data.graph?.nodes||!data.graph?.edges)throw new Error('Incomplete canonical projection');
const forbidden=/^(lease_token|owner_token|principal_fingerprint|authorization|password|credentials|access_token|api_key|secret|journal|receipts)$/i;
function inspect(value){if(!value||typeof value!=='object')return;for(const [key,item]of Object.entries(value)){if(forbidden.test(key))throw new Error(`Forbidden field in display projection: ${key}`);inspect(item);}}
inspect(data);
const files=['index.html','mark.svg','observatory.css','atlas.css','app.mjs','atlas.mjs','view-model.mjs','data.json'];
const target=resolve(root,'dist');rmSync(target,{recursive:true,force:true});mkdirSync(target,{recursive:true});
for(const file of files)copyFileSync(resolve(root,file),resolve(target,file));
console.log(`Observatory static build: ${files.length} files, canonical revision ${data.meta.revision}, ${statSync(resolve(target,'data.json')).size} bytes of source-linked records.`);
