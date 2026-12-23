// SPDX-License-Identifier: GPL-2.0-or-later
// ReToon CE, 2026-12-23. Group display and sound, add read-only boiler data.
// ReToon CE, 2026-12-22. Select a local daylight schedule.
// ReToon CE, 2026-12-22. Use native arcs and one needle per meter.
// CE Settings. Only the verified foreground app receives the device function.
'use strict';
const device = retoon.device;
const values = group => group==='sound' ? [data.volume,data.tap] :
  [data.brightness,data.night_brightness,data.dim_level,data.night_dim_level,
   data.theme_mode,data.dim_after,data.theme_day_from,data.theme_night_from];
const write = group => device(group,data.revisions[group],...values(group).map(String));
let previewTimer, session, section, data, message, pending;
const refresh = () => retoon.update();
const clamp = (n, low) => Math.min(100, Math.max(low, n));
function show(target) {
  if (previewTimer) clearTimeout(previewTimer);
  previewTimer = null;
  section = target;
  message = '';
  pending = false;
  data = null;
  if (target==='screen') {
    const sound=device('sound'), screen=device('screen');
    data={...sound,...screen,revisions:{sound:sound.revision,screen:screen.revision}};
    data.volume = +(data.volume || 70);
    data.tap = data.tap || 'off';
    data.choices = [...new Set(['off','click','beep',...data.sounds,data.tap])];
    data.brightness = +(data.brightness || 80);
    data.night_brightness = +(data.night_brightness || data.brightness);
    data.dim_level = +(data.dim_level || 10);
    data.night_dim_level = +(data.night_dim_level || data.dim_level);
    data.theme_mode = data.theme_mode || 'night';
    data.dim_after = Number(data.dim_after || 0);
    data.theme_day_from = data.theme_day_from || '07:00';
    data.theme_night_from = data.theme_night_from || '20:00';
    data.original={sound:values('sound'),screen:values('screen')};
  }
}
globalThis.ceBack = () => {
  if (!section) return false;
  if (pending) return true;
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
    if (state.result===1 && pending.next) {
      // The helper serialises writes. Wait for the display write before sound.
      if (write('sound')) pending={partial:true};
      else {
        show(section);
        message=tr('Scherm opgeslagen, geluid niet.','Display saved, sound not saved.');
      }
    } else {
      const partial=pending.partial;
      show(section);
      message=state.result===1?tr('Opgeslagen','Saved'):partial?
        tr('Scherm opgeslagen, geluid niet.','Display saved, sound not saved.'):
        state.result===-2?tr('Elders gewijzigd. Controleer de nieuwe waarden.','Changed elsewhere. Review the new values.'):
        tr('Opslaan mislukt','Could not save');
    }
  }
  const icons = {boiler:'water-boiler',presets:'thermometer',week:'calendar-week',wifi:'wifi',screen:'tune',status:'information-outline'};
  el.icon('mdi:'+(section ? icons[section] : 'apps'),{x:8,y:8,size:'mid',color:'accent'});
  if (!section) {
    text('CE Settings',50,10,w-222,'head');
    const tiles = [
      ['presets',tr('Temperatuurstanden','Presets'),tr('Comfort, Thuis, Slapen, Weg','Comfort, Home, Sleep, Away')],
      ['week',tr('Weekprogramma','Weekly schedule'),tr('Schakelmomenten','Time and preset')],
      ['screen',tr('Scherm en geluid','Display and sound'),tr('Helderheid en volume','Brightness and volume')],
      ['wifi','Wifi',state.wifi ? tr('Verbonden','Connected') : tr('Niet verbonden','Disconnected')],
      ['boiler',tr('Ketel','Boiler'),tr('Verbinding en metingen','Connection and readings')],
      ['status',tr('Systeem','System'),tr('Status en versie','Status and version')]
    ];
    const width = Math.floor((w-48)/3), height = Math.floor((h-168)/2);
    tiles.forEach(([target,title,sub],i) => {
      const tile = el.box({x:8+Math.floor((i%3)*(w-16-width)/2),y:92+Math.floor(i/3)*(height+16),w:width,h:height,bg:'card',radius:16});
      tile.icon('mdi:'+icons[target],{align:'top-mid',y:8,size:height>=200?96:'big',color:state.tileInk || 'muted'});
      tile.text(title,{x:12,y:height-85,w:width-24,textAlign:'center',font:'head'});
      tile.text(sub,{x:12,y:height-48,w:width-24,textAlign:'center',font:'body',color:'muted'});
      tile.onClick(()=>{
        if (['boiler','screen','status'].includes(target)) go(target);
        else if (!device(target)) {
          message = tr('Installeer Temperature Manager via Apps.','Install Temperature Manager under Apps.');
          refresh();
        }
      });
    });
    text(message,10,h-50,w-20,'body','muted');
    return;
  }
  const titles={screen:tr('Scherm en geluid','Display and sound'),
    boiler:tr('Ketel','Boiler'),status:tr('Systeem','System')};
  text(titles[section],50,10,w-222,'head');
  if (section==='boiler') {
    // Reuse the foreground refresh timer. Only read local Toon entities.
    device('boiler');
    const read=key=>retoon.state('toon.'+key);
    const link=read('boiler_connection')?.state;
    const ot=link==='OpenTherm';
    const connection=ot?link:link==='On/off'?tr('Aan/uit','On/off'):
      link==='Detecting'?tr('Zoeken…','Detecting…'):
      link==='unavailable'?tr('Geen verbinding','Disconnected'):'—';
    const flag=key=>{
      const state=ot && read(key)?.state;
      return state==='on'?tr('Actief','Active'):state==='off'?tr('Uit','Off'):'—';
    };
    const number=(key,unit,precision)=>{
      const value=ot && read(key)?.value;
      return Number.isFinite(value)?value.toFixed(precision).replace('.',tr(',','.'))+unit:'—';
    };
    const fault=ot && read('boiler_fault')?.state;
    const code=fault==='on' && read('fault_code')?.state;
    const error=fault==='off'?tr('Geen','None'):fault!=='on'?'—':
      /^\d{1,3}$/.test(code)?tr('Code ','Code ')+code:tr('Actief','Active');
    const warning=retoon.theme==='night'?'#ff707b':'#ba2336';
    const thermostat=read('thermostat');
    const attrs=thermostat && thermostat.state!=='unavailable'?thermostat.attributes||{}:{};
    const fmt=(v,n,unit)=>Number.isFinite(v)?v.toFixed(n).replace('.',tr(',','.'))+unit:'—';
    const action=['heating','idle','cooling','off'].includes(attrs.hvac_action)?{heating:tr('Verwarmt','Heating'),idle:tr('Rust','Idle'),
      cooling:tr('Koelt','Cooling'),off:tr('Uit','Off')}[attrs.hvac_action]:'—';
    const summary=[
      [tr('Kamer','Room'),fmt(attrs.current_temperature,2,'°')],
      [tr('Doeltemperatuur','Target'),fmt(attrs.temperature,1,'°')],
      [tr('Luchtvochtigheid','Humidity'),fmt(read('humidity')?.value,1,'%')],
      [tr('Installatie','Installation'),action]
    ];
    const top=172, panel=h-top-48;
    const cell=Math.floor((w-16)/4);
    el.box({x:8,y:top-108,w:w-16,h:92,bg:'card',radius:14});
    summary.forEach(([label,value],i)=>{
      const x=8+i*cell;
      el.text(label,{x,y:top-96,w:cell,font:'body',color:'muted',textAlign:'center'});
      el.text(value,{x,y:top-66,w:cell,font:'mid',textAlign:'center'});
    });
    const pressure=number('water_pressure',' bar',1);
    const groups=[
      [tr('Ketelstatus','Boiler status'),[
        [tr('Verbinding','Connection'),connection,link==='unavailable'],
        [tr('Brander','Burner'),flag('flame')],
        [tr('Cv-circuit','Central heating'),flag('heating_active')],
        [tr('Warm water','Hot water'),flag('hot_water_active')],
        [tr('Storing','Fault'),error,fault==='on']]],
      [tr('Metingen','Readings'),[
        [tr('Cv-druk','CH pressure'),pressure==='—' && ot?tr('Niet gemeld','Not reported'):pressure],
        [tr('Aanvoer','Flow'),number('boiler_water','°',1)],
        [tr('Retour','Return'),number('return_water','°',1)],
        [tr('Doel aanvoer','Target flow'),number('flow_setpoint','°',1)],
        [tr('Modulatie','Modulation'),number('modulation','%',0)]]]
    ];
    const width=Math.floor((w-32)/2);
    groups.forEach(([title,rows],i)=>{
      const x=8+i*(width+16);
      el.box({x,y:top,w:width,h:panel,bg:'card',radius:14});
      text(title,x+24,top+22,width-48,'head');
      rows.forEach(([key,value,alert],n)=>{
        const y=top+74+n*Math.floor((panel-76)/5);
        text(key,x+24,y,176,'body','muted');
        el.text(value,{x:x+200,y:y-2,w:width-224,font:'head',textAlign:'right',color:alert?warning:'text'});
      });
    });
    const missing=groups.some(([,rows])=>rows.some(([,v])=>v==='—'));
    const note=missing?tr('—  Geen meetgegevens beschikbaar','—  No data available'):
      pressure==='—'?tr('De ketel geeft geen cv-druk door via OpenTherm.','The boiler is not reporting pressure via OpenTherm.'):'';
    if(note) text(note,12,h-36,w-24,'body','muted');
    return;
  }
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
  const left=24, col=Math.floor((w-64)/2), right=w-left-col;
  const panelH=h-300, split=564, center=Math.floor((split+16+w-8)/2);
  const row=i=>116+i*Math.floor((panelH-120)/2);
  const change=(key,value)=>{
    if (pending) return;
    data[key]=value;message='';refresh();
  };
  const button=(label,x,y,width,fn,bg)=>
    el.button(label,{x,y,w:width,h:48,radius:12,bg},()=>{if(!pending)fn();});
  const centered=(s,x,y,width,font='body',color='muted')=>
    el.text(s,{x,y,w:width,font,color,textAlign:'center'});
  el.box({x:8,y:64,w:split-8,h:panelH,bg:'card',radius:14});
  el.box({x:split+16,y:64,w:w-split-24,h:panelH,bg:'card',radius:14});
  text(tr('Helderheid','Brightness'),left,76,138,'head');
  centered(tr('Dag','Day'),158,78,184);
  centered(tr('Nacht','Night'),360,78,184);
  text(tr('Normaal','Normal'),left,row(0)+12,128,'body','muted');
  text(tr('Gedimd','Dimmed'),left,row(1)+12,128,'body','muted');
  text(tr('Tijd tot dimmen','Dim after'),left,row(2)+12,292,'body','muted');
  const control=(key,start,index,min)=>{
    const y=row(index), value=data[key], delay=key==='dim_after';
    const width=delay?234:184;
    const caption=!delay?value+'%':!value?tr('Nooit','Never'):
      value%60===0&&value>=120?value/60+' min':value+' s';
    centered(caption,start+48,y+10,width-96,'head','text');
    [-1,1].forEach((n,i)=>button(i?'+':'−',start+i*(width-48),y,48,()=>{
      if (!delay) return change(key,clamp(value+n*5,min));
      const delays=[0,5,10,15,20,30,45,60,90,120,180,300,600,900,1800,3600];
      const next=(n>0?delays:delays.reverse()).find(t=>n>0?t>value:t<value);
      if(next!==undefined)change(key,next);
    }));
  };
  control('brightness',158,0,5);
  control('night_brightness',360,0,5);
  control('dim_level',158,1,0);
  control('night_dim_level',360,1,0);
  control('dim_after',310,2,0);
  text(tr('Geluid','Sound'),split+32,76,220,'head');
  text('Volume',split+32,row(0)+12,110,'body','muted');
  text(tr('Tikgeluid','Tap sound'),split+32,row(1)+12,110,'body','muted');
  const names={off:tr('Uit','Off'),click:tr('Klik','Click'),beep:tr('Piep','Beep')};
  const name=Object.prototype.hasOwnProperty.call(names,data.tap)?names[data.tap]:data.tap;
  const caption=name.length>13?name.slice(0,6)+'…'+name.slice(-6):name;
  const start=split+144, end=w-72;
  centered(data.volume+'%',start+48,row(0)+10,end-start-48,'head','text');
  centered(caption,start+48,row(1)+11,end-start-48,name.length>9?'small':'body','text');
  [-1,1].forEach((n,i)=>{
    const x=i?end:start;
    button(i?'+':'−',x,row(0),48,()=>change('volume',clamp(data.volume+n*5,0)));
    button(i?'>':'<',x,row(1),48,()=>{
      const list=data.choices;
      change('tap',list[(list.indexOf(data.tap)+list.length+n)%list.length]);
    });
  });
  button(tr('Voorbeeld','Preview'),center-110,row(2),220,()=>{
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
      if (section!=='screen'||device()?.session!==id||pending||
          data.tap!==tap||data.volume!==volume) return;
      message=device('preview',tap,String(volume))?'':tr('Geen voorbeeld beschikbaar','Preview unavailable');
      refresh();
    },600);
  });
  const y=h-208;
  el.box({x:8,y:y-12,w:w-16,h:136,bg:'card',radius:14});
  text(tr('Thema','Theme'),left,y+10,92,'head');
  const size=Math.floor((w-168)/4);
  [['day',tr('Dag','Day')],['night',tr('Nacht','Night')],['auto',tr('Automatisch','Automatic')],['time',tr('Op tijd','By time')]].forEach(([key,label],i)=>
    button(label,120+i*(size+8),y,size,()=>change('theme_mode',key),key===data.theme_mode?'accent':undefined));
  if(data.theme_mode==='auto')
    text(tr('Volgt de zon via Home Assistant','Follows the sun via Home Assistant'),left,y+70,w-24,'body','muted');
  if(data.theme_mode==='time'){
    const time=(key,label,x)=>{
      const top=y+64, bw=Math.floor((col-244)/4);
      text(label,x,top+12,121,'body','muted');
      const adjust=delta=>{
        const [hour,minute]=data[key].split(':').map(Number);
        const t=(hour*60+minute+delta+1440)%1440;
        change(key,[Math.floor(t/60),t%60].map(n=>String(n).padStart(2,'0')).join(':'));
      };
      [-60,-5,5,60].forEach((delta,i)=>{
        const value=(delta<0?'−':'+')+(Math.abs(delta)===60?tr('1 u','1 h'):'5 m');
        const start=i<2?x+124:x+col-2*bw-6;
        button(value,start+(i%2)*(bw+6),top,bw,()=>adjust(delta));
      });
      el.text(data[key],{x:x+130+2*bw,y:top+10,w:col-136-4*bw,font:'head',textAlign:'center'});
    };
    time('theme_day_from',tr('Dag vanaf','Day starts'),left);
    time('theme_night_from',tr('Nacht vanaf','Night starts'),right);
  }
  text(message,20,h-50,w-270);
  btn(pending?tr('Bezig…','Saving…'):tr('Opslaan','Save'),w-228,h-64,220,()=>{
    if (pending) return;
    if(data.theme_mode==='time' && data.theme_day_from===data.theme_night_from){
      message=tr('Kies verschillende tijden voor dag en nacht','Choose different start times');
      refresh();return;
    }
    const changed=group=>values(group).some((v,i)=>v!==data.original[group][i]);
    const groups=['screen','sound'].filter(changed);
    if(!groups.length) message=tr('Geen wijzigingen','No changes');
    else if(write(groups[0])) {
      pending={next:groups.length===2};
      message='';
    } else message=tr('Probeer het opnieuw','Try again');
    refresh();
  },'accent');
});
