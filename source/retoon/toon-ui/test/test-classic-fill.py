# SPDX-License-Identifier: GPL-2.0-or-later
"""Only built-in Classic presets share the active navigation fill."""
from pathlib import Path
from test_support import function, run

src = (Path(__file__).parent / '../src/dash.c').read_text()
assert 'lv_obj_set_style_bg_color(b, home_selection_fill(), LV_STATE_CHECKED)' in src
assert 'lv_color_hex(i == cur ? C_ACCENT : C_TEXT)' in src
classic = function(src, 'thermostat_classic')
assert 'step_width -= step_inset;' in classic
assert '-dir * step_inset, 0)' in classic
assert 'lv_obj_align(lv_obj_get_child(b, 0), LV_ALIGN_CENTER, 0, -S(4))' in classic
assert 'bool stacked = own && large' in classic
assert "spare / 2 - S(9), stacked && with_row ? S(24) : S(8)" in classic
assert 'dir > 0 ? LV_ALIGN_TOP_MID : LV_ALIGN_BOTTOM_MID' in classic
assert 'lv_obj_align(c->steps, LV_ALIGN_TOP_RIGHT' in classic
assert 'step_height = stacked ? S(50) : CL_STEP;' in classic
assert 'column_h = step_height + S(56);' in classic
assert 'step_width = stacked ? step_height :' in classic
assert 'lv_obj_set_size(b, step_width, step_height)' in classic
assert 'classic_step_feedback(b, step_width, step_height)' in classic
assert 'LV_ALIGN_TOP_RIGHT, -S(19)' in classic
compact_target = classic.index('if (stacked && with_row)\n\t\ty -= S(9);')
assert classic.index('lv_obj_align(c->steps, LV_ALIGN_TOP_RIGHT') < compact_target < classic.index('c->target = text')
assert 'lv_obj_add_flag(c->steps, LV_OBJ_FLAG_HIDDEN)' in classic
options = function(src, 'set_options')
assert '!classic_preset(c)' in options
block = options.split('if (classic_preset(c)) {')[1].split('} else if')[0]
run(r"""
#include <assert.h>
#include <stdint.h>
#include <stdbool.h>
#include <string.h>
struct card { bool classic; const char *ent, *feature; };
typedef unsigned lv_color_t;
typedef struct { unsigned bg, filter; int radius, dx, dy; } lv_obj_t;
#define LV_CLAMP(lo,x,hi) ((x)<(lo)?(lo):(x)>(hi)?(hi):(x))
#define LV_RADIUS_CIRCLE 32767
#define lv_obj_set_style_radius(o,v,state) ((o)->radius=(v))
#define lv_obj_set_style_transform_width(o,v,state) ((o)->dx=(v))
#define lv_obj_set_style_transform_height(o,v,state) ((o)->dy=(v))
#define LV_STATE_PRESSED 32
#define LV_OPA_TRANSP 0
static unsigned accent_value = 1;
static bool day;
#define dash_theme_day() day
#define C_ACCENT accent_value
#define UI_AUTO_COLOR (~0u)
static unsigned C_SETTINGS_ICON=UI_AUTO_COLOR, C_ACTIVE_BG=UI_AUTO_COLOR;
#define C_SIDEBAR 2
#define C_TEXT 3
#define C_CARD_HI 4
#define C_MUTED 5
#define lv_color_hex(x) (x)
#define lv_color_to_u32(x) (x)
#define lv_color_mix(a,b,c) ((a)*1000+(b)*100+(c))
#define lv_obj_set_style_bg_color(o,col,state) do { assert((state)==LV_STATE_PRESSED); (o)->bg=(col); } while(0)
#define lv_obj_set_style_color_filter_opa(o,v,state) do { assert((state)==LV_STATE_PRESSED); (o)->filter=(v); } while(0)
#define lv_obj_set_style_border_width(o,width,state) border=(width)
#define lv_obj_set_style_text_color(o,col,state) fg=(col)
""" + function(src, 'warm_accent') + function((Path(__file__).parent/'../src/ce_settings.h').read_text(), 'settings_tile_ink') + function(src, 'home_fill') + function(src, 'home_selection_fill') + function(src, 'classic_step_inset') + function(src, 'classic_step_feedback') + function(src, 'classic_preset') + r"""
#undef lv_obj_set_style_bg_color
#define lv_obj_set_style_bg_color(o,col,state) bg=(col)
int main(void) {
    accent_value=0xffcd60;
    day=true;
    assert(settings_tile_ink()==lv_color_mix(C_MUTED,C_CARD_HI,108));
    assert(home_fill(false)==0xffee60u*1000u+200u+120u);
    assert(home_selection_fill()==lv_color_mix(0xffffffu,home_fill(false),195));
    day=false;
    assert(settings_tile_ink()==C_CARD_HI);
    assert(home_selection_fill()==0xffee60u*1000u+200u+60u);
    C_SETTINGS_ICON=0; C_ACTIVE_BG=0xabc123;
    assert(settings_tile_ink()==0 && home_selection_fill()==0xabc123);
    C_SETTINGS_ICON=C_ACTIVE_BG=UI_AUTO_COLOR;
    day=true; accent_value=1;
    assert(home_selection_fill()==1260);
    for (int h=36; h<=50; h+=(h==36 ? 12 : 2)) for (int w=32; w<=256; w++){
        int inset=classic_step_inset(w,h);
        assert(inset>=0 && inset<=h);
        assert(w<=2*h ? inset==0 : w-inset>=2*h);
        if(w>=3*h) assert(inset==h);
        lv_obj_t step={.filter=35};
        classic_step_feedback(&step,w,h);
        assert(step.bg==1260 && step.filter==0 && step.radius==LV_RADIUS_CIRCLE);
        int delta=(w+2*step.dx)-(h+2*step.dy);
        assert(delta>=-1 && delta<=1 && step.dx<=0 && step.dy<=0);
        assert(!step.dx || !step.dy);
    }
    struct card card = {true,"toon.thermostat","climate-preset-modes"};
    assert(classic_preset(&card));
    card.classic=false; assert(!classic_preset(&card));
    card.classic=true; card.ent="climate.airco"; assert(!classic_preset(&card));
    card.ent="toon.thermostat"; card.feature="climate-hvac-modes"; assert(!classic_preset(&card));
    unsigned accents[]={1,0,0xffcd60,0xda9929,0x296ddb};
    for (unsigned i=0; i<sizeof accents/sizeof *accents; i++) for (int on=0; on<=1; on++) {
        accent_value=accents[i];
        unsigned bg=0, border=3, fg=0;
""" + block + r"""
        assert(bg==home_selection_fill() && border==0 && fg==(on ? C_ACCENT : C_TEXT));
    }
}
""")

