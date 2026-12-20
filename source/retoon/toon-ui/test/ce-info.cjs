// SPDX-License-Identifier: GPL-2.0-or-later
const assert = require('node:assert/strict');
const fs = require('node:fs');
const js = fs.readFileSync('web/app.js','utf8');
const add = new Function('dash', `
  const MAX_VIEWS = 32, render = () => {}, dirty = () => {}, $ = () => ({focus() {}});
  let cur, curDim;
  ${js.slice(js.indexOf('function pagePath('), js.indexOf('const view ='))}
  ${js.slice(js.indexOf('function secondaryFull('), js.indexOf('function copyCard('))}
  addInfoPage();
  return cur;
`);
for (const n of [0, 2, 4, 5]) {
  const dash = {views: [{path:'info'}, ...Array.from({length:n}, () => ({secondary_nav:true}))]};
  const old = structuredClone(dash.views);
  assert.equal(add(dash), n+1);
  const info = dash.views.at(-1);
  assert.equal(info.path, 'info-2');
  assert.equal(info.ce_info, true);
  assert.equal(!!info.secondary_nav, n < 5);
  add(dash);
  assert.deepEqual(dash.views.slice(0,-1),old);
}
for (const n of [0,32]) {
  const dash = {views:Array.from({length:n}, () => ({}))};
  add(dash);
  assert.equal(dash.views.length,n);
}
console.log('PASS Info navigation capacity, unique path, single page and dashboard limits');
