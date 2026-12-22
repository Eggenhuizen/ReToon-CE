# SPDX-License-Identifier: GPL-2.0-or-later
"""Run the CE heating adapter, QuickJS app and CGI against temporary files."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from test_support import function, run

root = Path(__file__).resolve().parents[1]
package = root / 'ce-apps/retoon-temperature'
if '--no-run' not in sys.argv:
    with tempfile.TemporaryDirectory() as temp:
        data = Path(temp)
        config = data / 'config'
        config.mkdir()
        (config/'thermostat.json').write_text('{"keep":true}')
        script = (root/'api.sh').read_text().replace('/mnt/data/toon-os', temp)
        script = script.replace('/usr/share/toon/ce-apps',str(package.parent))
        script = script.replace('/run/toon/',temp + '/').replace('/etc/init.d/S50toon-ui restart', 'true')
        script = script.replace('case "$REQUEST_METHOD $PATH_INFO" in', 'rw(){ :; }\nro(){ :; }\ncase "$REQUEST_METHOD $PATH_INFO" in')
        def request(action, body='', kind='application/x-toon'):
            env = dict(os.environ, REQUEST_METHOD='POST' if action else 'GET',
                       CONTENT_LENGTH=str(len(body)), CONTENT_TYPE=kind,
                       PATH_INFO='/apps/retoon-temperature/'+action if action else '/apps')
            return subprocess.run(['busybox','sh','-c',script],env=env,input=body.encode(),
                                  capture_output=True,check=True).stdout
        def installed():
            return json.loads(request('').split(b'\r\n\r\n')[1])
        consent='allow-heating-presets-and-week'
        assert b'403' in request('install',kind='text/plain')
        assert b'200 OK' in request('install')
        assert not installed()[0].get('heatingAllowed')
        assert b'403' in request('grant')
        assert b'200 OK' in request('grant', consent)
        assert installed()[0]['heatingAllowed']
        assert b'200 OK' in request('revoke')
        assert not installed()[0].get('heatingAllowed')
        (data/'apps/retoon-temperature/main.js').write_text('changed')
        assert b'409' in request('grant', consent)
        assert b'200 OK' in request('remove')
        assert not installed()
        assert (config/'thermostat.json').read_text()=='{"keep":true}'
        print('PASS CE install, grant, revoke, package identity and removal')

head = r"""
#include <stdio.h>
#include <stdlib.h>
#include <assert.h>
#include <string.h>
#include <stdbool.h>
#include <limits.h>
#include <quickjs.h>
#include <cjson/cJSON.h>
#define PROGRAM_CONF "heating.json"
#define PROGRAM_LOCK "heating.lock"
#define PROGRAM_GRANT "allow"
"""
adapter=(root/'src/temperature.c').read_text().replace('#include "dashboard.h"','')
dash=(root/'src/dash.c').read_text()
apps=(root/'src/apps.c').read_text()
bridge=apps[apps.index('static JSValue heating_api('):apps.index('/* drawn again from apps_poll')]
stubs=r"""
static int session=1, manager=1, screen_win;
static int calling_app=1;
static int app_of(JSContext *ctx) { return calling_app; }
static bool temperature_editing(void) {return true;}
#define LV_OBJ_FLAG_HIDDEN 1
static int lv_obj_has_flag(int o, int f){return 0;}
"""
test=r"""
static void write_file(const char *file, const char *txt) {
    FILE *f=fopen(file,"w"); assert(f); fputs(txt,f); fclose(f);
}
int main(void) {
    char dir[]="/tmp/ce-heat-XXXXXX";
    assert(mkdtemp(dir) && !chdir(dir));
    write_file(PROGRAM_CONF,"{\"outside_entity\":\"private\",\"presets\":{\"home\":18,\"extra\":55},\"hot_water\":{\"program_enabled\":true}}");
    assert(!heating_read());
    write_file(PROGRAM_GRANT,"");
    char *s = heating_read();
    assert(s && !strstr(s,"private") && !strstr(s,"extra") && !strstr(s,"hot_water"));
    free(s);
    int busy=open(PROGRAM_LOCK,O_RDWR|O_CREAT,0600);
    assert(busy>=0 && !flock(busy,LOCK_EX|LOCK_NB));
    assert(!strcmp(heating_write("home","18.5"),"error"));
    close(busy);
    assert(!strcmp(heating_write("hot_water","{}"),"invalid"));
    assert(!strcmp(heating_write("home","31"),"invalid"));
    assert(!strcmp(heating_write("program_enabled","true"),"invalid"));
    assert(!strcmp(heating_write("program","[[],[],[],[],[],[]]"),"invalid"));
    assert(!strcmp(heating_write("program","[[[\"07:00\",\"home\"],[\"07:00\",\"away\"]],[],[],[],[],[],[]]"),"invalid"));
    assert(!strcmp(heating_write("program","[[[\"24:00\",\"home\"]],[],[],[],[],[],[]]"),"invalid"));
    assert(!strcmp(heating_write("home","18.5"),"ok"));
    cJSON *doc = program_read();
    assert(field(field(doc,"presets"),"extra")->valueint==55 && field(doc,"hot_water"));
    cJSON_Delete(doc);
    free(heating_read());
    write_file(PROGRAM_CONF,"{\"presets\":{\"home\":17}}");
    assert(!strcmp(heating_write("home","20"),"conflict"));
    free(heating_read());
    unlink(PROGRAM_GRANT);
    assert(!strcmp(heating_write("home","20"),"denied"));
    write_file(PROGRAM_GRANT,"");
    JSRuntime *rt=JS_NewRuntime();
    JSContext *ctx=JS_NewContext(rt);
    JSValue g=JS_GetGlobalObject(ctx), host=JS_NewObject(ctx);
    JS_SetPropertyFunctionList(ctx,host,heating_functions,sizeof(heating_functions)/sizeof(heating_functions[0]));
    JS_SetPropertyStr(ctx,g,"cap",host);
    JS_FreeValue(ctx,g);
    calling_app=2;
    assert(JS_IsNull(heating_api(ctx,JS_UNDEFINED,0,NULL)));
    calling_app=1;
    const char *js=APP_JS;
    JSValue result=JS_Eval(ctx,js,strlen(js),"main.js",JS_EVAL_TYPE_GLOBAL);
    if(JS_IsException(result)) {
        JSValue exc=JS_GetException(ctx);
        fprintf(stderr,"%s\n",JS_ToCString(ctx,exc));
        return 1;
    }
    JS_FreeValue(ctx,result);
    JS_FreeContext(ctx); JS_FreeRuntime(rt);
    doc=program_read();
    assert(field(field(doc,"presets"),"home")->valuedouble==17.5);
    assert(cJSON_IsTrue(field(doc,"program_enabled")));
    assert(strstr(cJSON_GetStringValue(cJSON_GetArrayItem(cJSON_GetArrayItem(cJSON_GetArrayItem(field(doc,"program"),0),0),0)),"07:05"));
    cJSON_Delete(doc);
    heating_forget();
    unlink(PROGRAM_CONF); unlink(PROGRAM_GRANT); unlink(PROGRAM_LOCK);
    assert(!chdir("/") && !rmdir(dir));
    puts("PASS CE field restrictions, conflict, revocation and QuickJS editor");
}
"""
mock="""
let render, buttons=[], tiles=[];
const retoon={heating:cap, theme:'day',tile(){},screen(fn){render=fn;},update(){}};
let heading, rim, programLabel, track, knob;
const el={width:992,height:580,icon(s,o){
 if(s!==(page==='presets'?'mdi:thermometer':'mdi:calendar-week')||o.x!==(page==='week'?296:8)||o.size!=='mid')throw Error('heading icon');
 heading=o;
},text(s,o){
 if(s==='Program on'||s==='Program off')programLabel=s;
 if(o.y===10 && (!heading||o.x<heading.x+32||o.x+o.w>this.width-156))throw Error('heading bounds');
 if(s.startsWith('Changes also apply') && (o.y<tiles[3]+160||o.y+32>this.height))throw Error('hint');
},box(o){
 if(o.w===72&&o.h===64)return {onClick:fn=>{rim={...o,fn};}};
 if(o.h===160)tiles.push(o.y);
 if(o.w===46&&o.h===24)track=o;
 if(o.w===18&&o.h===18&&o.bg==='#ffffff')knob=o;
 if(o.w===270&&o.h===54)return {onClick:fn=>{
   const on=programLabel==='Program on';
   if(!programLabel||o.x+o.w!==this.width||o.y!==this.height-60||o.y<418)throw Error('switch position');
   if(track.bg!==(on?'#188448':'#687586')||track.x!==this.width-60||track.y!==o.y+15||
      knob.x!==track.x+(on?25:3)||knob.y!==track.y+3)throw Error('Classic switch');
   buttons.push([programLabel,fn]);
   programLabel=track=knob=null;
 }};
 return this;
},onClick(){},button(s,o,fn){
 if(s===''){
   if(!rim||rim.fn!==fn||o.w!==50||o.h!==50||o.radius!==25||
      o.x!==rim.x+11||o.y!==rim.y+7||rim.x+72>this.width||rim.y+64>this.height)
     throw Error('round step bounds');
   s=(rim.y-tiles[tiles.length-1]===11)?'+':'−';
   buttons.push(['rim '+s,rim.fn]);
   rim=null;
 }
 if(o.x<0||o.y<0||o.x+o.w>this.width||o.y+o.h>this.height) throw Error('bounds '+s);
 if(o.y===0 && (o.h!==48||o.x+o.w>this.width-156))throw Error('close overlap '+s);
 if(s==='Weekly schedule' && (o.x!==288||o.y!==0))throw Error('schedule tab');
 if(s==='Presets' && o.y===0 && o.x!==0)throw Error('presets tab');
 buttons.push([s,fn]);
}};
function tap(s,n=0){
 buttons=[]; render(el);
 const item=buttons.filter(b=>b[0]===s)[n];
 if(!item) throw Error('Missing button '+s+' '+buttons.map(b=>b[0]));
 item[1]();
}
"""
steps="""
for(const h of [540,580]){
 el.height=h;tiles=[];render(el);
 if(tiles.length!==4||tiles[0]!==tiles[1]||tiles[2]!==tiles[3]||
    tiles[2]-tiles[0]!==177||Math.abs(tiles[0]+tiles[3]+160-h)>1)throw Error('preset centering');
}
tap('+',1); tap('rim −',1); tap('rim +',1); tap('Weekly schedule');
el.width=768;el.height=540;render(el);el.width=992;el.height=580;
tap('Mon'); tap('+ Transition');
for (const d of '0700') tap(d);
tap('Apply'); tap('07:00'); tap('+ 5 min'); tap('Apply');
tap('Remove'); tap('Undo'); tap('Week overview'); tap('Program off'); tap('Program on'); tap('Program off');
retoon.theme='night'; render(el); tap('Presets'); render(el);
tap('Weekly schedule');tap('Mon');tap('+ Transition');
if(!ceBack()||page!=='day'||edit||!ceBack()||page!=='week'||!ceBack()||page!=='presets'||ceBack())throw Error('close path');
"""
js=mock+(package/'main.js').read_text()+steps
q=Path(os.environ['QUICKJS_DIR'])
os.environ['CFLAGS']=os.environ.get('CFLAGS','')+' -I'+str(q)
run(head+function(dash,'dash_read_json')+adapter+stubs+bridge+
    test.replace('APP_JS',json.dumps(js,ensure_ascii=False)),[str(q/'libquickjs.a'),'-lcjson','-lm','-ldl','-lpthread'])
