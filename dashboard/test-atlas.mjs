import test from 'node:test';
import assert from 'node:assert/strict';
import {indexAtlas, atlasNeighborhood} from './atlas.mjs';

test('unavailable endpoint records stay explicit and never become invented nodes', () => {
  const nodes = [{id: 'method:a', label: 'A method'}, {id: 'concept:b', label: 'A concept'}];
  const edges = [
    {id: 'valid', source: 'method:a', target: 'concept:b', relationship: 'indexed_by'},
    {id: 'missing-target', source: 'method:a', target: 'concept:absent'},
    {id: 'missing-source', source: 'method:absent', target: 'concept:b'},
  ];
  const index = indexAtlas(nodes, edges);
  assert.equal(index.nodes.length, 2);
  assert.deepEqual(index.edges.map(edge => edge.id), ['valid']);
  assert.deepEqual(index.unresolved.map(edge => edge.id), ['missing-target', 'missing-source']);
  assert.equal(index.byId.has('concept:absent'), false);
  assert.equal(atlasNeighborhood(index, 'method:a').relations.length, 1);
});

test('parallel and reverse-direction relationships retain their identities and evidence', () => {
  const evidence = [{url: 'https://github.com/bombadil-labs/research-lab/blob/0000000000000000000000000000000000000000/lab/report.md'}];
  const edges = [
    {id: 'requires', source: 'a', target: 'b', relationship: 'requires', directed: true, evidence},
    {id: 'analogy', source: 'a', target: 'b', relationship: 'analogy', directed: false, status: 'unassessed'},
    {id: 'constrains', source: 'b', target: 'a', relationship: 'constrains', directed: true, scope: 'Only the frozen finite domain'},
  ];
  const index = indexAtlas([{id: 'a'}, {id: 'b'}], edges);
  const view = atlasNeighborhood(index, 'a', 1);
  assert.equal(view.totalNeighbors, 1);
  assert.equal(view.edges.length, 3);
  assert.equal(view.relations.length, 3);
  const byId = new Map(view.edges.map(edge => [edge.id, edge]));
  assert.equal(byId.get('constrains').source, 'b');
  assert.equal(byId.get('constrains').target, 'a');
  assert.equal(byId.get('constrains').scope, 'Only the frozen finite domain');
  assert.equal(byId.get('constrains').directed, true);
  assert.equal(byId.get('requires').directed, true);
  assert.equal(byId.get('analogy').directed, false);
  assert.equal(byId.get('analogy').status, 'unassessed');
  assert.deepEqual(byId.get('requires').evidence, evidence);
});

test('a self relationship is listed once and survives a zero-neighbor view', () => {
  const index = indexAtlas([{id: 'self', type: 'MethodRevision'}, {id: 'other'}], [
    {id: 'loop', source: 'self', target: 'self', relationship: 'revises'},
    {id: 'outgoing', source: 'self', target: 'other', relationship: 'requires'},
  ]);
  const view = atlasNeighborhood(index, 'self', 0);
  assert.equal(index.adjacency.get('self').length, 2);
  assert.deepEqual(view.nodes.map(node => node.id), ['self']);
  assert.deepEqual(view.edges.map(edge => edge.id), ['loop']);
  assert.equal(view.relations.length, 2);
  assert.equal(view.totalNeighbors, 1);
});

test('bounded drawing does not truncate the inspectable relationship inventory', () => {
  const nodes = [{id: 'center', label: 'Center', type: 'Concept'}, ...Array.from({length: 40}, (_, i) => ({
    id: `method:${i}`, label: `Method ${String(i).padStart(2, '0')}`, type: 'MethodRevision',
  }))];
  const edges = nodes.slice(1).map(node => ({id: `edge:${node.id}`, source: node.id, target: 'center', relationship: 'indexed_by'}));
  const first = atlasNeighborhood(indexAtlas(nodes, edges), 'center', 6);
  const reordered = atlasNeighborhood(indexAtlas([...nodes].reverse(), [...edges].reverse()), 'center', 6);
  assert.equal(first.nodes.length, 7);
  assert.equal(first.totalNeighbors, 40);
  assert.equal(first.edges.length, 6);
  assert.equal(first.relations.length, 40);
  assert.deepEqual(first.nodes.map(node => node.id), reordered.nodes.map(node => node.id));
  assert.deepEqual(first.edges.map(edge => edge.id), reordered.edges.map(edge => edge.id));
  const shown = new Set(first.nodes.map(node => node.id));
  assert.ok(first.edges.every(edge => shown.has(edge.source) && shown.has(edge.target)));
});

test('a multiway assertion remains an intermediate record rather than inferred pairwise equivalence', () => {
  const nodes = [
    {id: 'method:a', type: 'MethodRevision'},
    {id: 'method:b', type: 'MethodRevision'},
    {id: 'constraint:c', type: 'RevealedConstraint'},
    {id: 'assertion:1', type: 'Assertion'},
  ];
  const edges = [
    {id: 'role:a', source: 'method:a', target: 'assertion:1', relationship: 'source_method'},
    {id: 'role:b', source: 'method:b', target: 'assertion:1', relationship: 'target_method'},
    {id: 'role:c', source: 'constraint:c', target: 'assertion:1', relationship: 'condition'},
  ];
  const view = atlasNeighborhood(indexAtlas(nodes, edges), 'method:a', 24);
  assert.deepEqual(view.nodes.map(node => node.id), ['method:a', 'assertion:1']);
  assert.deepEqual(view.edges.map(edge => edge.id), ['role:a']);
  assert.equal(view.totalNeighbors, 1);
  const assertion = atlasNeighborhood(indexAtlas(nodes, edges), 'assertion:1', 24);
  assert.equal(assertion.nodes.length, 4);
  assert.equal(assertion.edges.length, 3);
});

test('missing focus and empty input produce an explicit empty neighborhood', () => {
  assert.deepEqual(atlasNeighborhood(indexAtlas(), 'absent'), {nodes: [], edges: [], relations: [], totalNeighbors: 0});
  assert.deepEqual(atlasNeighborhood(indexAtlas([{id: 'present'}]), 'absent'), {nodes: [], edges: [], relations: [], totalNeighbors: 0});
});

test('indexing accepts normalized object endpoints without mutating supplied records', () => {
  const nodes = Object.freeze([Object.freeze({id: 'a'}), Object.freeze({id: 'b'})]);
  const source = Object.freeze({id: 'a'}), target = Object.freeze({id: 'b'});
  const edge = Object.freeze({id: 'e', source, target});
  const edges = Object.freeze([edge]);
  const index = indexAtlas(nodes, edges);
  assert.equal(index.edges[0].source, 'a');
  assert.equal(index.edges[0].target, 'b');
  assert.equal(index.edges[0].directed, undefined, 'endpoint order alone must not create a direction declaration');
  assert.equal(edge.source, source);
  assert.equal(edge.target, target);
});
