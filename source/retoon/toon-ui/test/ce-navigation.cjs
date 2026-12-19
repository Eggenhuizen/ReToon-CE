// SPDX-License-Identifier: GPL-2.0-or-later
const fs=require('node:fs'),assert=require('node:assert/strict');
const js=fs.readFileSync('web/app.js','utf8');
const read=new Function('s','hp',js.slice(js.indexOf("  for (const key of ['nav_mqtt'"),js.indexOf('  settingsLoaded();',js.indexOf('hp.elements.nav_info'))));
const keys=['nav_mqtt','nav_ha','nav_clock','nav_info'];
for(let mask=0;mask<16;mask++){
 const s=Object.fromEntries(keys.map((k,i)=>[k,String((mask>>i)&1)])), elements=Object.fromEntries(keys.map(k=>[k,{}]));
 read(s,{elements});
 keys.forEach(k=>assert.equal(elements[k].checked,s[k]==='1'));
}
const elements=Object.fromEntries(keys.map(k=>[k,{}]));
read({nav_status:'0'},{elements});
assert.deepEqual(keys.map(k=>elements[k].checked),[false,false,false,true]);
const dash={views:[{}, {secondary_nav:true,subview:true}]};
const [full,copy]=new Function('dash', 'const MAX_VIEWS=16, T=a=>a[0],render=()=>{},dirty=()=>{}; let cur;'+js.slice(js.indexOf('function secondaryFull'),js.indexOf('function copyCard'))+'return [secondaryFull,duplicatePage]')(dash);
for(let i=0;i<5;i++){assert(!full());dash.views.push({title:'page',secondary_nav:true})}
assert(full());copy(dash.views[2],2);assert(!dash.views[3].secondary_nav);
const html=fs.readFileSync('web/index.html','utf8');
for(const k of [...keys,'dim_touch']) {assert.equal(html.split('name="'+k+'"').length,2);assert(js.includes(k+': '));}
console.log('PASS controls, legacy defaults, secondary limit and duplicate page')
