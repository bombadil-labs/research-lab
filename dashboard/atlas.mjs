/* A read-only, bounded view of recorded graph relationships. No implied edges. */
const SVG = 'http://www.w3.org/2000/svg';
let instanceNumber = 0;
const str = value => value == null ? '' : String(value);
const label = node => str(node?.label || node?.title || node?.name || node?.id);
const type = node => str(node?.type || node?.kind || 'Record');
const human = value => str(value).replace(/([a-z])([A-Z])/g, '$1 $2').replace(/[_-]/g, ' ');
const compare = (a, b) => label(a).localeCompare(label(b)) || str(a.id).localeCompare(str(b.id));
const endpoint = value => typeof value === 'object' && value ? str(value.id) : str(value);

/** Index only supplied records. Dangling references remain counted, never invented. */
export function indexAtlas(nodes = [], edges = []) {
  const byId = new Map();
  for (const node of nodes) if (node && node.id != null && !byId.has(str(node.id))) byId.set(str(node.id), node);
  const adjacency = new Map([...byId.keys()].map(id => [id, []]));
  const accepted = [], unresolved = [];
  edges.forEach((edge, i) => {
    if (!edge || typeof edge !== 'object') return;
    const normalized = {...edge, id: str(edge.id || `recorded-edge-${i}`), source: endpoint(edge.source), target: endpoint(edge.target)};
    if (!byId.has(normalized.source) || !byId.has(normalized.target)) { unresolved.push(normalized); return; }
    accepted.push(normalized);
    adjacency.get(normalized.source).push(normalized);
    if (normalized.source !== normalized.target) adjacency.get(normalized.target).push(normalized);
  });
  return {nodes: [...byId.values()].sort(compare), edges: accepted, byId, adjacency, unresolved};
}

/** A deterministic one-hop neighborhood, retaining every parallel edge in its list. */
export function atlasNeighborhood(index, focusId, limit = 12) {
  const id = str(focusId), center = index.byId.get(id);
  if (!center) return {nodes: [], edges: [], relations: [], totalNeighbors: 0};
  const relations = [...(index.adjacency.get(id) || [])].sort((a, b) => str(a.relationship || a.type).localeCompare(str(b.relationship || b.type)) || a.id.localeCompare(b.id));
  const adjacent = [...new Set(relations.flatMap(edge => [edge.source, edge.target]))].filter(other => other !== id).map(other => index.byId.get(other)).sort((a, b) => type(a).localeCompare(type(b)) || compare(a, b));
  const selected = new Set([id, ...adjacent.slice(0, Math.max(0, Math.floor(limit))).map(node => str(node.id))]);
  return {nodes: [center, ...adjacent.filter(node => selected.has(str(node.id)))], edges: relations.filter(edge => selected.has(edge.source) && selected.has(edge.target)), relations, totalNeighbors: adjacent.length};
}

function el(tag, className, text) {
  const item = document.createElement(tag);
  if (className) item.className = className;
  if (text != null) item.textContent = str(text);
  return item;
}
function svgEl(tag, attrs = {}, text) {
  const item = document.createElementNS(SVG, tag);
  for (const [key, value] of Object.entries(attrs)) item.setAttribute(key, str(value));
  if (text != null) item.textContent = str(text);
  return item;
}
function button(text, action, className = '') {
  const item = el('button', `atlas-button ${className}`.trim(), text);
  item.type = 'button';
  item.addEventListener('click', action);
  return item;
}
function short(value, max) { const text = str(value); return text.length > max ? text.slice(0, max - 1).trimEnd() + '…' : text; }
function wrapLabel(value, width) {
  const words = str(value).split(/\s+/).flatMap(word => word.length > width ? word.match(new RegExp(`.{1,${width}}`, 'gu')) || [] : [word]);
  const lines = [''];
  for (const word of words) {
    const i = lines.length - 1;
    if ((lines[i] + ' ' + word).trim().length > width && lines[i] && lines.length < 2) lines.push(word);
    else lines[i] += (lines[i] ? ' ' : '') + word;
  }
  return lines.map(line => short(line, width + 2));
}
function tone(node) {
  const value = type(node).toLowerCase();
  if (/constraint|unresolved/.test(value)) return 'amber';
  if (/question|assertion|hypothesis/.test(value)) return 'violet';
  if (/concept|algorithm/.test(value)) return 'blue';
  if (/method|review/.test(value)) return 'sage';
  return 'slate';
}

