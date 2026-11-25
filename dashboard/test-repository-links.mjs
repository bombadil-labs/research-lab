import assert from 'node:assert/strict';
import {validLink} from './repository-links.mjs';
const old = 'https://github.com/bombadil-labs/ym-frontier-lab';
const current = 'https://github.com/bombadil-labs/research-lab';
const suffix = '/blob/171a333a0c62e38063e47d9e3e367877dcf2deca/lab/report.md#scope';
assert.equal(validLink(old + suffix), current + suffix);
assert.equal(validLink(current + suffix), current + suffix);
assert.equal(validLink('https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/main/README.md'),
  'https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/main/README.md');
for (const invalid of [current + '-impostor', 'https://github.com.evil.test/bombadil-labs/research-lab',
  'http://github.com/bombadil-labs/research-lab', 'javascript:alert(1)',
  'https://github.com/someone/research-lab', 'https://user:pass@github.com/bombadil-labs/research-lab']) {
  assert.equal(validLink(invalid), null);
}
console.log('Repository links: 9 checks passed');
