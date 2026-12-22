# SPDX-License-Identifier: GPL-2.0-or-later
"""Keep classic layout and warnings, hide redundant status text."""
from pathlib import Path
from test_support import run

src = (Path(__file__).parent / '../src/dash.c').read_text()
start = src.index('bool own_classic = c->classic && c->act_icon')
logic = src[start:src.index('set_text(c->action, quiet', start)]
assert 'set_text(c->action, quiet ? "" : buf);' in src
assert 'lv_obj_set_style_text_opa(c->act_icon, idle ? LV_OPA_TRANSP : LV_OPA_COVER' in src
assert 'mdi:radiator' not in src and 'c->radiator' not in src
assert 'mdi(cooling ? "mdi:snowflake" : "mdi:fire", "")' in src
for icon in ('target_icon', 'c->act_icon'):
    assert f'lv_obj_set_width({icon}, S(26))' in src
    assert f'lv_obj_set_style_text_align({icon}, LV_TEXT_ALIGN_CENTER, 0)' in src
assert 'lv_obj_set_size(c->action, w - 2 * S(62), lv_font_get_line_height(f_body))' in src
run("""
#include <stdbool.h>
#include <string.h>
#include <assert.h>
struct card { bool classic, act_icon; const char *ent; };
#define ent_num(e, key, fallback) missing
int main(void) {
    const char *actions[]={"heating","idle","cooling","off",NULL};
    for (int i=0; i<16; i++) for (int j=0; j<5; j++) {
        struct card card={i&1, i&2, i&4 ? "toon.thermostat" : "climate.remote"};
        struct card *c=&card;
        const char *a=actions[j];
        bool heating=j==0, off=j>=3, missing=i&8;
        """ + logic + """
        assert(idle==((i&7)==7 && j==1));
        assert(quiet==(((i&7)==7 && j==0) || (i==7 && j==1)));
    }
}
""")

from test_support import function
run("""
#include <assert.h>
#include <stdio.h>
#include <math.h>
#include <string.h>
struct card { int classic; const char *ent; };
""" + function(src, 'target_text') + """
int main(void){
    char label[32];
    struct card c={1,"toon.thermostat"};
    target_text(&c,label,sizeof(label),20);
    assert(!strcmp(label,"20°C"));
    target_text(&c,label,sizeof(label),20.5);
    assert(!strcmp(label,"20.5°C"));
    c.classic=0;
    target_text(&c,label,sizeof(label),20);
    assert(!strcmp(label,"20.0°"));
}
""", ['-lm'])

classic = function(src, 'thermostat_classic')
assert 'mdi:calendar-clock' not in classic
assert classic.index('c->info = text') < classic.index('c->prog = box')
assert 'if (!read_only)' in classic.split('if (show_program)')[1]
assert 'lv_obj_add_event_cb(area, on_prog, LV_EVENT_CLICKED, c)' in classic
assert 'on ? LV_ALIGN_RIGHT_MID : LV_ALIGN_LEFT_MID' in function(src, 'card_update')
assert 'int lift = own ? S(8) : 0;' in classic
assert 'CL_TOP - lift' in classic
assert 'y += LV_MAX(0, spare) / 2 - lift;' in classic
assert classic.index('lv_obj_set_pos(c->steps') < classic.index('int lift')
# The dimmed copy uses the same layout even when the controls are hidden.
shift = classic.index('if (stacked && with_row)\n\t\ty -= LV_CLAMP(0, spare / 2, S(8));')
assert classic.index('CL_TOP - lift') < shift < classic.index('c->big = text')
assert shift < classic.index('lv_obj_align(c->steps, LV_ALIGN_TOP_RIGHT')
assert classic.index('lv_obj_set_pos(c->btns') < shift