/**
 * Mount the explorer. onSelect receives {kind:'node'|'edge', item, neighbors:[]}.
 * Search covers the entire inventory; the drawing shows only recorded one-hop links.
 */
export function mountAtlas(container, {nodes = [], edges = [], onSelect = () => {}, initialFocus, compact = false} = {}) {
  if (!container || typeof container.replaceChildren !== 'function') throw new TypeError('Atlas requires a DOM container.');
  const index = indexAtlas(nodes, edges);
  const uid = `atlas-${++instanceNumber}`;
  const preferred = index.nodes.filter(node => /^(MethodRevision|Concept|Question)$/i.test(type(node)));
  const start = [...(preferred.length ? preferred : index.nodes)].sort((a, b) => (index.adjacency.get(str(b.id))?.length || 0) - (index.adjacency.get(str(a.id))?.length || 0) || compare(a, b))[0];
  const state = {focus: index.byId.has(str(initialFocus)) ? str(initialFocus) : str(start?.id), query: '', filter: '', listLimit: 24, relationLimit: 12, neighborLimit: 12, width: 800, height: 540, zoom: 1, x: 0, y: 0, pan: false, destroyed: false};
  let resizeFrame = 0, drag = null, selectedEdge = null;
  const root = el('section', `atlas-explorer${compact ? ' atlas-compact' : ''}`);
  root.setAttribute('aria-label', 'Explore the recorded research graph');
  const controls = el('div', 'atlas-controls');
  const searchLabel = el('label', 'atlas-search');
  searchLabel.htmlFor = `${uid}-search`;
  searchLabel.append(el('span', 'atlas-label', 'Find a connection'));
  const input = el('input', 'atlas-input');
  input.id = `${uid}-search`; input.type = 'search'; input.placeholder = 'Search methods, concepts, questions…';
  input.autocomplete = 'off'; input.spellcheck = false;
  searchLabel.append(input);
  const filterLabel = el('label', 'atlas-filter');
  filterLabel.htmlFor = `${uid}-type`; filterLabel.append(el('span', 'atlas-label', 'Record type'));
  const filter = el('select', 'atlas-select'); filter.id = `${uid}-type`;
  const allOption = el('option', '', 'All record types'); allOption.value = ''; filter.append(allOption);
  for (const value of [...new Set(index.nodes.map(type))].sort()) { const option = el('option', '', human(value)); option.value = value; filter.append(option); }
  filterLabel.append(filter); controls.append(searchLabel, filterLabel);
  const layout = el('div', 'atlas-layout');
  const mapPanel = el('div', 'atlas-map-panel');
  const focusLine = el('div', 'atlas-focus-line');
  const focusLabel = el('div', 'atlas-focus-label');
  const focusMeta = el('span', 'atlas-label', 'Focused neighborhood');
  const focusTitle = el('strong', 'atlas-focus-title');
  focusLabel.append(focusMeta, focusTitle);
  const inspect = button('Inspect record', () => selectNode(state.focus, false), 'atlas-inspect');
  focusLine.append(focusLabel, inspect);
  const surface = el('div', 'atlas-surface');
  const graph = svgEl('svg', {'aria-label': 'Recorded graph neighborhood. Use the node list to navigate without the diagram.', role: 'group', tabindex: '0', viewBox: '0 0 800 540'});
  const graphDescription = svgEl('desc', {}, 'Select a node to explore its immediate relationships. Lines connect recorded roles; arrows appear only when direction is explicitly supplied. A line does not establish equivalence. Use zoom buttons or Control and scroll.');
  const defs = svgEl('defs');
  const marker = svgEl('marker', {id: `${uid}-arrow`, markerWidth: '7', markerHeight: '7', refX: '6', refY: '3.5', orient: 'auto', markerUnits: 'userSpaceOnUse'});
  marker.append(svgEl('path', {d: 'M0,0 L7,3.5 L0,7 Z', fill: '#839da4'})); defs.append(marker);
  const scene = svgEl('g', {class: 'atlas-scene'});
  graph.append(graphDescription, defs, scene);
  const emptyMap = el('p', 'atlas-map-empty', 'No graph records are available in this snapshot.'); emptyMap.hidden = true;
  surface.append(graph, emptyMap);
  const mapTools = el('div', 'atlas-map-tools');
  const zoomOut = button('−', () => zoomAt(state.zoom / 1.25), 'atlas-zoom'); zoomOut.setAttribute('aria-label', 'Zoom out');
  const zoomIn = button('+', () => zoomAt(state.zoom * 1.25), 'atlas-zoom'); zoomIn.setAttribute('aria-label', 'Zoom in');
  const zoomValue = el('span', 'atlas-zoom-value', '100%'); zoomValue.setAttribute('aria-hidden', 'true');
  const reset = button('Reset view', resetView);
  const pan = button('Pan map', () => { state.pan = !state.pan; pan.setAttribute('aria-pressed', str(state.pan)); surface.classList.toggle('atlas-pan-active', state.pan); }); pan.setAttribute('aria-pressed', 'false');
  const limitLabel = el('label', 'atlas-neighbor-limit'); limitLabel.htmlFor = `${uid}-limit`; limitLabel.append(el('span', '', 'Neighbors'));
  const limit = el('select', 'atlas-select'); limit.id = `${uid}-limit`;
  for (const n of [6, 12, 24]) { const option = el('option', '', n); option.value = str(n); limit.append(option); } limit.value = '12'; limitLabel.append(limit);
  mapTools.append(zoomOut, zoomValue, zoomIn, reset, pan, limitLabel);
  const mapStatus = el('p', 'atlas-map-status'); mapStatus.setAttribute('aria-live', 'polite');
  const legend = el('div', 'atlas-legend');
  for (const [name, color] of [['Methods / reviews', 'sage'], ['Concepts / algorithms', 'blue'], ['Questions / assertions', 'violet'], ['Constraints / unresolved', 'amber']]) { const item = el('span', '', name); item.prepend(el('i', `atlas-key atlas-${color}`)); legend.append(item); }
  mapPanel.append(focusLine, surface, mapTools, mapStatus, legend);
  const inventory = el('aside', 'atlas-inventory'); inventory.setAttribute('aria-label', 'Searchable graph records');
  const inventoryHead = el('div', 'atlas-inventory-head');
  inventoryHead.append(el('h3', '', 'Records'));
  const matchCount = el('span', 'atlas-match-count'); inventoryHead.append(matchCount);
  const nodeList = el('ul', 'atlas-node-list');
  const moreNodes = button('Show more records', () => { state.listLimit += 24; renderInventory(); }, 'atlas-more');
  inventory.append(inventoryHead, nodeList, moreNodes);
  layout.append(mapPanel, inventory);
  const relationsSection = el('section', 'atlas-relations');
  const relationHead = el('div', 'atlas-relation-head');
  relationHead.append(el('h3', '', 'Recorded relationships'));
  const relationCount = el('span', 'atlas-match-count'); relationHead.append(relationCount);
  const relationsHelp = el('p', 'atlas-relations-help', 'Each row connects records in a supplied assertion. Inspect a relationship for its named roles, conditions, and evidence. Direction is shown only when explicitly recorded.');
  const relationList = el('ul', 'atlas-relation-list');
  const moreRelations = button('Show more relationships', () => { state.relationLimit += 12; renderRelations(); }, 'atlas-more');
  relationsSection.append(relationHead, relationsHelp, relationList, moreRelations);
  root.append(controls, layout, relationsSection);
  container.replaceChildren(root);

  function notify(kind, item) {
    const neighborIds = kind === 'node' ? [...new Set((index.adjacency.get(str(item.id)) || []).flatMap(edge => [edge.source, edge.target]))].filter(id => id !== str(item.id)) : [item.source, item.target];
    onSelect({kind, item, neighbors: neighborIds});
  }
  function selectNode(id, changeFocus = true, keyboard = false) {
    id = str(id); const node = index.byId.get(id); if (!node) return false;
    if (changeFocus) {
      state.focus = id; state.relationLimit = 12; selectedEdge = null;
      state.zoom = 1; state.x = 0; state.y = 0;
      render();
      if (keyboard) requestAnimationFrame(() => scene.querySelector('.atlas-node-focused')?.focus());
    }
    notify('node', node); return true;
  }
  function selectEdge(edge) {
    selectedEdge = edge.id;
    scene.querySelectorAll('.atlas-edge').forEach(path => path.classList.toggle('atlas-edge-selected', path.dataset.edgeId === selectedEdge));
    relationList.querySelectorAll('.atlas-relation-button').forEach(item => item.setAttribute('aria-pressed', str(item.dataset.edgeId === selectedEdge)));
    notify('edge', edge);
  }
  function renderInventory() {
    const query = state.query.trim().toLocaleLowerCase();
    const matches = index.nodes.filter(node => (!state.filter || type(node) === state.filter) && (!query || [label(node), node.id, node.summary, type(node), ...(Array.isArray(node.aliases) ? node.aliases : [])].some(value => str(value).toLocaleLowerCase().includes(query))));
    matchCount.textContent = `${matches.length.toLocaleString()} / ${index.nodes.length.toLocaleString()}`;
    nodeList.replaceChildren();
    if (!matches.length) nodeList.append(el('li', 'atlas-list-empty', 'No matching records. Try a shorter phrase or another record type.'));
    matches.slice(0, state.listLimit).forEach(node => {
      const item = el('li');
      const choice = button('', event => selectNode(node.id, true, event.detail === 0), 'atlas-record');
      choice.setAttribute('aria-pressed', str(str(node.id) === state.focus));
      choice.append(el('span', `atlas-record-kind atlas-text-${tone(node)}`, human(type(node))), el('span', 'atlas-record-name', label(node)));
      const degree = index.adjacency.get(str(node.id))?.length || 0;
      choice.append(el('span', 'atlas-record-degree', `${degree} recorded ${degree === 1 ? 'relationship' : 'relationships'}`));
      item.append(choice); nodeList.append(item);
    });
    moreNodes.hidden = matches.length <= state.listLimit;
    if (!moreNodes.hidden) moreNodes.textContent = `Show more (${matches.length - state.listLimit} remaining)`;
  }
  function renderRelations() {
    const neighborhood = atlasNeighborhood(index, state.focus, state.neighborLimit);
    relationCount.textContent = `${neighborhood.relations.length.toLocaleString()} for this record`;
    relationList.replaceChildren();
    if (!neighborhood.relations.length) relationList.append(el('li', 'atlas-list-empty', 'No relationships for this record are present in the supplied graph snapshot.'));
    neighborhood.relations.slice(0, state.relationLimit).forEach(edge => {
      const item = el('li');
      const inspectEdge = button('', () => selectEdge(edge), 'atlas-relation-button');
      inspectEdge.dataset.edgeId = edge.id; inspectEdge.setAttribute('aria-pressed', str(edge.id === selectedEdge));
      const source = label(index.byId.get(edge.source)), target = label(index.byId.get(edge.target));
      inspectEdge.setAttribute('aria-label', `Inspect relationship: ${source}; ${human(edge.relationship || edge.type || edge.label || 'relationship')}; ${target}`);
      const endpoints = el('span', 'atlas-relation-endpoints');
      endpoints.append(el('span', 'atlas-relation-from', source), el('span', 'atlas-relation-direction', edge.directed === true ? 'to' : 'with'), el('span', 'atlas-relation-to', target));
      inspectEdge.append(endpoints, el('span', 'atlas-relation-type', human(edge.relationship || edge.type || edge.label || 'Relationship')));
      item.append(inspectEdge); relationList.append(item);
    });
    moreRelations.hidden = neighborhood.relations.length <= state.relationLimit;
    if (!moreRelations.hidden) moreRelations.textContent = `Show more (${neighborhood.relations.length - state.relationLimit} remaining)`;
  }
  function renderGraph() {
    const small = state.width < 520;
    const effectiveLimit = small ? Math.min(6, state.neighborLimit) : state.neighborLimit;
    const neighborhood = atlasNeighborhood(index, state.focus, effectiveLimit);
    scene.replaceChildren(); emptyMap.hidden = neighborhood.nodes.length > 0; graph.hidden = neighborhood.nodes.length === 0;
    inspect.disabled = neighborhood.nodes.length === 0;
    focusTitle.textContent = neighborhood.nodes.length ? label(neighborhood.nodes[0]) : 'No graph snapshot';
    const cx = state.width / 2, cy = state.height / 2;
    const radius = Math.min((state.width - (small ? 140 : 230)) / 2, (state.height - 170) / 2);
    const positions = new Map([[state.focus, {x: cx, y: cy}]]);
    const neighbors = neighborhood.nodes.slice(1);
    neighbors.forEach((node, i) => {
      const angle = -Math.PI / 2 + (2 * Math.PI * i / Math.max(1, neighbors.length));
      const radiusForNode = neighbors.length > 14 && i % 2 ? radius * 0.7 : radius;
      positions.set(str(node.id), {x: cx + Math.cos(angle) * radiusForNode, y: cy + Math.sin(angle) * radiusForNode});
    });
    scene.append(svgEl('circle', {class: 'atlas-orbit', cx, cy, r: Math.max(1, radius)}));
    const drawnEdges = neighborhood.edges.slice(0, 60);
    const parallel = new Map();
    drawnEdges.forEach(edge => {
      const key = [edge.source, edge.target].sort().join('\u0000');
      if (!parallel.has(key)) parallel.set(key, []);
      parallel.get(key).push(edge);
    });
    drawnEdges.forEach(edge => {
      const from = positions.get(edge.source), to = positions.get(edge.target);
      if (!from || !to) return;
      const dx = to.x - from.x, dy = to.y - from.y, distance = Math.hypot(dx, dy) || 1;
      const startPad = edge.source === state.focus ? 23 : 12, endPad = edge.target === state.focus ? 26 : 15;
      const start = {x: from.x + dx / distance * startPad, y: from.y + dy / distance * startPad};
      const end = {x: to.x - dx / distance * endPad, y: to.y - dy / distance * endPad};
      const parallels = parallel.get([edge.source, edge.target].sort().join('\u0000'));
      const offset = (parallels.indexOf(edge) - (parallels.length - 1) / 2) * 17;
      const middle = {x: (start.x + end.x) / 2 - dy / distance * offset, y: (start.y + end.y) / 2 + dx / distance * offset};
      const d = edge.source === edge.target ? `M${from.x + 12},${from.y} C${from.x + 70},${from.y - 60} ${from.x - 70},${from.y - 60} ${from.x - 12},${from.y}` : `M${start.x},${start.y} Q${middle.x},${middle.y} ${end.x},${end.y}`;
      const uncertainty = /propos|candidate|unassess|unresolved|analogy/i.test(str(edge.status) + ' ' + str(edge.relationship));
      const path = svgEl('path', {d, class: `atlas-edge${uncertainty ? ' atlas-edge-tentative' : ''}${selectedEdge === edge.id ? ' atlas-edge-selected' : ''}`, 'marker-end': edge.directed === true ? `url(#${uid}-arrow)` : ''}); path.dataset.edgeId = edge.id;
      const hit = svgEl('path', {d, class: 'atlas-edge-hit', role: 'button', tabindex: '-1', 'aria-label': `Inspect ${human(edge.relationship || edge.type)} relationship`});
      hit.append(svgEl('title', {}, `${label(index.byId.get(edge.source))} · ${human(edge.relationship || edge.type)} · ${label(index.byId.get(edge.target))}`));
      hit.addEventListener('click', event => { event.stopPropagation(); selectEdge(edge); });
      scene.append(path, hit);
    });
    neighborhood.nodes.forEach(node => {
      const pos = positions.get(str(node.id)), focused = str(node.id) === state.focus;
      const group = svgEl('g', {class: `atlas-node atlas-${tone(node)}${focused ? ' atlas-node-focused' : ''}`, transform: `translate(${pos.x},${pos.y})`, role: 'button', tabindex: '0', 'aria-label': `${label(node)}. ${human(type(node))}. ${focused ? 'Focused record. Inspect details.' : 'Explore this record.'}`});
      group.append(svgEl('title', {}, `${label(node)} · ${human(type(node))}`));
      if (focused) group.append(svgEl('circle', {class: 'atlas-node-halo', r: '22'}));
      group.append(svgEl('circle', {class: 'atlas-node-disc', r: focused ? '11' : '7'}));
      const maxLength = small ? (focused ? 32 : 22) : 44;
      const name = short(label(node), maxLength);
      const lineLength = small ? (focused ? 19 : 15) : 24;
      const lines = wrapLabel(name, lineLength);
      const isTop = !focused && pos.y < cy - 20;
      const y = focused ? 40 : isTop ? -(lines.length * 18 + 8) : 29;
      const text = svgEl('text', {class: 'atlas-node-label', 'text-anchor': 'middle', y});
      lines.forEach((line, i) => text.append(svgEl('tspan', {x: '0', dy: i ? '18' : '0'}, line)));
      group.append(text);
      group.addEventListener('click', event => { event.stopPropagation(); selectNode(node.id, !focused); });
      group.addEventListener('keydown', event => { if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); event.stopPropagation(); selectNode(node.id, !focused, true); } });
      scene.append(group);
    });
    const omitted = neighborhood.totalNeighbors - neighbors.length;
    const notes = [`${neighbors.length} of ${neighborhood.totalNeighbors} neighboring records`, `${drawnEdges.length} of ${neighborhood.relations.length} relationships drawn`];
    if (omitted || drawnEdges.length < neighborhood.relations.length) notes.push('Every relationship remains available in the list below');
    if (small && state.neighborLimit > 6) notes.push('Compact view limits the diagram to 6 neighbors');
    if (index.unresolved.length) notes.push(`${index.unresolved.length} relationships have unavailable endpoint records`);
    mapStatus.textContent = notes.join(' · ') + '.';
    applyTransform();
  }
  function applyTransform() {
    scene.setAttribute('transform', `translate(${state.width / 2 + state.x},${state.height / 2 + state.y}) scale(${state.zoom}) translate(${-state.width / 2},${-state.height / 2})`);
    zoomValue.textContent = `${Math.round(state.zoom * 100)}%`; zoomOut.disabled = state.zoom <= 0.6; zoomIn.disabled = state.zoom >= 2.5;
  }
  function resetView() { state.zoom = 1; state.x = 0; state.y = 0; applyTransform(); }
  function zoomAt(value) { state.zoom = Math.max(0.6, Math.min(2.5, value)); applyTransform(); }
  function render() { renderInventory(); renderRelations(); renderGraph(); }
  function resize() {
    if (state.destroyed) return;
    const width = Math.max(280, Math.floor(surface.getBoundingClientRect().width || 800));
    const height = compact ? 370 : width < 520 ? 430 : 540;
    if (width === state.width && height === state.height) return;
    state.width = width; state.height = height; graph.setAttribute('viewBox', `0 0 ${width} ${height}`); graph.style.height = `${height}px`; renderGraph();
  }
  input.addEventListener('input', () => { state.query = input.value; state.listLimit = 24; renderInventory(); });
  filter.addEventListener('change', () => { state.filter = filter.value; state.listLimit = 24; renderInventory(); });
  limit.addEventListener('change', () => { state.neighborLimit = Number(limit.value); renderGraph(); });
  graph.addEventListener('wheel', event => { if (event.ctrlKey || event.metaKey || state.pan) { event.preventDefault(); zoomAt(state.zoom * (event.deltaY > 0 ? 0.9 : 1.1)); } }, {passive: false});
  graph.addEventListener('keydown', event => {
    if (event.target !== graph) return;
    const delta = 35;
    if (event.key === '+' || event.key === '=') { event.preventDefault(); zoomAt(state.zoom * 1.25); }
    else if (event.key === '-') { event.preventDefault(); zoomAt(state.zoom / 1.25); }
    else if (event.key === '0' || event.key === 'Home') { event.preventDefault(); resetView(); }
    else if (event.key === 'ArrowLeft') { event.preventDefault(); state.x += delta; applyTransform(); }
    else if (event.key === 'ArrowRight') { event.preventDefault(); state.x -= delta; applyTransform(); }
    else if (event.key === 'ArrowUp') { event.preventDefault(); state.y += delta; applyTransform(); }
    else if (event.key === 'ArrowDown') { event.preventDefault(); state.y -= delta; applyTransform(); }
  });
  graph.addEventListener('pointerdown', event => {
    if (event.button !== 0 || event.target.closest('.atlas-node, .atlas-edge-hit') || (event.pointerType !== 'mouse' && !state.pan)) return;
    drag = {id: event.pointerId, x: event.clientX, y: event.clientY, oldX: state.x, oldY: state.y};
    graph.setPointerCapture(event.pointerId); surface.classList.add('atlas-dragging');
  });
  graph.addEventListener('pointermove', event => { if (!drag || event.pointerId !== drag.id) return; state.x = drag.oldX + event.clientX - drag.x; state.y = drag.oldY + event.clientY - drag.y; applyTransform(); });
  const endDrag = event => { if (drag && event.pointerId === drag.id) { drag = null; surface.classList.remove('atlas-dragging'); } };
  graph.addEventListener('pointerup', endDrag); graph.addEventListener('pointercancel', endDrag); graph.addEventListener('lostpointercapture', endDrag);
  let observer;
  const resizeListener = () => { cancelAnimationFrame(resizeFrame); resizeFrame = requestAnimationFrame(resize); };
  if (typeof ResizeObserver !== 'undefined') { observer = new ResizeObserver(resizeListener); observer.observe(surface); }
  else window.addEventListener('resize', resizeListener);
  render(); resize();
  return {
    focus(id) { return selectNode(id); },
    search(query = '') { state.query = str(query); input.value = state.query; state.listLimit = 24; renderInventory(); },
    setFilter(value = '') { state.filter = [...filter.options].some(option => option.value === str(value)) ? str(value) : ''; filter.value = state.filter; state.listLimit = 24; renderInventory(); },
    reset: resetView,
    destroy() { state.destroyed = true; cancelAnimationFrame(resizeFrame); observer?.disconnect(); window.removeEventListener('resize', resizeListener); root.remove(); },
  };
}
