# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the CE Settings app and its private save helper against test data."""
from pathlib import Path
import tempfile, os, sys, json, subprocess
from test_support import run, function

root = Path(__file__).resolve().parents[1]
pkg = root / 'ce-apps/retoon-settings'
assert "apps F003B" in (root/"fonts/mdi.map").read_text()
assert 'lv_color_to_u32(settings_tile_ink())' in (root/'src/ce_settings.h').read_text()
assert 'settings_installed() ? mdi("mdi:apps"' in (root/"src/dash.c").read_text()
assert "mdi:apps" in (pkg/"main.js").read_text()
if '--no-run' not in sys.argv:
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        config = base/'config'
        config.mkdir()
        helper = (pkg/'save').read_text().replace('/mnt/data/toon-os',tmp).replace('/run/toon/',tmp+'/')
        helper = helper.replace('set -eu','set -eu\nmount(){ :; }\nsync(){ :; }')
        def save(*args):
            return subprocess.run(['busybox','sh','-c',helper,'save',*args]).returncode
        ui = config/'ui.conf'
        ui.write_text('dashboard_font=inter\nbrightness=90\ntheme_mode=auto\nnav_info=1\n')
        def screen(revision, mode='time', delay='60', day='07:00', night='22:00'):
            return save('screen',revision,'80','50','30','10',mode,delay,day,night)
        assert screen('90||||auto||||','night')==0
        assert 'nav_info=1' in ui.read_text() and 'dashboard_font=inter' in ui.read_text()
        assert 'night_dim_level=10' in ui.read_text()
        assert screen('90||||auto||||','day')==2
        assert screen('80|50|30|10|night|60|07:00|22:00|',delay='0',day='23:55',night='00:00')==0
        before=ui.read_text()
        assert all(k in before for k in ['dim_after=0','theme_day_from=23:55','theme_night_from=00:00','theme_mode=time'])
        rev='80|50|30|10|time|0|23:55|00:00|'
        for bad in [dict(mode='unknown'),dict(day='24:00'),dict(night='09:60'),dict(day='7:00'),dict(night='07:00'),dict(delay='-1'),dict(delay='99999'),dict(delay='1\nfoo=3')]:
            assert screen(rev,**bad)==1
        assert ui.read_text()==before
        for key in ('dim_after','theme_day_from','theme_night_from'):
            ui.write_text(before.replace(key+'=',key+'=1'))
            assert screen(rev)==2
        sound=config/'sound.conf'
        assert save('sound','||','50','beep')==0
        for bad in ['../bad','missing','other\nvolume=0','']:
            assert save('sound','50|beep|','100',bad)!=0
        assert save('sound','50|beep|','101','off')!=0
        assert sound.read_text()=='volume=50\ntap=beep\n'
        assert save('unknown','||','100','click')!=0
        (base/'update.lock').touch()
        assert save('sound','50|beep|','80','off')!=0
        (base/'update.lock').unlink()
        api=(root/'api.sh').read_text().replace('/mnt/data/toon-os',tmp).replace('/usr/share/toon/ce-apps',str(pkg.parent))
        api=api.replace('/run/toon/',tmp+'/').replace('/etc/init.d/S50toon-ui restart','true')
        api=api.replace('case "$REQUEST_METHOD $PATH_INFO" in','rw(){ :; }\nro(){ :; }\ncase "$REQUEST_METHOD $PATH_INFO" in')
        def theme(body):
            env=dict(os.environ,REQUEST_METHOD='POST',PATH_INFO='/settings/ui',
                     CONTENT_TYPE='application/x-toon',CONTENT_LENGTH=str(len(body)))
            return subprocess.run(['busybox','sh','-c',api],env=env,input=body.encode(),capture_output=True).stdout
        assert b'200 OK' in theme('theme_mode=time\ntheme_day_from=06:15\ntheme_night_from=22:45\n')
        for bad in ['theme_mode=unknown','theme_night_from=24:00','theme_day_from=06:60']:
            assert b'200 OK' not in theme(bad+'\n')
        assert b'200 OK' in theme('brightness=80\n')
        for line in ['theme_mode=time','theme_day_from=06:15','theme_night_from=22:45']:
            assert line in ui.read_text()
        keys = ['theme_'+period+'_'+role for period in ('day','night')
                for role in ('settings_icon','active_bg')]
        for removed in ('theme_day_nav_active', 'theme_night_preset_active'):
            theme(removed+'=#123456\n')
            assert removed not in ui.read_text()
        values = ''.join(key+'=#00abCD\n' for key in keys)
        assert b'200 OK' in theme(values+'dim_night=1\nnight_dim_level=15\n')
        assert all(key+'=#00abCD' in ui.read_text() for key in keys)
        assert b'200 OK' in theme('brightness=80\n')
        before=ui.read_text()
        assert 'dim_night=1' in before and 'night_dim_level=15' in before
        assert all(key+'=#00abCD' in before for key in keys)
        assert b'200 OK' not in theme('dim_night=2\n')
        assert ui.read_text()==before
        for invalid in ('#12345','#1234567','red','#FFFFFF;bad',''):
            assert b'200 OK' not in theme(keys[0]+'='+invalid+'\n')
            assert ui.read_text()==before
        assert b'200 OK' in theme(keys[0]+'=auto\n'+keys[1]+'=#000000\n')
        assert keys[0] not in ui.read_text() and keys[1]+'=#000000' in ui.read_text()
        def request(action,kind='application/x-toon'):
            env=dict(os.environ,REQUEST_METHOD='POST',PATH_INFO='/apps/retoon-settings/'+action,CONTENT_TYPE=kind,CONTENT_LENGTH='0')
            return subprocess.run(['busybox','sh','-c',api],env=env,capture_output=True,check=True).stdout
        assert b'403' in request('install','text/plain')
        assert b'200 OK' in request('install')
        assert (base/'apps/retoon-settings/main.js').read_bytes()==(pkg/'main.js').read_bytes()
        assert b'409' in request('install')
        assert b'200 OK' in request('remove')
        assert not (config/'temperature-manager.allowed').exists()
        assert not (base/'apps/retoon-settings').exists()

