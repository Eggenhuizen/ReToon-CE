// SPDX-License-Identifier: GPL-2.0-or-later
// ReToon CE, 2026-12-22. Select a local daylight schedule.
// ReToon CE, 2026-12-22. Use native arcs and one needle per meter.
// CE Settings. Only the verified foreground app receives the device function.
'use strict';
const device = retoon.device;
let previewTimer, session, section, data, message, pending;
const refresh = () => retoon.update();
const clamp = (n, low) => Math.min(100, Math.max(low, n));
function show(target) {
  if (previewTimer) clearTimeout(previewTimer);
  previewTimer = null;
  section = target;
  message = '';
  pending = false;
  data = target && target !== 'status' ? device(target) : null;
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
    data.dim_after = Number(data.dim_after || 0);
    data.theme_day_from = data.theme_day_from || '07:00';
    data.theme_night_from = data.theme_night_from || '20:00';
  }
}
globalThis.ceBack = () => {
  if (!section) return false;
  show(null);
  refresh();
  return true;
};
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
  const icons = {presets:'thermometer',week:'calendar-week',sound:'volume-high',wifi:'wifi',screen:'brightness-6',status:'information-outline'};
  el.icon('mdi:'+(section ? icons[section] : 'apps'),{x:8,y:8,size:'mid',color:'accent'});
  if (!section) {
    text('CE Settings',50,10,w-222,'head');
    const tiles = [
      ['presets',tr('Temperatuurstanden','Presets'),tr('Comfort, Thuis, Slapen, Weg','Comfort, Home, Sleep, Away')],
      ['week',tr('Weekprogramma','Weekly schedule'),tr('Schakelmomenten','Time and preset')],
      ['sound',tr('Geluid','Sound'),tr('Volume en tikgeluid','Volume and tap sound')],
      ['wifi','Wifi',state.wifi ? tr('Verbonden','Connected') : tr('Niet verbonden','Disconnected')],
      ['screen',tr('Scherm','Display'),tr('Helderheid en thema','Brightness and theme')],
      ['status',tr('Systeem','System'),tr('Status en versie','Status and version')]
    ];
    const width = Math.floor((w-48)/3), height = Math.floor((h-168)/2);
    tiles.forEach(([target,title,sub],i) => {
      const tile = el.box({x:8+Math.floor((i%3)*(w-16-width)/2),y:92+Math.floor(i/3)*(height+16),w:width,h:height,bg:'card',radius:16});
      tile.icon('mdi:'+icons[target],{align:'top-mid',y:8,size:height>=200?96:'big',color:state.tileInk || 'muted'});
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
    text(message,10,h-50,w-20,'body','muted');
    return;
  }
  text(section==='sound'?tr('Geluid','Sound'):section==='screen'?tr('Scherm','Display'):tr('Systeem','System'),50,10,w-222,'head');
  if (section==='status') {
    data = device('status');
    el.text('ReToon CE '+data.version+data.suffix,{x:w-564,y:12,w:392,font:'body',textAlign:'right',color:'muted'});
    // Center the 400 px group while leaving the header clear on shorter screens.
    const top=Math.max(56,Math.floor((h-400)/2)), hubY=top+162;
    el.box({x:8,y:top,w:w-16,h:258,bg:'card',radius:14});
    text(tr('Gemiddelde belasting','Average load'),26,top+10,w-52,'body','muted');
    const ink=retoon.theme==='night'?['#55d69a','#ffc45b','#ff707b']:['#117442','#a44900','#ba2336'];
    const load=(data.load||'').split('/');
    const width=Math.floor((w-48)/3);
    [1,5,15].forEach((minutes,i)=>{
      const x=8+i*(width+16), cx=x+Math.floor(width/2);
      const value=load[i]?.trim() ? Number(load[i]) : NaN;
      const valid=Number.isFinite(value)&&value>=0;
      const level=value>=1?2:value>=0.7?1:0;
      const center=(s,y,font,color='text')=>el.text(s,{x,y,w:width,textAlign:'center',font,color});
      center(minutes+' min',top+34,'body');
      const point=(v,r)=>{
        const angle=Math.PI*v/1.5;
        return [cx-Math.round(Math.cos(angle)*r),hubY-Math.round(Math.sin(angle)*r)];
      };
      // Two-degree gaps keep the boundaries centred on 0.70 and 1.00.
      [[180,263,'#55d69a'],[265,299,'#ffc45b'],[301,360,'#ff707b']].forEach(([start,end,color])=>{
        el.arc({x:cx,y:hubY,r:86,width:17,start,end,rounded:false,color:valid?color:'muted'});
      });
      if(valid){
        el.line([cx,hubY,...point(Math.min(value,1.5),72)],{width:4,color:'text'});
        el.circle({x:cx,y:hubY,r:8,bg:'text'});
      }
      const status=tr(['Normaal','Verhoogd','Hoog'],['Normal','Elevated','High'])[level];
      center(valid?value.toFixed(2).replace('.',tr(',','.')):'—',top+177,'head');
      center(valid?status:tr('Onbekend','Unavailable'),top+217,'body',valid?ink[level]:'muted');
    });
    const half=Math.floor((w-32)/2);
    [data.memoryUsed,data.storageUsed].forEach((pair,i)=>{
      const x=8+i*(half+16);
      const [used,total]=pair||[];
      const valid=Number.isFinite(used)&&Number.isFinite(total)&&total>0&&used>=0&&used<=total;
      const fraction=valid?used/total:0;
      const amount=valid?Math.round(used/1024)+' / '+Math.round(total/1024)+' MiB':'—';
      el.box({x,y:top+274,w:half,h:126,bg:'card',radius:14});
      text(i?tr('Dataopslag','Data storage'):tr('Werkgeheugen','Memory'),x+18,top+286,half-36,'body','muted');
      text(valid?amount+' · '+Math.round(100*fraction)+'% '+tr('in gebruik','used'):'—',x+18,top+321,half-36,'head');
      const bar={x:x+18,y:top+366,w:half-36,h:10,radius:5};
      el.box({...bar,bg:retoon.theme==='night'?'#374458':'#dde6f0'});
      const fill=Math.round(bar.w*fraction);
      if(fill)el.box({...bar,w:fill,bg:retoon.theme==='night'?'#4da3ff':'#2477bd'});
    });
    return;
  }
  const step = (key,title,x,y,width,min) => {
    el.text(title,{x,y,w:width,font:'body',color:'muted',textAlign:section==='sound'?'center':'left'});
    [-1,1].forEach((sign,i)=> btn(i?'+':'−',i?x+width-78:x,y+34,78,()=>{
      if (pending) return;
      data[key]=clamp(data[key]+5*sign,min);
      message='';refresh();
    }));
    el.text(data[key]+'%',{x:x+80,y:y+40,w:width-160,font:'mid',textAlign:'center'});
  };
  if (section==='sound') {
    const width=Math.min(408,w-56), left=Math.floor((w-width)/2);
    step('volume',tr('Volume','Volume'),left,104,width,0);
    el.text(tr('Tikgeluid','Tap sound'),{x:left,y:240,w:width,font:'body',color:'muted',textAlign:'center'});
    const names={off:tr('Uit','Off'),click:tr('Klik','Click'),beep:tr('Piep','Beep')};
    const options=data.choices;
    [-1,1].forEach((n,i)=>btn(i?'>':'<',i?left+width-78:left,280,78,()=>{
      if (pending) return;
      data.tap=options[(options.indexOf(data.tap)+options.length+n)%options.length];message='';refresh();
    }));
    const name=Object.prototype.hasOwnProperty.call(names,data.tap)?names[data.tap]:data.tap;
    const caption=name.length>26?name.slice(0,12)+'…'+name.slice(-12):name;
    el.text(caption,{x:left+84,y:294,w:width-168,font:name.length>12?'small':'head',textAlign:'center'});
    btn(tr('Voorbeeld','Preview'),Math.floor((w-220)/2),350,220,()=>{
      if (pending || previewTimer) return;
      const {tap,volume}=data, id=session;
      if (tap==='off'||!volume) {
        message=tr('Tikgeluid of volume staat uit','Tap sound or volume is off');
        refresh();
        return;
      }
      // Let the ordinary tap finish before playing the selected sample.
      previewTimer=setTimeout(()=>{
        previewTimer=null;
        if (section!=='sound'||device()?.session!==id||pending||
            data.tap!==tap||data.volume!==volume) return;
        message=device('preview',tap,String(volume))?'':tr('Geen voorbeeld beschikbaar','Preview unavailable');
        refresh();
      },600);
    });
  } else {
    const col = Math.floor((w-80)/2), left=24, right=w-24-col;
    const change=(key,value)=>{
      if (pending) return;
      data[key]=value;message='';refresh();
    };
    const control=(x,y,width,label,value,adjust)=>{
      text(label,x,y+15,width-236,'body','muted');
      const start=x+width-224;
      btn('−',start,y,60,()=>adjust(-1));
      el.text(value,{x:start+60,y:y+14,w:104,font:'head',textAlign:'center'});
      btn('+',start+164,y,60,()=>adjust(1));
    };
    const level=(key,label,x,y,min)=>control(x,y,col,label,data[key]+'%',
      n=>change(key,clamp(data[key]+5*n,min)));
    const gap=Math.floor((h-540)/5);
    level('brightness',tr('Dag','Day'),left,66,5);
    level('night_brightness',tr('Nacht','Night'),right,66,5);
    level('dim_level',tr('Dag gedimd','Day dimmed'),left,134+gap,0);
    level('night_dim_level',tr('Nacht gedimd','Night dimmed'),right,134+gap,0);
    const delays=[0,5,10,15,20,30,45,60,90,120,180,300,600,900,1800,3600];
    const delay=data.dim_after;
    const duration=!delay?tr('Nooit','Never'):delay%60===0&&delay>=120?
      delay/60+' min':delay+' s';
    control(left,202+2*gap,col,tr('Tijd tot dimmen','Dim after'),duration,n=>{
      const choices=n>0?delays:delays.slice().reverse();
      const next=choices.find(t=>n>0?t>delay:t<delay);
      if(next!==undefined)change('dim_after',next);
    });
    text(tr('Geldt voor dag en nacht','Applies to day and night'),right,217+2*gap,col,'body','muted');
    const y=276+3*gap;
    text(tr('Thema','Theme'),left,y,112,'body','muted');
    if(data.theme_mode==='auto')
      text(tr('Volgt de zon via Home Assistant','Follows the sun via Home Assistant'),left+116,y,w-168,'body','muted');
    const size=Math.floor((w-84)/4);
    [['day',tr('Dag','Day')],['night',tr('Nacht','Night')],['auto',tr('Automatisch','Automatic')],['time',tr('Op tijd','By time')]].forEach(([key,label],i)=>
      btn(label,left+i*(size+12),y+32,size,()=>change('theme_mode',key),key===data.theme_mode?'accent':'card'));
    if(data.theme_mode==='time'){
      const time=(key,label,x)=>{
        const top=382+4*gap;
        text(label,x,top,col,'body','muted');
        const adjust=delta=>{
          const [hour,minute]=data[key].split(':').map(Number);
          const t=(hour*60+minute+delta+1440)%1440;
          change(key,[Math.floor(t/60),t%60].map(n=>String(n).padStart(2,'0')).join(':'));
        };
        const bw=Math.min(70,Math.floor((col-138)/4));
        const side=2*bw+8;
        [-60,-5,5,60].forEach((delta,i)=>{
          const label=(delta<0?'−':'+')+(Math.abs(delta)===60?tr('1 u','1 h'):'5 m');
          const start=i<2?x:x+col-side;
          btn(label,start+(i%2)*(bw+8),top+30,bw,()=>adjust(delta));
        });
        el.text(data[key],{x:x+side,y:top+36,w:col-2*side,font:'mid',textAlign:'center'});
      };
      time('theme_day_from',tr('Dag vanaf','Day starts'),left);
      time('theme_night_from',tr('Nacht vanaf','Night starts'),right);
    }
  }
  text(message,20,h-50,w-270);
  btn(pending?tr('Bezig…','Saving…'):tr('Opslaan','Save'),w-228,h-64,220,()=>{
    if (pending) return;
    const values=section==='sound'?[data.volume,data.tap]:
      [data.brightness,data.night_brightness,data.dim_level,data.night_dim_level,data.theme_mode,
       data.dim_after,data.theme_day_from,data.theme_night_from];
    if(section==='screen' && data.theme_mode==='time' && data.theme_day_from===data.theme_night_from){
      message=tr('Kies verschillende tijden voor dag en nacht','Choose different start times');
      refresh();return;
    }
    pending=device(section,data.revision,...values.map(String));
    message=pending?'':tr('Probeer het opnieuw','Try again');
    refresh();
  },'accent');
});
