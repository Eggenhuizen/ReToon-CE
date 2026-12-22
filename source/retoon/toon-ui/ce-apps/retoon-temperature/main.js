// SPDX-License-Identifier: GPL-2.0-or-later
// ReToon CE Temperature Manager. No storage, network calls or background timers.
'use strict';
const host = retoon.heating;
const tr = (nl, en) => host && host.nl ? nl : en;
const keys = ['comfort', 'home', 'sleep', 'away'];
const names = ['Comfort', tr('Thuis','Home'), tr('Slapen','Sleep'), tr('Weg','Away')];
const days = tr(['Ma','Di','Wo','Do','Vr','Za','Zo'], ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']);
const colors = ['#c14c1b','#efc637','#5554bf','#087c99'];
const nightInk = ['#ff854e','#efc637','#a39aff','#40c9e8'];
const pad = n => String(n).padStart(2,'0');
const time = m => pad(Math.floor(m / 60)) + ':' + pad(m % 60);
const minutes = s => Number(s.slice(0,2)) * 60 + Number(s.slice(3));
let rootPage, session, state, page, day, offset, edit, undo, message;

function go(next) {
  page = next;
  message = '';
  retoon.update();
}
globalThis.ceBack = () => {
  if (!state || page === rootPage) return false;
  edit = undo = null;
  go(page === 'edit' ? 'day' : page === 'day' ? 'week' : rootPage);
  return true;
};
function warn(s) {
  message = s;
  retoon.update();
}
function save(key, value) {
  const result = host.settings(key, JSON.stringify(value));
  if (result !== 'ok') {
    if (result === 'denied' || result === 'conflict' || !result) {
      state = host.settings();
      undo = edit = null;
      offset = 0;
      page = key === 'program' ? 'day' : 'presets';
    }
    warn(result === 'conflict' ? tr('Elders gewijzigd. Controleer de nieuwe gegevens.', 'Changed elsewhere. Review the refreshed settings.') :
      tr('Niet opgeslagen. Controleer de instellingen.', 'Not saved. Check your settings.'));
    return false;
  }
  state = host.settings();
  if (!state) { retoon.update(); return false; }
  message = '';
  retoon.update();
  return true;
}
function changeDay(index) {
  day = index;
  offset = 0;
  undo = null;
  go('day');
}
function start(index) {
  const step = state.program[day][index];
  edit = {index, clock: step ? step[0] : '', key: step ? step[1] : 'home', digits: step ? null : ''};
  undo = null;
  go('edit');
}
function commit(rows) {
  const sorted = rows.slice().sort((a,b) => minutes(a[0])-minutes(b[0]));
  if (sorted.some((s,i) => i && s[0] === sorted[i-1][0])) {
    warn(tr('Deze tijd is al in gebruik.', 'This time is already in use.'));
    return false;
  }
  const week = state.program.slice();
  week[day] = sorted;
  const count = week.reduce((n,d) => n + d.length, 0);
  if (!count && state.program_enabled) {
    warn(tr('Schakel eerst het programma uit.', 'Turn the program off first.'));
    return false;
  }
  if (count > 84) {
    warn(tr('Maximaal 84 schakelmomenten.', 'Up to 84 transitions.'));
    return false;
  }
  return save('program',week);
}

retoon.tile(el => {
  el.text(tr('Temperatuur','Temperature'), {x: 4,y: 2,font: 'head', w: el.width-8});
  if (el.height > 68) el.text(tr('Standen en weekprogramma','Presets and weekly schedule'), {x: 4,y: 40,font: 'small',color: 'muted',w: el.width-8});
});
retoon.screen((el, card) => {
  const w = el.width, h = el.height;
  const label = (s,x,y,width,font='body',color='text') => el.text(s,{x,y,w:width,font,color});
  const btn = (s,x,y,width,fn,bg='card',height=54) => el.button(s,{x,y,w:width,h:height,bg,radius:9},fn);
  if (host && session !== host.session) {
    session = host.session;
    state = host.settings();
    rootPage = page = card && card.start === 'week' ? 'week' : 'presets';
    edit = undo = null;
    day = offset = 0;
    message = '';
  }
  if (!host || !state) {
    label(tr('Controleer de toegang bij Apps → Geïnstalleerd en open de app opnieuw.',
      'Check permission under Apps → Installed and reopen the app.'),16,60,w-32,'head');
    return;
  }
  const week = state.program, rows = week[day];
  const presets = tr('Temperatuurstanden','Presets'), program = tr('Weekprogramma','Weekly schedule');
  const overview = tr('Weekoverzicht','Week overview');
  const night = retoon.theme === 'night';
  if (page === 'presets' || page === 'week') {
    const isWeek=page==='week';
    el.icon(isWeek?'mdi:calendar-week':'mdi:thermometer',{x:8,y:8,size:'mid',color:'accent'});
    label(isWeek?program:presets,50,10,w-495,'head');
    // Reserve the 8 px inset, 140 px for native Close and a 16 px gap between buttons.
    btn(isWeek?presets:program,w-164-265,0,265,()=>go(isWeek?'presets':'week'),'card',48);
  }
  if (page === 'presets') {
    const tileHeight=160, pitch=tileHeight+17, gridHeight=pitch+tileHeight;
    const top=Math.floor((h-gridHeight)/2);
    [3,1,2,0].forEach((i,j) => {
      const width = Math.floor((w-44)/2), x = 12+(width+20)*(j%2), y = top+Math.floor(j/2)*pitch;
      const ink = night ? nightInk[i] : '#ffffff';
      el.box({x,y,w:width,h:tileHeight,bg:night?'#000000':colors[i],radius:10});
      label(names[i],x+20,y+15,width-125,'head',ink);
      const num = state.presets[keys[i]].toFixed(1);
      label((host.nl ? num.replace('.',',') : num)+'°',x+20,y+56,width-122,'big',ink);
      [1,-1].forEach((sign,n) => {
        const cx=x+width-49, cy=y+43+72*n;
        const step=()=>{
          const val = state.presets[keys[i]];
          const next = Math.max(6,Math.min(30,Math.round((val+sign*0.5)*10)/10));
          if (next !== val) save(keys[i],next);
        };
        // The larger sibling behind the circle catches taps around its rim.
        el.box({x:cx-36,y:cy-32,w:72,h:64}).onClick(step);
        el.button('',{x:cx-25,y:cy-25,w:50,h:50,radius:25,bg:night?'#373f4d':'#e7edf5'},step);
        const stroke=night?'#e9edf4':'#182437';
        el.box({x:cx-9,y:cy-2,w:18,h:4,bg:stroke});
        if (sign>0) el.box({x:cx-2,y:cy-9,w:4,h:18,bg:stroke});
      });
    });
    if (!message) label(tr('Wijzigingen gelden direct voor het weekprogramma.', 'Changes also apply to the weekly schedule.'),12,top+gridHeight+19,w-24,'body','muted');
  } else if (page === 'week') {
    const footer=h-60, toggleWidth=270;
    const slot=Math.floor((w-toggleWidth-28)/4);
    // Match Classic. One hit area covers both the label and the switch.
    const on=state.program_enabled, x=w-60;
    label(on ? tr('Programma aan','Program on') : tr('Programma uit','Program off'),
      w-240,footer+15,174);
    el.box({x,y:footer+15,w:46,h:24,bg:on?'#188448':'#687586',radius:12});
    el.box({x:x+(on?25:3),y:footer+18,w:18,h:18,bg:'#ffffff',radius:9});
    el.box({x:w-toggleWidth,y:footer,w:toggleWidth,h:54}).onClick(()=>{
      if (!state.program_enabled && !week.some(d=>d.length))
        return warn(tr('Voeg eerst een schakelmoment toe.','Add a transition first.'));
      save('program_enabled', !state.program_enabled);
    });
    const left=100, width=w-left-10;
    for (let i=0;i<5;i++) label(pad(6*i)+':00',left+Math.round((width-60)*i/4),63,75,'small','muted');
    let active = -1;
    for (const d of week) if (d.length) active=keys.indexOf(d[d.length-1][1]);
    week.forEach((list,d)=>{
      const pitch=Math.min(56,Math.floor((footer-104)/7));
      const y=92+d*pitch;
      btn(days[d],0,y,90,()=>changeDay(d),'card',pitch-4);
      let at=0;
      for (const [clock,key] of list.concat([['24:00',null]])) {
        const end=Math.round(width*minutes(clock)/1440);
        if (end>at) {
          const block=el.box({x:left+at,y:y+3,w:end-at,h:pitch-10,bg:active<0?'card':colors[active]});
          if (end-at>=104 && active>=0)
            block.text(names[active],{x:6,y:Math.floor((pitch-32)/2),font:'small',color:active===1?'#413400':'#ffffff'});
          at=end;
        }
        if (key) active=keys.indexOf(key);
      }
      el.box({x:left,y,w:width,h:pitch-4}).onClick(()=>changeDay(d));
    });
    if (!message) keys.forEach((_,i)=>{
      const x=12+slot*i;
      el.box({x,y:footer+18,w:18,h:18,bg:colors[i]});
      label(names[i],x+28,footer+15,slot-28);
    });
  } else if (page === 'day') {
    btn(presets,w-164-265,0,265,()=>go('presets'),'card',48);
    btn(overview,0,0,265,()=>go('week'),'card',48);
    const dw=Math.floor(w/7);
    days.forEach((s,i)=>btn(s,i*dw,70,dw-8,()=>changeDay(i),day===i?'accent':'card'));
    rows.slice(offset,offset+3).forEach(([clock,key],n)=>{
      const i=offset+n, y=140+n*67;
      btn(clock,0,y,188,()=>start(i));
      btn(names[keys.indexOf(key)],204,y,w-436,()=>start(i));
      btn(tr('Verwijder','Remove'),w-215,y,215,()=>{
        if (commit(rows.filter((_,k)=>k!==i))) {
          undo=rows[i];
          if (offset && offset>=rows.length-1) offset-=3;
        }
      });
    });
    btn(tr('+ Schakelmoment','+ Transition'),0,355,282,()=>start(-1));
    if (undo) btn(tr('Herstel','Undo'),300,355,172,()=>{ if (commit(rows.concat([undo]))) undo=null; });
    if (offset) btn('‹',w-226,355,100,()=>{offset-=3;go('day');});
    if (offset+3<rows.length) btn('›',w-110,355,100,()=>{offset+=3;go('day');});
  } else {
    el.icon('mdi:calendar-week',{x:8,y:8,size:'mid',color:'accent'});
    label(days[day]+'  ·  '+tr('Schakelmoment','Transition'),50,10,w-222,'head');
    const shift = delta => {
      edit.clock=time((minutes(edit.clock)+delta+1440)%1440);
      go('edit');
    };
    if (edit.digits===null) {
      btn('− 5 min',8,135,138,()=>shift(-5));
      btn(edit.clock,154,124,170,()=>{edit.digits=''; go('edit');},'card',76);
      btn('+ 5 min',332,135,138,()=>shift(5));
      label(tr('Tik op de tijd voor het toetsenblok.', 'Tap the time for the keypad.'),12,224,475,'small','muted');
    } else {
      const raw=edit.digits.padEnd(4,'–');
      label(raw.slice(0,2)+':'+raw.slice(2),18,40,300,'mid');
      ['1','2','3','4','5','6','7','8','9','←','0','×'].forEach((digit,n)=>{
        btn(digit,8+(n%3)*144,104+Math.floor(n/3)*68,134,()=>{
          let s=edit.digits;
          if (digit==='←') s=s.slice(0,-1);
          else if (digit==='×') s='';
          else if (s.length<4) s+=digit;
          if (s[0]>'2'||Number(s.slice(0,2))>23||s[2]>'5') return;
          edit.digits=s;
          go('edit');
        });
      });
    }
    names.forEach((name,i)=>btn(name,510,68+i*76,w-520,()=>{edit.key=keys[i];go('edit');},edit.key===keys[i]?'accent':'card'));
    btn(tr('Annuleren','Cancel'),w-410,h-60,187,()=>{edit=null;go('day');});
    btn(tr('Toepassen','Apply'),w-207,h-60,202,()=>{
      const s=edit.digits;
      if (s!==null && s.length!==4) return warn(tr('Vul de tijd volledig in.','Enter all four digits.'));
      const clock=s===null?edit.clock:s.slice(0,2)+':'+s.slice(2);
      const next=rows.filter((_,i)=>i!==edit.index);
      next.push([clock,edit.key]);
      if (commit(next)) {
        offset=3*Math.floor(state.program[day].findIndex(x=>x[0]===clock)/3);
        edit=null; go('day');
      }
    },'accent');
  }
  if (message) label(message,8,h-48,page==='edit'?w-430:page==='week'?w-300:w-16,'small','bad');
});