js="""
let render, buttons={}, boxes=[], calls=[], current={session:1,tileInk:"#dfe8f2",nl:false,wifi:true,result:0};
let preview, readings={};
function setTimeout(fn){preview=fn;return 1}
function clearTimeout(){preview=null}
const retoon={state(id){return readings[id.slice(5)]},tile(){},screen(fn){render=fn},update(){},device(...args){
 if(!args.length) return current;
 calls.push(args);
 if(args.length>1){current.result=0;return true}
 if(args[0]==='sound')return {sounds:['Custom'],revision:'||'};
 if(args[0]==='screen')return {revision:'||||||||'};
 if(args[0]==='status')return {version:'test',suffix:'test',load:'0.69 / 0.70 / 1.80',memoryUsed:[43*1024,489*1024],storageUsed:[0,100*1024]};
 return true;
}};
let cards=[],bars=[],lines=0,arcs=0,labels=[],inkByText={};
const el={width:992,height:580,text(s,o){labels.push(s);inkByText[s]=o.color},circle(o){if(o.r!==8||o.y!==cards[0]+162)throw Error('hub')},arc(o){
 const [a,b]=[[180,263],[265,299],[301,360]][arcs++%3];
 if(o.start!==a||o.end!==b||o.rounded||o.width!==17||o.r!==86)throw Error("arc");
},line(points,opts){
 if(points.length!==4||opts.width!==4)throw Error("needle");
 if(points.some((v,i)=>!Number.isFinite(v)||v<0||v>=(i%2?this.height:this.width)))throw Error('meter bounds');
 lines++;
},icon(s,o){
 if(o.size==='mid'){
  const name=section?{boiler:'water-boiler',screen:'tune',status:'information-outline'}[section]:'apps';
  if(s!=='mdi:'+name||o.x!==8||o.y!==8||o.color!=='accent')throw Error('heading icon');
  headings++;return;
 }
 if(o.color!==(current.tileInk)||o.align!=='top-mid'||o.size!==(this.height>=568?96:'big'))throw Error('icon alignment')},box(o){
 if(o.radius===16&&o.y!==92+Math.floor(boxes.length/3)*(o.h+16))throw Error('tile spacing');
 if(o.h===258||o.h===126)cards.push(o.y);
 if(o.h===10){
  if(o.y!==cards[0]+366)throw Error('bar offset');
  bars.push(o.w);
 }
 if(o.x<0||o.y<0||o.x+o.w>this.width||o.y+o.h>this.height)throw Error('bounds');
 return this;
},onClick(fn){boxes.push(fn)},button(s,o,fn){
 if(o.x<0||o.y<0||o.x+o.w>this.width||o.y+o.h>this.height)throw Error('bounds '+s);
 if(section==='screen'){
   if(o.h<48||o.w<48)throw Error('touch target '+s);
   if(rects.some(b=>o.x<b.x+b.w&&b.x<o.x+o.w&&o.y<b.y+b.h&&b.y<o.y+o.h))throw Error('overlap '+s);
   rects.push(o);
   if(o.y===this.height-144){
     if(!['−','+'].includes(s))throw Error('time label');
     buttons[(o.x<this.width/2?'day':'night')+s]=fn;
   } else if(s==='+' && o.x<564)buttons.delayPlus=fn;
   else if(s==='−' && o.x<564)buttons.delayMinus=fn;
 }
 buttons[s]=fn;
}};
let headings,rects;
function draw(){
 rects=[];cards=[];headings=0;buttons={};boxes=[];labels=[];render(el);
 const title=section===null?'CE Settings':section==='screen'?'Display and sound':section==='boiler'?'Boiler':'Systeem';
 if(section==='status'){
  const [top,left,right]=cards;
  if(cards.length!==3||top<56||left!==right||left!==top+274||Math.abs(el.height-left-126-top)>1)throw Error('status centering');
 }
 if(headings!==1||labels[0]!==title || (section && labels.includes('CE Settings')))throw Error('title '+labels[0]);
}
""" + (pkg/'main.js').read_text() + """
draw();if(boxes.length!==6)throw Error('tiles');
boxes[0]();boxes[1]();boxes[3]();if(buttons['Web admin'])throw Error('duplicate admin');
if(calls.map(c=>c[0]).join()!=='presets,week,wifi')throw Error('launch');
boxes[4]();draw();
if(buttons.Save||!labels.includes('—')||calls.pop().join()!=='boiler')throw Error('boiler read');
readings={thermostat:{state:'heat',attributes:{current_temperature:22.28,temperature:22,hvac_action:'heating'}},
          humidity:{value:48.5},boiler_connection:{state:'OpenTherm'},water_pressure:{value:1.6},boiler_water:{value:63.2},
          modulation:{value:0},flame:{state:'on'},boiler_fault:{state:'on'},fault_code:{state:'42'}};
draw();
if(!['22.28°','22.0°','48.5%','Heating','1.6 bar','63.2°','0%','Active','Code 42'].every(t=>labels.includes(t)))throw Error('measurements');
delete readings.water_pressure; draw();
if(!labels.includes('Not reported')||labels.includes('0.0 bar'))throw Error('pressure absent');
readings.boiler_fault.state='off';draw();
if(!labels.includes('None')||labels.includes('Code 42'))throw Error('fault cleared');
for (const state of ['unavailable','On/off','Detecting']){
 readings.boiler_connection.state=state; draw();
 if(labels.includes('1.6 bar')||labels.includes('None')||labels.includes('Active'))throw Error('stale status');
}
if(!ceBack())throw Error('boiler close');
draw();boxes[2]();draw();buttons.Save();if(pending)throw Error('unchanged');
buttons.Preview();if(preview)throw Error('off preview');
buttons['+']();buttons['>']();draw();buttons.Preview();preview();
if(calls.pop().join()!=='preview,click,75')throw Error('preview');
buttons.Save();if(calls.pop().join()!=='sound,||,75,click')throw Error('sound only');
current.result=1;draw();buttons.Day();buttons['+']();buttons.Save();
if(calls.pop().join()!=='screen,||||||||,80,80,10,10,day,0,07:00,20:00')throw Error('screen');
if(!ceBack()||!section)throw Error('close during save');
current.result=1;draw();if(calls.pop().join()!=='sound,||,75,off')throw Error('sound after display');
current.result=-2;draw();if(!message.includes('sound not saved'))throw Error('partial');
if(buttons.Back||!ceBack()||ceBack())throw Error('back');
draw();boxes[2]();draw();el.height=540;
current.result=1;draw();buttons['By time']();buttons.Save();
if(calls.pop().join()!=='screen,||||||||,80,80,10,10,time,0,07:00,20:00')throw Error('time');
current.result=1;draw();buttons['By time']();draw();
if(!labels.includes('07:00')||!labels.includes('20:00'))throw Error('schedule');
buttons['day+']();draw();
if(data.theme_day_from!=='07:30'||data.theme_night_from!=='20:00')throw Error('day step');
buttons['day−']();draw();
data.theme_night_from='23:30';buttons['night+']();draw();
if(!labels.includes('00:00')||data.theme_day_from!=='07:00')throw Error('midnight');
buttons['night−']();draw();if(!labels.includes('23:30'))throw Error('previous day');
data.theme_night_from='23:55';buttons['night+']();draw();
if(!labels.includes('00:25'))throw Error('custom start');
data.theme_night_from='07:00';buttons.Save();if(pending||!message)throw Error('equal');
buttons.delayPlus();draw();if(!labels.includes('5 s'))throw Error('dim');
buttons.delayMinus();draw();if(!labels.includes('Never'))throw Error('never');
current.session++;current.tileInk="#283040";current.nl=true;el.height=540;draw();boxes[5]();draw();if(lines!==3||arcs!==9||!['0,69','0,70','1,80','Normaal','Verhoogd','Hoog','Dataopslag','43 / 489 MiB · 9% in gebruik','0 / 100 MiB · 0% in gebruik'].every(s=>labels.includes(s)))throw Error('meters');
if(bars.join()!=='444,39,444')throw Error('used bars');
function colors(expected){
 if(['Normaal','Verhoogd','Hoog'].some((s,i)=>inkByText[s]!==expected[i])||
    ['0,69','0,70','1,80'].some(s=>inkByText[s]!=='text'))throw Error('load colors');
}
colors(['#117442','#a44900','#ba2336']);
retoon.theme='night';el.height=580;
if(buttons.Vernieuwen||buttons.Refresh)throw Error('manual refresh');
draw();
colors(['#55d69a','#ffc45b','#ff707b']);
if(calls.filter(c=>c[0]==='status').length!==2||lines!==6||arcs!==18)throw Error('refresh');
if(buttons.Terug||!ceBack()||ceBack())throw Error('terug');draw();if(buttons.Webbeheer)throw Error('duplicate beheer');
"""
q=Path(os.environ['QUICKJS_DIR'])
run(r"""
#include <quickjs.h>
#include <stdio.h>
#include <string.h>
int main(void){
 JSRuntime *rt=JS_NewRuntime();
 JSContext *ctx=JS_NewContext(rt);
 const char *js=APP_JS;
 JSValue r=JS_Eval(ctx,js,strlen(js),"settings.js",JS_EVAL_TYPE_GLOBAL);
 if(JS_IsException(r)){JSValue e=JS_GetException(ctx);fprintf(stderr,"%s\n",JS_ToCString(ctx,e));return 1;}
 JS_FreeValue(ctx,r);JS_FreeContext(ctx);JS_FreeRuntime(rt);
}
""".replace('APP_JS',json.dumps(js,ensure_ascii=False)),[str(q/'libquickjs.a'),'-lm','-ldl','-lpthread'])

