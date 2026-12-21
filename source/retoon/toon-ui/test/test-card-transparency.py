# SPDX-License-Identifier: GPL-2.0-or-later
"""Per-card transparency leaves content and native app redraws alone."""
from pathlib import Path
from test_support import function, run
src = (Path(__file__).parent / '../src/dash.c').read_text()
assert 'make_card_bg(root, it, cw, transparent)' in function(src, 'stack')
assert '"card"), w, transparent)' in function(src, 'build_card')
run(r"""
#include <assert.h>
#include <stdbool.h>
#include <cjson/cJSON.h>
typedef struct { int state, bg, content; } lv_obj_t;
#define LV_STATE_USER_4 0x8000
#define LV_OPA_TRANSP 0
#define lv_obj_add_state(obj,s) ((obj)->state |= (s))
#define lv_obj_set_style_bg_opa(obj,opa,s) do { assert(s==LV_STATE_USER_4); (obj)->bg=opa; } while (0)
static lv_obj_t *build_card(lv_obj_t *parent,cJSON *cfg,int w,bool transparent){
    assert(w==120);
    return parent;
}
""" + ''.join(function(src,k) for k in ('toon_hidden','toon_cfg','make_card_bg','make_card')) + r"""
int main(void) {
    lv_obj_t o={0,255,255};
    cJSON *c=cJSON_CreateObject();
    assert(make_card(&o,c,120)==&o && o.bg==255 && !o.state);
    cJSON_AddStringToObject(c,"transparent_background","true");
    assert(make_card(&o,c,120)==&o && o.bg==255);
    cJSON_DeleteItemFromObjectCaseSensitive(c,"transparent_background");
    cJSON_AddBoolToObject(c,"transparent_background",true);
    assert(make_card(&o,c,120)==&o && o.bg==0 && o.state==LV_STATE_USER_4 && o.content==255);
    o.bg=255; o.state=0;
    cJSON *override=cJSON_AddObjectToObject(c,"retoon_card");
    assert(make_card(&o,c,120)==&o && o.bg==255);
    assert(make_card_bg(&o,c,120,true)==&o && o.bg==0);
    cJSON_AddBoolToObject(override,"transparent_background",true);
    assert(make_card(&o,c,120)==&o && o.bg==0);
    cJSON_DeleteItemFromObjectCaseSensitive(c,"retoon_card");
    cJSON_AddBoolToObject(c,"retoon_card",false);
    assert(!make_card(&o,c,120));
    cJSON_Delete(c);
}
""", ['-lcjson'])
