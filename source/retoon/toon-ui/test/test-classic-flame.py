# SPDX-License-Identifier: GPL-2.0-or-later
"""Keep classic layout and warnings, hide redundant status text."""
from pathlib import Path
from test_support import run

src = (Path(__file__).parent / '../src/dash.c').read_text()
start = src.index('bool own_classic = c->classic && c->act_icon')
logic = src[start:src.index('set_text(c->action, quiet', start)]
assert 'set_text(c->action, quiet ? "" : buf);' in src
assert 'lv_obj_set_style_text_opa(c->act_icon, idle ? LV_OPA_TRANSP : LV_OPA_COVER' in src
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