run('''
#include <assert.h>
#include <stdint.h>
#include <stdbool.h>
static bool status_visible, status_paused, dimmed, active=true;
static uint32_t status_sampled, now;
static int draws;
static bool settings_active(void){return active;}
static bool dash_is_dimmed(void){return dimmed;}
static uint32_t now_ms(void){return now;}
static void draw_screen(void){draws++;status_sampled=now;status_paused=false;}
''' + function((root/'src/ce_settings.h').read_text(),'settings_status_poll') + '''
int main(void){
 now=40000;settings_status_poll();assert(!draws);
 status_visible=true;status_sampled=UINT32_MAX-100;
 now=status_sampled+29999;settings_status_poll();assert(!draws);
 now++;settings_status_poll();settings_status_poll();assert(draws==1);
 dimmed=true;now+=60000;settings_status_poll();assert(draws==1);
 dimmed=false;settings_status_poll();assert(draws==2);
 active=false;now+=30000;settings_status_poll();assert(draws==2);
 status_visible=false;active=true;settings_status_poll();assert(draws==2);
}
''')

run('''
#include <assert.h>
#include <stddef.h>
static int saving_session=1,settings_session=1,save_result,screen_app=1,settings_app=1;
static void draw_screen(void){assert(!saving_session);saving_session=2;}
''' + function((root/'src/ce_settings.h').read_text(),'settings_saved') + '''
int main(void){
 settings_saved(0,NULL,NULL);assert(saving_session==2 && save_result==1);
 settings_saved(2,NULL,NULL);assert(!saving_session && save_result==1);
}
''')
