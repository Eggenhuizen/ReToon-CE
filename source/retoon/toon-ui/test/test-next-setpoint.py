# SPDX-License-Identifier: GPL-2.0-or-later
"""Use the configured next temperature while preserving boiler status messages."""
from pathlib import Path
from test_support import run
src=(Path(__file__).parent/'../src/local.c').read_text()
assert src.index('control_poll();') < src.index('sp ? next_setpoint')
assert src.index('tr("Temporary until %s")') < src.index('if (degrees > 0) format_next')
run(r"""
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <stdbool.h>
#include <math.h>
#include <cjson/cJSON.h>
#define tr(s) "Om %s op %s"
""" + src[src.index('static const char *const next_names'):src.index('void local_poll(void)')] + r"""
int main(void) {
    cJSON *doc=cJSON_Parse("{\"presets\":{\"home\":19.5,\"sleep\":20},\"presets_cool\":{\"home\":24}}");
    read_next_degrees(doc);
    cJSON_Delete(doc);
    char out[64];
    format_next(out,sizeof(out),"07:00",next_setpoint("home",false));
    assert(!strcmp(out,"Om 07:00 op 19.5°C"));
    format_next(out,sizeof(out),"23:00",next_setpoint("sleep",false));
    assert(!strcmp(out,"Om 23:00 op 20°C"));
    assert(next_setpoint("home",true)==24);
    assert(!next_setpoint("missing",false));
    read_next_degrees(NULL);
    assert(!next_setpoint("home",false));
}
""", ['-lcjson','-lm'])

off=src[src.index('bool known = !file_value(BOILER, "program_enabled"'):src.index('set_num_attr(e, "program",')]
run(r'''
#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
#define file_value(a,b,c,d) missing
#define set_num_attr(a,b,c) enabled=(c)
#define tr(s) "Programma uit"
int main(void){
 for(int i=0;i<8;i++){
   bool missing=i&1,flag[]={i&2},enabled;
   char buf[]={i&4?'1':'0',0},classic_next[96]="prior";
''' + off + r'''
   assert(enabled==(!missing && (i&4)));
   assert(!strcmp(classic_next,i==0?"Programma uit":"prior"));
 }
}
''')
