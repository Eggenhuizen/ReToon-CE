# SPDX-License-Identifier: GPL-2.0-or-later
"""Check row boundaries and bar visibility on dim and wake."""
from pathlib import Path
from test_support import function, run
src = (Path(__file__).parent/'../src/dash.c').read_text()
run(r"""
#include <assert.h>
#include <stdbool.h>
#include <cjson/cJSON.h>
#include <string.h>
#define LV_CLAMP(lo,v,hi) ((v)<(lo)?(lo):(v)>(hi)?(hi):(v))
#define show_boiler_alert() ((void)0)
#define MAX_ROWS 64
#define FIT_ROWS 7
static bool dim_full, visible, nobar[1], dimpage=true;
static int cur, nviews=1;
static bool is_dimmed, primary;
static int opacity;
#define LV_OPA_TRANSP 0
#define LV_OPA_COVER 255
#define lv_obj_set_style_bg_opa(o,v,part) (opacity=(v))
#define bar visible
#define nav primary
#define lv_obj_add_flag(o,f) ((o)=false)
#define lv_obj_remove_flag(o,f) ((o)=true)
""" + ''.join(function(src,k) for k in ('jstr','pos_int','is_grid_view','dim_fullscreen','bar_update')) + r"""
int main(void){
 cJSON *v=cJSON_Parse("{\"type\":\"retoon-grid\",\"cards\":[{\"position\":{\"y\":5,\"h\":2}}]}");
 assert(v && !dim_fullscreen(v));
 cJSON *p=cJSON_GetObjectItem(cJSON_GetArrayItem(cJSON_GetObjectItem(v,"cards"),0),"position");
 cJSON_SetNumberValue(cJSON_GetObjectItem(p,"h"),3);
 assert(dim_fullscreen(v));
 cJSON_SetNumberValue(cJSON_GetObjectItem(p,"h"),1);
 cJSON_AddBoolToObject(v,"hide_bar",true);
 assert(dim_fullscreen(v));
 cJSON_Delete(v);
 for(int mask=0;mask<16;mask++){
   nobar[0]=mask&1; dim_full=mask&2; is_dimmed=mask&4; dimpage=mask&8;
   bar_update(); assert(visible == !(is_dimmed && dimpage ? dim_full : nobar[0]));
   assert(primary == !is_dimmed);
   assert(opacity == (is_dimmed ? LV_OPA_TRANSP : LV_OPA_COVER));
   is_dimmed=false; bar_update(); assert(primary && visible == !nobar[0] && opacity == LV_OPA_COVER);
 }
}
""", ['-lcjson'])
