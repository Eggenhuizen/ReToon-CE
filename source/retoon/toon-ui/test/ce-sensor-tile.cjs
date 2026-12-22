// SPDX-License-Identifier: GPL-2.0-or-later
const assert = require('node:assert/strict');
const js = require('node:fs').readFileSync('web/app.js', 'utf8');
const [rules, resize] = new Function(
  js.slice(js.indexOf('const FEATURES ='), js.indexOf('/* the features with')) +
  js.match(/^const toonCard = .*$/m)[0] +
  js.slice(js.indexOf('function tileFeatureAllowed('), js.indexOf('function placeCard(')) +
  js.slice(js.indexOf('function startResize('), js.indexOf('function startMove(')) +
  `const GRID_COLS = 12, cellPx = () => ({row: 50, col: 50}), fits = () => true;
   function placeCard() {} function render() {} function dirty() {}
   return [sizeRules, startResize];`)();

for (const [domain, rows] of [['sensor', 1], ['climate', 2], ['fan', 2]]) {
  const tile = {type: 'tile', entity: domain + '.room', position: {x: 1, y: 5, w: 3, h: 2},
    features: [{type: 'climate-preset-modes'}]};
  const orig = structuredClone(tile);
  assert.equal(rules({retoon_card: tile}).auto, rows);
  assert.deepEqual(rules(tile).min, [rows, rows]);
  const handlers = {};
  const handle = {setPointerCapture() {}, classList: {add() {}, remove() {}},
    addEventListener(k, fn) {handlers[k] = fn;}, removeEventListener() {}};
  resize({preventDefault() {}, clientX: 0, clientY: 50}, handle, [tile], tile, rules(tile));
  handlers.pointermove({clientX: 0, clientY: 0});
  handlers.pointerup();
  orig.position.h = rows;
  assert.deepEqual(tile, orig);
  assert.equal(rules(JSON.parse(JSON.stringify(tile))).min[1], rows);
}
assert.equal(rules({type: 'tile', entity: 'sensor.room', features: []}).auto, 1);
assert.deepEqual(rules({type: 'thermostat', entity: 'climate.room'}).min, [3, 4]);

const filled = {type: 'tile', entity: 'climate.room', state_size: 'fill',
  features: [{type: 'climate-preset-modes'}]};
assert.deepEqual(rules(filled).min, [1, 1]);
delete filled.state_size;
assert.deepEqual(rules(filled).min, [2, 2]);
