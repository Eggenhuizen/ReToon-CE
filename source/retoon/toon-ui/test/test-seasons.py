# SPDX-License-Identifier: GPL-2.0-or-later
"""CE Seasons 2026-12-25: exercise the real QuickJS script and app lifecycle."""
from pathlib import Path
import json, os, subprocess, tempfile, struct
from test_support import run
root = Path(__file__).resolve().parents[1]
pkg = root / 'ce-apps/retoon-seasons'
manifest = json.loads((pkg/'manifest.json').read_text())
defaults = {v['key']: v['default'] for v in manifest['settings'] if v['type']=='bool'}
assert len(defaults)==12 and all(defaults.values())
js = (pkg/'main.js').read_text()
frames = json.loads(js.split('const frames = ')[1].split(';')[0])
for key in defaults:
    for mode in ('day','night'):
        name=key+'-'+mode
        for i,(x,y,w,h) in enumerate(frames[name]):
            assert x>=0 and y>=0 and x+w<=1024 and y+h<=530
            b=(pkg/f'{name}-{i}.png').read_bytes()
            assert struct.unpack('>II',b[16:24])==(w,h) and b[25]==6
with tempfile.TemporaryDirectory() as tmp:
    base=Path(tmp)
    (base/'config').mkdir()
    api=(root/'api.sh').read_text().replace('/mnt/data/toon-os',tmp).replace('/usr/share/toon/ce-apps',str(pkg.parent))
    api=api.replace('/run/toon/',tmp+'/').replace('/etc/init.d/S50toon-ui restart','true')
    api=api.replace('case "$REQUEST_METHOD $PATH_INFO" in','rw(){ :; }\nro(){ :; }\ncase "$REQUEST_METHOD $PATH_INFO" in')
    def send(action,kind='application/x-toon'):
        env=dict(os.environ,REQUEST_METHOD='POST',PATH_INFO='/apps/retoon-seasons/'+action,CONTENT_TYPE=kind,CONTENT_LENGTH='0')
        return subprocess.run(['busybox','sh','-c',api],env=env,capture_output=True,check=True).stdout
    assert b'403' in send('install','text/plain')
    assert b'200 OK' in send('install') and b'409' in send('install')
    for f in pkg.iterdir():
        assert (base/'apps'/pkg.name/f.name).read_bytes()==f.read_bytes()
    assert b'200 OK' in send('remove') and not (base/'apps'/pkg.name).exists()
js = """
let draw, onChange, tick, updates=0, now=[2026,11,25];
const Clock=Date;
Date=class extends Clock {constructor(...a){super(...(a.length?a:now))}};
const retoon={tile:f=>draw=f,onSettings:f=>onChange=f,update:()=>updates++,settings:DEFAULTS};
function setInterval(f,ms){if(ms<60000)throw Error('poll');tick=f}
""".replace('DEFAULTS',json.dumps(defaults))+js+"""
function check(y,m,d,key){
 const got=holiday(new Date(y,m-1,d),retoon.settings);
 if(got!==key)throw Error([y,m,d,key,got].join('/'));
}
check(2025,4,26,'king');check(2025,4,27,null);check(2026,4,27,'king');
check(2027,3,26,'friday'); check(2027,3,28,'easter');check(2027,3,29,'easter');
check(2027,5,6,'ascension');check(2027,5,16,'pentecost');check(2027,5,17,'pentecost');
check(2016,5,5,null);check(2120,1,1,'newyear');
check(2026,12,24,null);check(2026,12,26,'christmas');check(2026,12,27,null);
check(2026,12,31,'newyear');check(2027,1,1,'newyear');check(2027,1,2,null);
check(2028,2,29,null);check(2027,11,11,'martin');check(2027,2,14,'valentine');
check(2027,10,31,'halloween');check(2027,12,5,'nicholas');check(2027,5,5,'liberation');
check(2157,5,5,'liberation');retoon.settings.liberation=false;check(2157,5,5,'ascension');retoon.settings.liberation=true;
for (const key of Object.keys(retoon.settings)){
 let seen=false;
 for(let day=1;day<=365;day++){
   const date=new Date(2027,0,day);
   if(holiday(date,retoon.settings)!==key)continue;
   seen=true;checkDisabled(key,date);
 }
 if(!seen)throw Error(key)
}
function checkDisabled(key,date){
 retoon.settings[key]=false;
 if(holiday(date,retoon.settings)!==null)throw Error('disabled '+key);
 retoon.settings[key]=true;
}
let pics=[];
const el={width:1024,height:530,image:o=>pics.push(o.file)};
for(const theme of ['night','day']){
 retoon.theme=theme;pics=[];draw(el);
 if(!pics.length||!pics.every(f=>f.startsWith('christmas-'+theme)))throw Error('palette')
}
checkDisabled('christmas',new Date());
checkToggle();
function checkToggle(){
 retoon.settings.christmas=false;onChange();pics=[];draw(el);
 if(pics.length||updates!==1)throw Error('off');
 retoon.settings.christmas=true;onChange();tick();
 if(updates!==2)throw Error('on');
 now=[2026,11,27];tick();pics=[];draw(el);
 if(pics.length||updates!==3)throw Error('rollover');
}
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
 JSValue r=JS_Eval(ctx,js,strlen(js),"seasons.js",JS_EVAL_TYPE_GLOBAL);
 if(JS_IsException(r)){JSValue e=JS_GetException(ctx);fprintf(stderr,"%s\n",JS_ToCString(ctx,e));return 1;}
 JS_FreeValue(ctx,r);JS_FreeContext(ctx);JS_FreeRuntime(rt);
}
""".replace('APP_JS',json.dumps(js,ensure_ascii=False)),[str(q/'libquickjs.a'),'-lm','-ldl','-lpthread'])
print('PASS CE Seasons calendar, settings, installation and artwork')
