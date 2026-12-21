# SPDX-License-Identifier: GPL-2.0-or-later
"""Only built-in Classic presets share the active navigation fill."""
from pathlib import Path
from test_support import function, run

src = (Path(__file__).parent / '../src/dash.c').read_text()
assert 'lv_obj_set_style_bg_opa(b, NAV_SELECTION_OPA, LV_STATE_CHECKED)' in src
options = function(src, 'set_options')
assert '!classic_preset(c)' in options
block = options.split('if (classic_preset(c)) {')[1].split('} else if')[0]
run(r"""
#include <assert.h>
#include <stdbool.h>
#include <string.h>
struct card { bool classic; const char *ent, *feature; };
typedef unsigned lv_color_t;
#define C_ACCENT 1
#define C_SIDEBAR 2
#define C_TEXT 3
#define NAV_SELECTION_OPA 60
#define lv_color_hex(x) (x)
#define lv_color_to_u32(x) (x)
#define ui_text_on(x) 4
#define lv_color_mix(a,b,c) ((a)*1000+(b)*100+(c))
#define lv_obj_set_style_bg_color(o,col,state) bg=(col)
#define lv_obj_set_style_border_width(o,width,state) border=(width)
#define lv_obj_set_style_text_color(o,col,state) fg=(col)
""" + function(src, 'classic_preset') + r"""
int main(void) {
    struct card card = {true,"toon.thermostat","climate-preset-modes"};
    assert(classic_preset(&card));
    card.classic=false; assert(!classic_preset(&card));
    card.classic=true; card.ent="climate.airco"; assert(!classic_preset(&card));
    card.ent="toon.thermostat"; card.feature="climate-hvac-modes"; assert(!classic_preset(&card));
    for (int on=0; on<=1; on++) {
        unsigned bg=0, border=3, fg=0;
""" + block + r"""
        assert(bg==1260 && border==0 && fg==(on ? 4 : C_TEXT));
    }
}
""")
