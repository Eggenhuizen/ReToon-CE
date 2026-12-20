// SPDX-License-Identifier: GPL-2.0-or-later
const assert = require('node:assert/strict');
const js = require('node:fs').readFileSync('web/app.js','utf8');
const events = {}, fields = {}, win = {addEventListener(k,f) { events[k] = f; }};
let editing = false, accept = false, version = 1, reads = 0, renders = 0, writes = 0, pause;
const $ = k => k.startsWith('dialog') ? editing :
  fields[k] ||= {hidden:k === '#dash-conflict', dataset:{}, focus() {}};
const tag = () => '"' + version + '"';
let remote = {views:[{title:'First'}]};
async function fetch(url, opt) {
  if (url === '/ui') return new Response('');
  if (opt.method === 'POST') {
    writes++;
    if (opt.headers['If-Match'] !== tag()) return new Response('changed', {status:412});
    remote = JSON.parse(opt.body);
    version++;
  } else {
    reads++;
    assert.equal(opt.cache,'no-store');
    if (opt.headers['If-None-Match'] === tag()) return new Response(null,{status:304});
  }
  const r = new Response(JSON.stringify(remote), {headers:{ETag:tag()}});
  if (pause) await pause;
  return r;
}
const editor = new Function('$','window','document','fetch','render','confirm',
  `let dash={views:[]}, saved='', cur=0, scPage='pages';
   const API='', T=x=>x, toGrid=v=>v, say=()=>{}, fail=e=>{throw e;},
   refreshScreen=()=>{}, setTimeout=()=>{}, setInterval=f=>window.tick=f;` +
  js.slice(js.indexOf('async function api('),js.indexOf('const lines =')) +
  js.slice(js.indexOf('function dirty()'),js.indexOf('/* ---- what can be shown')) +
  'return {loadDash,saveDash,read:()=>dash,tab:p=>scPage=p};'
)($,win,win,fetch,()=>renders++,()=>accept);
(async () => {
  await editor.loadDash();
  await win.tick();
  assert.equal(renders,1);
  win.hidden=true;
  await win.tick();
  win.hidden=false;
  editor.tab('other');
  await win.tick();
  editor.tab('pages');
  editing=true;
  await win.tick();
  editing=false;
  assert.equal(reads,2);
  version++;
  remote.views[0].title='Second';
  await events.visibilitychange();
  assert.deepEqual(editor.read(),remote);
  version++;
  let resume;
  pause=new Promise(r=>resume=r);
  const poll=events.focus();
  await win.tick();
  assert.equal(reads,4);
  editor.read().views[0].title='Draft';
  resume();
  await poll;
  assert.equal($('#dash-conflict').hidden,false);
  await editor.saveDash();
  assert.equal(writes,0);
  await $('#dash-reload').onclick();
  assert.equal(editor.read().views[0].title,'Draft');
  accept=true;
  await $('#dash-reload').onclick();
  assert.deepEqual(editor.read(),remote);
  version++;
  editor.read().views[0].title='Stale';
  await editor.saveDash();
  assert.equal($('#dash-conflict').hidden,false);
  assert.equal(remote.views[0].title,'Second');
  await $('#dash-reload').onclick();
  editor.read().views[0].title='New';
  const save=editor.saveDash();
  editor.read().views[0].title='Later';
  await save;
  assert.equal(remote.views[0].title,'New');
  assert.equal($('#save').disabled,false);
  await editor.saveDash();
  assert.equal(remote.views[0].title,'Later');
  assert.equal($('#save').disabled,true);
  console.log('PASS visible polling, unchanged, overlap, conflict, cancel, reload and in-flight edits');
})().catch(e=>{console.error(e);process.exitCode=1;});
