# SPDX-License-Identifier: GPL-2.0-or-later
"""Only built-in Classic presets share the active navigation fill."""
from pathlib import Path
from test_support import function, run

src = (Path(__file__).parent / '../src/dash.c').read_text()
assert 'lv_obj_set_style_bg_color(b, home_selection_fill(), LV_STATE_CHECKED)' in src
assert 'i == cur ? home_ink(C_NAV_ACTIVE) : lv_color_hex(C_TEXT)' in src
classic = function(src, 'thermostat_classic')
assert 'step_width -= step_inset;' in classic
assert '-dir * step_inset, 0)' in classic
assert 'lv_obj_align(lv_obj_get_child(b, 0), LV_ALIGN_CENTER, 0, -S(4))' in classic
assert 'bool stacked = own && large' in classic
assert 'dir > 0 ? LV_ALIGN_TOP_MID : LV_ALIGN_BOTTOM_MID' in classic
assert 'lv_obj_align(c->steps, LV_ALIGN_TOP_RIGHT' in classic
assert 'stacked ? CL_STEP :' in classic
assert 'lv_obj_set_style_transform_height(b, -S(3), 0)' in classic
assert 'lv_obj_set_style_transform_width(b, -S(3), 0)' in classic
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
static unsigned C_SETTINGS_ICON=UI_AUTO_COLOR, C_PRESET_ACTIVE=UI_AUTO_COLOR, C_ACTIVE_BG=UI_AUTO_COLOR;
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
""" + function(src, 'warm_accent') + function(src, 'home_ink') + function((Path(__file__).parent/'../src/ce_settings.h').read_text(), 'settings_tile_ink') + function(src, 'home_fill') + function(src, 'home_selection_fill') + function(src, 'classic_step_inset') + function(src, 'classic_step_feedback') + function(src, 'classic_preset') + r"""
#undef lv_obj_set_style_bg_color
#define lv_obj_set_style_bg_color(o,col,state) bg=(col)
int main(void) {
    accent_value=0xffcd60;
    day=true;
    assert(home_ink(UI_AUTO_COLOR)==lv_color_mix(0xbf7100u,C_ACCENT,144));
    assert(settings_tile_ink()==lv_color_mix(C_MUTED,C_CARD_HI,108));
    assert(home_fill(false)==0xffee60u*1000u+200u+120u);
    assert(home_selection_fill()==lv_color_mix(0xffffffu,home_fill(false),195));
    day=false;
    assert(home_ink(UI_AUTO_COLOR)==C_ACCENT && settings_tile_ink()==C_CARD_HI);
    assert(home_selection_fill()==0xffee60u*1000u+200u+60u);
    C_SETTINGS_ICON=0; C_ACTIVE_BG=0xabc123;
    assert(settings_tile_ink()==0 && home_selection_fill()==0xabc123);
    assert(home_ink(0)==0 && home_ink(0xffffff)==0xffffff);
    C_SETTINGS_ICON=C_ACTIVE_BG=UI_AUTO_COLOR;
    day=true; accent_value=1;
    assert(home_selection_fill()==1260);
    for (int h=36; h<=48; h+=12) for (int w=32; w<=256; w++){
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
    for (int on=0; on<=1; on++) {
        unsigned bg=0, border=3, fg=0;
""" + block + r"""
        assert(bg==1260 && border==0 && fg==(on ? C_ACCENT : C_TEXT));
    }
}
""")
