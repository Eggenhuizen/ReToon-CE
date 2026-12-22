// SPDX-License-Identifier: GPL-2.0-or-later
// CE Settings. Only the verified foreground app receives the device function.
'use strict';
const device = retoon.device;
let session, section, data, message, pending;
const refresh = () => retoon.update();
const clamp = (n, low) => Math.min(100, Math.max(low, n));
function show(target) {
  section = target;
  message = '';
  pending = false;
  data = target ? device(target) : null;
  if (target === 'sound') {
    data.volume = +(data.volume || 70);
    data.tap = data.tap || 'off';
    data.choices = [...new Set(['off','click','beep',...data.sounds,data.tap])];
  } else if (target === 'screen') {
    data.brightness = +(data.brightness || 80);
    data.night_brightness = +(data.night_brightness || data.brightness);
    data.dim_level = +(data.dim_level || 10);
    data.night_dim_level = +(data.night_dim_level || data.dim_level);
    data.theme_mode = data.theme_mode || 'night';
  }
}
retoon.tile(el => {
  el.icon('mdi:apps',{x:6,y:8,size:'mid'});
  el.text('CE Settings',{x:58,y:12,font:'head'});
});
retoon.screen(el => {
  const state = device && device();
  if (!state) return;
  const tr = (nl,en) => state.nl ? nl : en;
  const w = el.width, h = el.height;
  const text = (s,x,y,width,font='body',color='text') => el.text(s,{x,y,w:width,font,color});
  const btn = (s,x,y,width,fn,bg='card') => el.button(s,{x,y,w:width,h:56,radius:12,bg},fn);
  const go = target => { show(target); refresh(); };
  if (session !== state.session) {
    session = state.session;
    show(null);
  }
  if (pending && state.result) {
    show(section);
    message = state.result === 1 ? tr('Opgeslagen','Saved') : state.result === -2 ?
      tr('Elders gewijzigd. Controleer de nieuwe waarden.','Changed elsewhere. Review the new values.') :
      tr('Opslaan mislukt','Could not save');
  }
  if (!section) {
    const tiles = [
      ['presets','thermometer',tr('Temperatuurstanden','Presets'),tr('Comfort, Thuis, Slapen, Weg','Comfort, Home, Sleep, Away')],
      ['week','calendar-week',tr('Weekprogramma','Weekly schedule'),tr('Schakelmomenten','Time and preset')],
      ['sound','volume-high',tr('Geluid','Sound'),tr('Volume en tikgeluid','Volume and tap sound')],
      ['wifi','wifi','Wifi',state.wifi ? tr('Verbonden','Connected') : tr('Niet verbonden','Disconnected')],
      ['screen','brightness-6',tr('Scherm','Display'),tr('Helderheid en thema','Brightness and theme')],
      ['status','information-outline',tr('Systeem','System'),tr('Status en versie','Status and version')]
    ];
    const width = Math.floor((w-48)/3), height = Math.floor((h-108)/2);
    tiles.forEach(([target,icon,title,sub],i) => {
      const tile = el.box({x:8+i%3*(width+16),y:8+Math.floor(i/3)*(height+16),w:width,h:height,bg:'card',radius:16});
      tile.icon('mdi:'+icon,{align:'top-mid',y:8,size:height>=200?96:'big',color:retoon.theme==='night'?'#ffe098':'#3989bd'});
      tile.text(title,{x:12,y:height-85,w:width-24,textAlign:'center',font:'head'});
      tile.text(sub,{x:12,y:height-48,w:width-24,textAlign:'center',font:'body',color:'muted'});
      tile.onClick(()=>{
        if (['sound','screen','status'].includes(target)) go(target);
        else if (!device(target)) {
          message = tr('Installeer Temperature Manager via Apps.','Install Temperature Manager under Apps.');
          refresh();
        }
      });
    });
    text(message,10,h-50,w-300,'body','muted');
    btn(tr('Webbeheer','Web admin'),w-272,h-64,264,()=>device('admin'));
    return;
  }
  btn(tr('Terug','Back'),8,0,144,()=>{ if (!pending) go(null); });
  text(section==='sound'?tr('Geluid','Sound'):section==='screen'?tr('Scherm','Display'):tr('Systeem','System'),176,14,w-190,'head');
  if (section==='status') {
    [[tr('Versie','Version'),'ReToon CE '+data.version+data.suffix],
     [tr('Belasting (1 / 5 / 15 min)','Load (1 / 5 / 15 min)'),data.load],
     [tr('Werkgeheugen beschikbaar / totaal','Memory available / total'),data.memory],
     [tr('Opslag vrij / totaal','Storage free / total'),data.storage]].forEach(([name,value],i)=>{
      const y=86+i*79;
      el.box({x:8,y,w:w-16,h:68,bg:'card',radius:10});
      text(name,28,y+20,w/2-36);
      text(value||'—',w/2,y+18,w/2-24,'head');
    });
    btn(tr('Vernieuwen','Refresh'),w-228,h-64,220,()=>go('status'));
    return;
  }
  const step = (key,title,x,y,width,min) => {
    text(title,x,y,width,'body','muted');
    [-1,1].forEach((sign,i)=> btn(i?'+':'−',i?x+width-78:x,y+34,78,()=>{
      if (pending) return;
      data[key]=clamp(data[key]+5*sign,min);
      message='';refresh();
    }));
    el.text(data[key]+'%',{x:x+80,y:y+40,w:width-160,font:'mid',textAlign:'center'});
  };
  if (section==='sound') {
    step('volume',tr('Volume','Volume'),28,104,w-56,0);
    text(tr('Tikgeluid','Tap sound'),28,240,w-56,'body','muted');
    const names={off:tr('Uit','Off'),click:tr('Klik','Click'),beep:tr('Piep','Beep')};
    const options=data.choices;
    [-1,1].forEach((n,i)=>btn(i?'>':'<',i?w-106:28,280,78,()=>{
      if (pending) return;
      data.tap=options[(options.indexOf(data.tap)+options.length+n)%options.length];message='';refresh();
    }));
    el.text(Object.prototype.hasOwnProperty.call(names,data.tap)?names[data.tap]:data.tap,{x:112,y:294,w:w-224,font:'head',textAlign:'center'});
  } else {
    const width = Math.floor(w/2)-52;
    step('brightness',tr('Dag','Day'),24,80,width,5);
    step('night_brightness',tr('Nacht','Night'),w/2+26,80,width,5);
    step('dim_level',tr('Dag gedimd','Day dimmed'),24,186,width,0);
    step('night_dim_level',tr('Nacht gedimd','Night dimmed'),w/2+26,186,width,0);
    text(tr('Thema','Theme'),24,300,w-48,'body','muted');
    const size=Math.floor((w-72)/3);
    [['day',tr('Dag','Day')],['night',tr('Nacht','Night')],['auto',tr('Automatisch','Automatic')]].forEach(([key,label],i)=>
      btn(label,24+i*(size+12),336,size,()=>{if(!pending){data.theme_mode=key;message='';refresh();}},key===data.theme_mode?'accent':'card'));
  }
  text(message,20,h-50,w-270);
  btn(pending?tr('Bezig…','Saving…'):tr('Opslaan','Save'),w-228,h-64,220,()=>{
    if (pending) return;
    const values=section==='sound'?[data.volume,data.tap]:
      [data.brightness,data.night_brightness,data.dim_level,data.night_dim_level,data.theme_mode];
    pending=device(section,data.revision,...values.map(String));
    message=pending?'':tr('Probeer het opnieuw','Try again');
    refresh();
  },'accent');
});
