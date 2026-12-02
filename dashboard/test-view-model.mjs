import test from 'node:test';
import assert from 'node:assert/strict';
import {escapeHTML,safeURL,filterFeed,snapshotAge,parseRoute,safeStoredPins,statusLabel,statusTone,evidenceLinks,formatDate} from './view-model.mjs';
test('source-controlled content cannot become HTML or an executable URL',()=>{
  assert.equal(escapeHTML('<img src=x onerror="bad()">'), '&lt;img src=x onerror=&quot;bad()&quot;&gt;');
  for(const url of ['javascript:alert(1)','data:text/html,x','https://user:pass@example.com/',' https://example.com/','https://example.com/\n'])assert.equal(safeURL(url),'');
  assert.equal(safeURL('https://github.com/bombadil-labs/research-lab'),'https://github.com/bombadil-labs/research-lab');
});
test('visit filter uses actual result time and does not count undated records as new',()=>{
  const feed=[{id:'old',type:'review',at:'2026-11-30T10:00:00Z'},{id:'new',type:'review',at:'2026-12-01T10:00:00Z'},{id:'undated',type:'review',at:null},{id:'other',type:'plan',at:'2026-12-01T11:00:00Z'}];
  assert.deepEqual(filterFeed(feed,{type:'review',since:Date.parse('2026-12-01T00:00:00Z')}).map(x=>x.id),['new']);
  assert.deepEqual(filterFeed(feed).map(x=>x.id),['other','new','old','undated']);
});
test('missing freshness remains unknown and source time never becomes browser read time',()=>{assert.equal(snapshotAge(null,100),null);assert.equal(snapshotAge('bad',100),null);assert.equal(snapshotAge('1970-01-01T00:00:01Z',10000),9000);});
test('deep links preserve exact record IDs and unknown paths have a safe default',()=>{const id='method:test/a:b';assert.equal(parseRoute('#/atlas?focus='+encodeURIComponent(id)).params.get('focus'),id);assert.equal(parseRoute('#/unknown').view,'overview');});
test('local pins cannot import arbitrary object fields or unbounded records',()=>{assert.deepEqual(safeStoredPins([{kind:'method',id:'x',payload:'extra'},{kind:'admin',id:'bad'},null]),[{kind:'method',id:'x'}]);});
test('admission labels do not claim execution and evidence links are deduplicated',()=>{assert.equal(statusLabel('running'),'Admitted');assert.equal(evidenceLinks([{url:'https://example.com/a',label:'A'},{url:'https://example.com/a',label:'B'},{url:'javascript:x'}]).length,1);});

test('missing dates and negative review labels cannot imply completed evidence',()=>{for(const value of [null,undefined,'','invalid'])assert.equal(formatDate(value),'Not recorded');for(const value of ['unreviewed','not-reviewed','unknown','unsupported'])assert.equal(statusTone(value),'');assert.equal(statusTone('reviewed'),'sage');assert.equal(safeURL('https://example.com/?access_token=private'),'');});