# A visual change must leave program and step button placement unchanged.
assert 'spare / 2 - S(9), S(7)' in classic and 'y + gap - margin' in classic
assert 'editable = stacked && with_row && !read_only' in classic
assert 'c->focus_row = classic_digits(' in classic
step = function(src, 'on_step')
assert 'c->focus_row && t != previous' in step and 'classic_value(c->focus_row, t)' in step
assert 'classic_focus(c, false)' in function(src, 'dash_dim')
assert 'lv_anim_set_delay(&a, 3000)' in function(src, 'classic_focus')
run(r"""
#include <assert.h>
#include <math.h>
#include <stdbool.h>
#include <stdio.h>
#include <string.h>
typedef char lv_obj_t;
static char *lv_obj_get_child(char *cells, int i) {return cells+i;}
static void set_text(char *cell, const char *s) {*cell=*s;}
""" + function(src, 'classic_value') + r"""
int main(void) {
    char cells[]="  . ";
    const char *expected[]={"20.0","20.5","21.0","21.5"," 9.5"};
    double values[]={20,20.5,21,21.5,9.5};
    for(int i=0;i<5;i++){
        assert(classic_value(cells, values[i]));
        assert(!strcmp(cells, expected[i]));
    }
    assert(!classic_value(cells, NAN) && !classic_value(cells, -1) && !classic_value(cells, 100));
}
""")

assert 'text(c->root, f_small, C_MUTED, tr("Now"))' in classic
assert 'classic_now(c, room)' in function(src, 'classic_scale')
assert 'LV_OBJ_FLAG_HIDDEN' in function(src, 'classic_now')
assert '{ "Now", "Nu" }' in (Path(__file__).parent / '../src/i18n.c').read_text()
assert 'lv_obj_set_style_text_opa(target_icon, LV_OPA_70, 0)' in classic
assert 'room == 256 ? LV_OPA_70 : LV_OPA_COVER' in function(src, 'classic_scale')
